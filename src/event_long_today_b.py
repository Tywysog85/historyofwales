"""The fuller event pages of Wales today, part two (age "today": from the Wales Coast Path of 2012 to the first Cabinet that met in Welsh, 2026):
see src/event_long.py for the format.
Every source in CITES was opened and read before it went in (EDITORIAL.md, "Sources beside the claims").
"""
from refs import P, B, W, JOHNES
from refs2 import (ENCYC)
from ylolfa import (TRYWERYN_DAWN)
from event_long_modern_a import (DAVIES_PLAID, HUGHES_EPYNT)
from event_long_modern_c import (JANET_DAVIES_LANG)
from event_long_today_a import (WALES_SAYS_YES, SENEDD_SITE)

C = "https://creativecommons.org/licenses/"
SA3, SA4, SA2, SA25, SA1, BY3, BY4, BY2, BY25 = (
    ("CC BY-SA 3.0", C + "by-sa/3.0"), ("CC BY-SA 4.0", C + "by-sa/4.0"), ("CC BY-SA 2.0", C + "by-sa/2.0"),
    ("CC BY-SA 2.5", C + "by-sa/2.5"), ("CC BY-SA 1.0", C + "by-sa/1.0"), ("CC BY 3.0", C + "by/3.0"),
    ("CC BY 4.0", C + "by/4.0"), ("CC BY 2.0", C + "by/2.0"), ("CC BY 2.5", C + "by/2.5"))
PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
OGL3 = ("OGL 3", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/")
OGL1 = ("OGL 1", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/1/")
CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/deed.en")


def fig(f, by, lic, en, cy, w, h):
    return (f, by, lic[0], lic[1], en, cy, w, h)


def _wiki(t, note_en, note_cy, slug):
    return dict(short=("Wikipedia", "Wikipedia"), t=t, by=("Wikipedia", "Wikipedia"), note=(note_en, note_cy),
                url="https://en.wikipedia.org/wiki/" + slug, lang="en")

COAST_SITE = (W, "Natural Resources Wales", "Wales Coast Path", "walescoastpath.gov.uk",
              "The path’s own pages, with maps of every stretch from Chepstow to the border near Chester.",
              "Tudalennau’r llwybr ei hun, gyda mapiau o bob darn o Gas-gwent hyd y ffin ger Caer.",
              "https://www.walescoastpath.gov.uk/")
SPORT_WALES = (B, "Martin Johnes", "A History of Sport in Wales", "University of Wales Press, 2005",
               "Rugby, football, boxing and more, and what sport has meant to Wales.",
               "Rygbi, pêl-droed, bocsio a mwy, a’r hyn y mae chwaraeon wedi’i olygu i Gymru.")
RED_DRAGONS = (B, "Phil Stead", "Red Dragons: The Story of Welsh Football", "Y Lolfa, 2012",
               "The full story of the national game in Wales, from the first internationals onwards.",
               "Hanes llawn y gêm genedlaethol yng Nghymru, o’r gemau rhyngwladol cyntaf ymlaen.")
FUTUREGEN = (B, "Jane Davidson", "#futuregen: Lessons from a Small Country", "Chelsea Green, 2020",
             "The former minister on how the Future Generations Act came to be.",
             "Y cyn-weinidog ar sut y daeth Deddf Cenedlaethau’r Dyfodol i fod.")
FG_SITE = (W, "Future Generations Commissioner for Wales", "Future Generations Commissioner", "futuregenerations.wales",
           "The Commissioner’s pages on the Act, its seven goals and its five ways of working.",
           "Tudalennau’r Comisiynydd ar y Ddeddf, ei saith nod a’i phum ffordd o weithio.",
           "https://futuregenerations.wales/")
GOV_WALES = (W, "Welsh Government", "Llywodraeth Cymru", "gov.wales",
             "The government’s own pages on its Cabinet, its plans and Cymraeg 2050.",
             "Tudalennau’r llywodraeth ei hun ar ei Chabinet, ei chynlluniau a Cymraeg 2050.",
             "https://www.gov.wales/")
TOUR_G = (B, "Geraint Thomas", "The Tour According to G: My Journey to the Yellow Jersey", "Quercus, 2018",
          "The rider’s own day-by-day story of the Tour he won.",
          "Hanes y seiclwr ei hun, ddydd wrth ddydd, o’r Tour a enillodd.")
LINDSAY_SLATE = (B, "Jean Lindsay", "A History of the North Wales Slate Industry", "David & Charles, 1974",
                 "The quarries of Gwynedd, from small diggings to the great galleries of Penrhyn and Dinorwig.",
                 "Chwareli Gwynedd, o dyllau bach i bonciau mawr y Penrhyn a Dinorwig.")
UNESCO_SLATE = (W, "UNESCO World Heritage Centre", "The Slate Landscape of Northwest Wales", "whc.unesco.org",
                "The World Heritage listing of the six parts of the slate landscape.",
                "Rhestriad Treftadaeth y Byd chwe rhan y dirwedd llechi.",
                "https://whc.unesco.org/en/list/1633")
HWB_CFW = (W, "Welsh Government", "Curriculum for Wales", "hwb.gov.wales",
           "The curriculum itself: its four purposes and six Areas of Learning and Experience.",
           "Y cwricwlwm ei hun: ei bedwar diben a’i chwe Maes Dysgu a Phrofiad.",
           "https://hwb.gov.wales/curriculum-for-wales")
FAW_SITE = (W, "Football Association of Wales", "Cymdeithas Bêl-droed Cymru", "faw.cymru",
            "The national teams of Wales, men and women, with their results and records.",
            "Timau cenedlaethol Cymru, dynion a menywod, gyda’u canlyniadau a’u recordiau.",
            "https://www.faw.cymru/")


CITES = {
    "tb-coast-wiki": _wiki(
        "Wales Coast Path",
        "Officially launched on 5 May 2012; 870 miles (1,400 km) long, from Chepstow in the south to the border with England near Chester in the north; “the world’s first coastal path to cover an entire country”; with Offa’s Dyke Path it makes a walking route of 1,030 miles around almost the whole of Wales; it cost £14.6 million; earlier in 2012 Lonely Planet put the coast of Wales first in its top ten regions of the world to visit.",
        "Fe’i lansiwyd yn swyddogol ar 5 Mai 2012; 870 milltir (1,400 km) o hyd, o Gas-gwent yn y de hyd y ffin â Lloegr ger Caer yn y gogledd; y llwybr arfordir cyntaf yn y byd i gwmpasu gwlad gyfan; gyda Llwybr Clawdd Offa mae’n gwneud taith gerdded o 1,030 milltir o amgylch bron y cyfan o Gymru; costiodd £14.6 miliwn; yn gynharach yn 2012 rhoddodd Lonely Planet arfordir Cymru ar frig ei deg rhanbarth gorau yn y byd i ymweld â hwy.",
        "Wales_Coast_Path"),
    "tb-swansea-itv": dict(
        short=("ITV Wales", "ITV Cymru"), t="Swansea City thrash Bradford to win first major trophy",
        by=("ITV News Wales, 24 February 2013", "ITV News Cymru, 24 Chwefror 2013"),
        note=("Swansea City beat Bradford 5–0 at Wembley on 24 February 2013 to win the League Cup; Nathan Dyer scored twice, Michu once and Jonathan de Guzmán twice, one a penalty; the win “capped Swansea’s centenary season” and was the club’s first major honour in its hundred years; 5–0 was a record winning margin for a League Cup final; the manager was Michael Laudrup, and the win took Swansea into Europe.",
              "Curodd Dinas Abertawe Bradford 5–0 yn Wembley ar 24 Chwefror 2013 i ennill Cwpan y Gynghrair; sgoriodd Nathan Dyer ddwywaith, Michu unwaith a Jonathan de Guzmán ddwywaith, un o’r smotyn; coronodd y fuddugoliaeth dymor canmlwyddiant Abertawe a hi oedd anrhydedd fawr gyntaf y clwb yn ei gan mlynedd; 5–0 oedd y fuddugoliaeth fwyaf erioed mewn rownd derfynol Cwpan y Gynghrair; Michael Laudrup oedd y rheolwr, ac aeth y fuddugoliaeth ag Abertawe i Ewrop."),
        url="https://itv.com/news/wales/2013-02-24/swansea-city-thrash-bradford-to-win-first-major-trophy", lang="en"),
    "tb-lc-wiki": _wiki(
        "2013 Football League Cup final",
        "Played at Wembley on 24 February 2013, Swansea City 5, Bradford City 0, with Nathan Dyer man of the match; it was “the first time the League Cup had been won by a non-English club”, and Swansea’s first major English cup final in their 101-year history; the win took them into the 2013–14 Europa League.",
        "Fe’i chwaraewyd yn Wembley ar 24 Chwefror 2013, Dinas Abertawe 5, Dinas Bradford 0, gyda Nathan Dyer yn seren y gêm; dyma’r tro cyntaf i glwb o’r tu allan i Loegr ennill Cwpan y Gynghrair, a rownd derfynol fawr gyntaf Abertawe mewn cwpan yn Lloegr yn ei hanes o 101 mlynedd; aeth y fuddugoliaeth â hwy i Gynghrair Europa 2013–14.",
        "2013_Football_League_Cup_final"),
    "tb-nato-gov": dict(
        short=("GOV.UK", "GOV.UK"), t="NATO Summit in Wales: 100 days to go",
        by=("UK Government, 2014", "Llywodraeth y Deyrnas Unedig, 2014"),
        note=("“This will be the largest gathering of world leaders that the UK has ever hosted”; “over 60 heads of state and government are expected” at the Wales Summit at Celtic Manor outside Newport on 4–5 September.",
              "Dyma fydd y cynulliad mwyaf o arweinwyr y byd a gynhaliwyd erioed yn y Deyrnas Unedig; disgwylir dros 60 o benaethiaid gwladwriaethau a llywodraethau yn Uwchgynhadledd Cymru yn y Celtic Manor y tu allan i Gasnewydd ar 4–5 Medi."),
        url="https://www.gov.uk/government/news/nato-summit-in-wales-100-days-to-go", lang="en"),
    "tb-nato-itv": dict(
        short=("ITV Wales", "ITV Cymru"), t="The NATO summit in numbers",
        by=("ITV News Wales, 3 September 2014", "ITV News Cymru, 3 Medi 2014"),
        note=("About 60 world leaders, among them Barack Obama and David Cameron; 70 foreign ministers and 70 defence ministers; 28 member countries; more than 2,000 journalists; a “ring of steel” of 12 miles of fencing nine feet high; 9,500 police; the Celtic Manor took on more than 800 extra staff.",
              "Tua 60 o arweinwyr y byd, yn eu plith Barack Obama a David Cameron; 70 o weinidogion tramor a 70 o weinidogion amddiffyn; 28 o wledydd; dros 2,000 o newyddiadurwyr; cylch dur o 12 milltir o ffens naw troedfedd o uchder; 9,500 o heddlu; cyflogodd y Celtic Manor dros 800 o staff ychwanegol."),
        url="https://itv.com/news/wales/2014-09-03/the-nato-summit-by-numbers", lang="en"),
    "tb-nato-wiki": _wiki(
        "2014 Wales summit",
        "Held on 4 and 5 September 2014 at the Celtic Manor in Newport, with other meetings in and around Cardiff; leaders included Barack Obama, Angela Merkel, François Hollande and Stephen Harper; it agreed the Wales Summit Declaration and a Readiness Action Plan; Admiral James Stavridis called it “the most important since the fall of the Berlin Wall”.",
        "Fe’i cynhaliwyd ar 4 a 5 Medi 2014 yn y Celtic Manor yng Nghasnewydd, gyda chyfarfodydd eraill yng Nghaerdydd a’r cyffiniau; ymhlith yr arweinwyr roedd Barack Obama, Angela Merkel, François Hollande a Stephen Harper; cytunodd ar Ddatganiad Uwchgynhadledd Cymru a Chynllun Gweithredu Parodrwydd; galwodd y Llyngesydd James Stavridis hi y bwysicaf ers cwymp Wal Berlin.",
        "2014_Wales_summit"),
    "tb-fg-wiki": _wiki(
        "Well-being of Future Generations (Wales) Act 2015",
        "Royal Assent on 29 April 2015, in force from April 2016; it sets seven well-being goals, a prosperous Wales, a resilient Wales, a healthier Wales, a more equal Wales, a Wales of cohesive communities, a Wales of vibrant culture and thriving Welsh language, and a globally responsible Wales, and five ways of working, long-term thinking, prevention, integration, collaboration and involvement; Sophie Howe was the first Future Generations Commissioner, from 2016 to 2023.",
        "Cydsyniad Brenhinol ar 29 Ebrill 2015, mewn grym o Ebrill 2016; mae’n gosod saith nod llesiant, Cymru lewyrchus, Cymru gydnerth, Cymru iachach, Cymru sy’n fwy cyfartal, Cymru o gymunedau cydlynus, Cymru â diwylliant bywiog lle mae’r Gymraeg yn ffynnu, a Chymru sy’n gyfrifol ar lefel fyd-eang, a phum ffordd o weithio, hirdymor, atal, integreiddio, cydweithio a chynnwys; Sophie Howe oedd Comisiynydd cyntaf Cenedlaethau’r Dyfodol, o 2016 hyd 2023.",
        "Well-being_of_Future_Generations_(Wales)_Act_2015"),
    "tb-fg-commissioner": dict(
        short=("Future Generations Commissioner", "Comisiynydd Cenedlaethau’r Dyfodol"), t="Wales, where well-being isn’t just a buzz word, it’s the law",
        by=("Future Generations Commissioner for Wales", "Comisiynydd Cenedlaethau’r Dyfodol Cymru"),
        note=("“Wales became the first country in the world to legislate in the interests of future generations in 2015”; Nikhil Seth, then a UN Assistant Secretary General, said: “What Wales is doing today, the world will do tomorrow”; money that would have gone on a motorway through a nature reserve went to sustainable travel instead, and the new curriculum has the Act at its core.",
              "Cymru oedd y wlad gyntaf yn y byd i ddeddfu er budd cenedlaethau’r dyfodol, yn 2015; meddai Nikhil Seth, Is-Ysgrifennydd Cyffredinol Cynorthwyol y Cenhedloedd Unedig ar y pryd: yr hyn y mae Cymru’n ei wneud heddiw, bydd y byd yn ei wneud yfory; aeth arian a fyddai wedi mynd ar draffordd drwy warchodfa natur at deithio cynaliadwy yn lle hynny, ac mae’r Ddeddf wrth galon y cwricwlwm newydd."),
        url="https://futuregenerations.wales/news/wales-where-well-being-isnt-just-a-buzz-word-its-the-law-reflects-on-seven-years-of-its-world-leading-future-generations-act/", lang="en"),
    "tb-euro-442": dict(
        short=("FourFourTwo", "FourFourTwo"), t="Wales 3 Belgium 1: Robson-Kanu, Vokes seal thrilling quarter-final triumph",
        by=("FourFourTwo, 1 July 2016", "FourFourTwo, 1 Gorffennaf 2016"),
        note=("Wales beat Belgium 3–1 on Friday 1 July 2016 at the Stade Pierre-Mauroy in Lille; Radja Nainggolan put Belgium ahead, Ashley Williams headed in Aaron Ramsey’s corner, Hal Robson-Kanu put Wales in front after a Ramsey cross, and Sam Vokes headed the third from Chris Gunter’s cross; it was Wales’s first quarter-final for 58 years, since the 1958 World Cup, and their first semi-final at a major tournament, against Portugal; the manager was Chris Coleman.",
              "Curodd Cymru Wlad Belg 3–1 ddydd Gwener 1 Gorffennaf 2016 yn y Stade Pierre-Mauroy yn Lille; rhoddodd Radja Nainggolan Wlad Belg ar y blaen, peniodd Ashley Williams gic gornel Aaron Ramsey i’r rhwyd, rhoddodd Hal Robson-Kanu Gymru ar y blaen wedi croesiad gan Ramsey, a pheniodd Sam Vokes y drydedd o groesiad Chris Gunter; hon oedd rownd gogynderfynol gyntaf Cymru ers 58 mlynedd, ers Cwpan y Byd 1958, a’u rownd gynderfynol gyntaf mewn twrnamaint mawr, yn erbyn Portiwgal; Chris Coleman oedd y rheolwr."),
        url="https://www.fourfourtwo.com/news/wales-3-belgium-1-robson-kanu-vokes-seal-thrilling-quarter-final-triumph", lang="en"),
    "tb-c2050-gov": dict(
        short=("Welsh Government", "Llywodraeth Cymru"), t="Ambitious plans to almost double number of Welsh speakers launched",
        by=("Welsh Government, 11 July 2017", "Llywodraeth Cymru, 11 Gorffennaf 2017"),
        note=("Cymraeg 2050: A million Welsh speakers, launched on 11 July 2017 by the First Minister, Carwyn Jones, and the minister for the Welsh language, Alun Davies; the number of Welsh speakers to reach a million by 2050, and the share who speak it every day to rise from 10 to 20 per cent; Welsh-medium education to rise from 22 per cent of each year group to 30 per cent by 2031 and 40 per cent by 2050; 150 more nursery groups over ten years; more teachers able to teach through Welsh.",
              "Cymraeg 2050: Miliwn o siaradwyr, a lansiwyd ar 11 Gorffennaf 2017 gan y Prif Weinidog, Carwyn Jones, a’r gweinidog dros y Gymraeg, Alun Davies; nifer y siaradwyr Cymraeg i gyrraedd miliwn erbyn 2050, a chyfran y rhai sy’n ei siarad bob dydd i godi o 10 i 20 y cant; addysg cyfrwng Cymraeg i godi o 22 y cant o bob grŵp blwyddyn i 30 y cant erbyn 2031 a 40 y cant erbyn 2050; 150 yn rhagor o gylchoedd meithrin dros ddeng mlynedd; rhagor o athrawon a all ddysgu drwy’r Gymraeg."),
        url="https://www.gov.wales/ambitious-plans-almost-double-number-welsh-speakers-launched", lang="en"),
    "tb-gt-wiki": _wiki(
        "Geraint Thomas",
        "Born in Cardiff on 25 May 1986; he began cycling at ten with the Maindy Flyers; Olympic gold in the team pursuit in 2008 and 2012, and Commonwealth gold in the road race in 2014; in 2018 he became the first Welshman, and the third Briton, to win the Tour de France, winning stage 11 at La Rosière and stage 12 at Alpe d’Huez, where he was the first rider to win in the yellow jersey; he was second in 2019 and third in 2022; on 9 August 2018 some 3,000 people greeted him outside the Senedd, and 8,000 at Cardiff Castle.",
        "Ganed yng Nghaerdydd ar 25 Mai 1986; dechreuodd seiclo yn ddeg oed gyda’r Maindy Flyers; aur Olympaidd yn y ras ymlid tîm yn 2008 a 2012, ac aur y Gymanwlad yn y ras ffordd yn 2014; yn 2018 ef oedd y Cymro cyntaf, a’r trydydd Prydeiniwr, i ennill y Tour de France, gan ennill cymal 11 yn La Rosière a chymal 12 yn Alpe d’Huez, lle mai ef oedd y cyntaf i ennill yn y crys melyn; daeth yn ail yn 2019 ac yn drydydd yn 2022; ar 9 Awst 2018 croesawyd ef gan tua 3,000 o bobl y tu allan i’r Senedd, ac 8,000 yng Nghastell Caerdydd.",
        "Geraint_Thomas"),
    "tb-19-wiki": _wiki(
        "2019 Six Nations Championship",
        "Wales won all five matches, with 114 points for and 65 against; they began in Paris on 1 February, winning after trailing 16–0 at half-time; they beat England on 23 February before 73,931 in Cardiff, and Ireland 25–7 in Cardiff on 16 March, with Hadleigh Parkes scoring Wales’s fastest try against Ireland; it was Wales’s twelfth Grand Slam, their fourth since 2000, a record, and the third under Warren Gatland, a record for a coach; the captain, Alun Wyn Jones, was Player of the Championship; the win over Scotland was a thirteenth in a row, beating the old record of eleven from 1907–1910.",
        "Enillodd Cymru bob un o’r pum gêm, gyda 114 o bwyntiau o blaid a 65 yn erbyn; dechreusant ym Mharis ar 1 Chwefror, gan ennill wedi bod 16–0 ar ei hôl hi ar hanner amser; curasant Loegr ar 23 Chwefror o flaen 73,931 yng Nghaerdydd, ac Iwerddon 25–7 yng Nghaerdydd ar 16 Mawrth, a Hadleigh Parkes yn sgorio cais cyflymaf Cymru yn erbyn Iwerddon; hon oedd deuddegfed Gamp Lawn Cymru, eu pedwaredd ers 2000, record, a’r drydedd dan Warren Gatland, record i hyfforddwr; y capten, Alun Wyn Jones, oedd Chwaraewr y Bencampwriaeth; y fuddugoliaeth dros yr Alban oedd y drydedd ar ddeg yn olynol, gan guro’r hen record o un ar ddeg o 1907–1910.",
        "2019_Six_Nations_Championship"),
    "tb-cofiwch-wiki": _wiki(
        "Cofiwch Dryweryn",
        "Meic Stephens painted the words on the wall of a ruined cottage near Llanrhystud in the early 1960s; in February 2019 the slogan was defaced and restored the next day; on 12 April 2019 the top of the wall was knocked down, and on 13 April eight volunteers rebuilt and repainted it; within days more than fifty new murals appeared across Wales, a banner was carried in the London Marathon, and by the end of April “over a hundred murals with the message had been painted globally”.",
        "Paentiodd Meic Stephens y geiriau ar wal bwthyn adfeiliedig ger Llanrhystud ddechrau’r 1960au; ym mis Chwefror 2019 difwynwyd y slogan a’i adfer drannoeth; ar 12 Ebrill 2019 bwriwyd pen y wal i lawr, ac ar 13 Ebrill ailgododd ac ailbaentiodd wyth gwirfoddolwr hi; o fewn dyddiau ymddangosodd dros hanner cant o furluniau newydd ledled Cymru, cariwyd baner ym Marathon Llundain, ac erbyn diwedd Ebrill roedd dros gant o furluniau â’r neges wedi’u paentio ar draws y byd.",
        "Cofiwch_Dryweryn"),
    "tb-senedd-wiki": _wiki(
        "Senedd",
        "The Senedd and Elections (Wales) Act 2020, which received Royal Assent on 15 January 2020, renamed the National Assembly Senedd Cymru, the Welsh Parliament, from 6 May 2020; it is a bilingual institution, with Welsh and English the official languages of its business; the Government of Wales Act 2006 had given it powers to make Measures, and the referendum of 2011 direct law-making powers; from 2026 it has 96 members, elected by closed-list proportional representation in 16 constituencies of six members each, first chosen on 7 May 2026.",
        "Ailenwodd Deddf Senedd ac Etholiadau (Cymru) 2020, a gafodd Gydsyniad Brenhinol ar 15 Ionawr 2020, y Cynulliad Cenedlaethol yn Senedd Cymru, the Welsh Parliament, o 6 Mai 2020; mae’n sefydliad dwyieithog, gyda’r Gymraeg a’r Saesneg yn ieithoedd swyddogol ei waith; roedd Deddf Llywodraeth Cymru 2006 wedi rhoi pwerau iddo wneud Mesurau, a refferendwm 2011 bwerau deddfu uniongyrchol; o 2026 mae ganddo 96 aelod, wedi’u hethol drwy gynrychiolaeth gyfrannol rhestr gaeedig mewn 16 etholaeth o chwech aelod yr un, a ddewiswyd gyntaf ar 7 Mai 2026.",
        "Senedd"),
    "tb-21-wiki": _wiki(
        "2021 Senedd election",
        "Held on Thursday 6 May 2021, the first election in Wales in which 16 and 17-year-olds, and foreign nationals living legally in Wales, could vote, “the largest extension of the franchise in Wales since 1969”; about 70,000 16 and 17-year-olds were eligible; turnout was 46.6 per cent; Labour won 30 of the 60 seats, the Conservatives 16, Plaid Cymru 13 and the Liberal Democrats 1, and Mark Drakeford stayed First Minister.",
        "Fe’i cynhaliwyd ddydd Iau 6 Mai 2021, yr etholiad cyntaf yng Nghymru y gallai pobl 16 a 17 oed, a dinasyddion tramor sy’n byw’n gyfreithlon yng Nghymru, bleidleisio ynddo, yr estyniad mwyaf ar yr etholfraint yng Nghymru ers 1969; roedd tua 70,000 o bobl 16 a 17 oed yn gymwys; pleidleisiodd 46.6 y cant; enillodd Llafur 30 o’r 60 sedd, y Ceidwadwyr 16, Plaid Cymru 13 a’r Democratiaid Rhyddfrydol 1, ac arhosodd Mark Drakeford yn Brif Weinidog.",
        "2021_Senedd_election"),
    "tb-slate-wiki": _wiki(
        "The Slate Landscape of Northwest Wales",
        "Inscribed as a World Heritage Site on 28 July 2021; it has six parts: Penrhyn Quarry and the Ogwen valley; Dinorwig Quarry; the Nantlle valley; the Gorseddau and Prince of Wales quarries; Ffestiniog and Porthmadog, with the Ffestiniog Railway; and Abergynolwyn and Bryn Eglwys, with the Talyllyn Railway; its slate went to Ireland, France, Germany and the United States.",
        "Fe’i rhoddwyd ar Restr Treftadaeth y Byd ar 28 Gorffennaf 2021; mae iddo chwe rhan: Chwarel y Penrhyn a Dyffryn Ogwen; Chwarel Dinorwig; Dyffryn Nantlle; chwareli Gorseddau a Prince of Wales; Ffestiniog a Phorthmadog, gyda Rheilffordd Ffestiniog; ac Abergynolwyn a Bryn Eglwys, gyda Rheilffordd Talyllyn; aeth ei llechi i Iwerddon, Ffrainc, yr Almaen a’r Unol Daleithiau.",
        "The_Slate_Landscape_of_Northwest_Wales"),
    "tb-wc22-f365": dict(
        short=("Football365", "Football365"), t="Wales 1-0 Ukraine: Yarmolenko own goal sends Wales to first World Cup since 1958",
        by=("Football365, 5 June 2022", "Football365, 5 Mehefin 2022"),
        note=("On 5 June 2022 Wales beat Ukraine 1–0 to reach the World Cup for the first time in 64 years; Gareth Bale’s free kick, won when Daniel James was fouled, was headed into his own net by Andriy Yarmolenko; the goalkeeper Wayne Hennessey made save after save and was man of the match; the manager was Rob Page.",
              "Ar 5 Mehefin 2022 curodd Cymru Wcráin 1–0 i gyrraedd Cwpan y Byd am y tro cyntaf ers 64 mlynedd; peniodd Andriy Yarmolenko gic rydd Gareth Bale, a enillwyd pan faeddwyd Daniel James, i’w rwyd ei hun; gwnaeth y golwr Wayne Hennessey arbediad ar ôl arbediad a’i enwi’n seren y gêm; Rob Page oedd y rheolwr."),
        url="https://www.football365.com/news/wales-1-0-ukraine-yarmolenko-own-goal-sends-wales-to-first-world-cup-since-1958", lang="en"),
    "tb-wc22-week": dict(
        short=("The Week", "The Week"), t="USA 1 Wales 1 reactions: once again ‘it’s all about’ Gareth Bale",
        by=("The Week, November 2022", "The Week, Tachwedd 2022"),
        note=("On Monday 21 November 2022, at the Ahmad Bin Ali Stadium in Qatar, Wales played their first World Cup match since 1958, after 64 years; Timothy Weah scored for the United States, and Gareth Bale levelled from the penalty spot with eight minutes left; the Welsh fans gave a “spine-tingling rendition” of Hen Wlad Fy Nhadau.",
              "Ddydd Llun 21 Tachwedd 2022, yn Stadiwm Ahmad Bin Ali yn Qatar, chwaraeodd Cymru eu gêm gyntaf yng Nghwpan y Byd ers 1958, wedi 64 mlynedd; sgoriodd Timothy Weah i’r Unol Daleithiau, a daeth Gareth Bale â hi’n gyfartal o’r smotyn gydag wyth munud yn weddill; canodd cefnogwyr Cymru Hen Wlad Fy Nhadau mewn ffordd a yrrai ias i lawr y cefn."),
        url="https://theweek.com/news/sport/football/958585/usa-1-wales-1-reactions-fifa-world-cup-group-b", lang="en"),
    "tb-cfw-gov": dict(
        short=("Welsh Government", "Llywodraeth Cymru"), t="Six things you may not know about the new Curriculum for Wales",
        by=("Welsh Government, 2022", "Llywodraeth Cymru, 2022"),
        note=("All primary schools, and secondary schools from Year 7, begin the new curriculum from September 2022; it is built on four purposes, that learners become “ambitious, capable learners”, “enterprising, creative contributors”, “ethical, informed citizens of Wales and the world” and “healthy, confident individuals”; learning about Welsh history, and the stories of Black, Asian and minority ethnic people, is mandatory; schools, teachers and experts began working together to create it in 2017, and teachers are free to decide what and how they teach within a national framework; there are six Areas of Learning and Experience.",
              "Mae pob ysgol gynradd, ac ysgolion uwchradd o Flwyddyn 7, yn dechrau’r cwricwlwm newydd o fis Medi 2022; fe’i seiliwyd ar bedwar diben, bod dysgwyr yn dod yn ddysgwyr uchelgeisiol, galluog, yn gyfranwyr mentrus, creadigol, yn ddinasyddion egwyddorol, gwybodus o Gymru a’r byd, ac yn unigolion iach, hyderus; mae dysgu am hanes Cymru, a straeon pobl Ddu, Asiaidd a lleiafrifoedd ethnig, yn orfodol; dechreuodd ysgolion, athrawon ac arbenigwyr gydweithio i’w greu yn 2017, ac mae athrawon yn rhydd i benderfynu beth a sut i addysgu o fewn fframwaith cenedlaethol; mae chwe Maes Dysgu a Phrofiad."),
        url="https://www.gov.wales/six-things-you-may-not-know-about-new-curriculum-wales", lang="en"),
    "tb-women-wiki": _wiki(
        "Wales women's national football team",
        "On 3 December 2024 Wales “made history” by beating the Republic of Ireland 2–1 to qualify for Women’s Euro 2025, their first major tournament, under the manager Rhian Wilkinson; at the finals in Switzerland they played in Lucerne and St. Gallen, lost their three group matches and scored two goals; Jess Fishlock holds the record with 166 caps and 48 goals, and was the first to reach 100 and 150 caps; Sophie Ingle is second with 152.",
        "Ar 3 Rhagfyr 2024 gwnaeth Cymru hanes drwy guro Gweriniaeth Iwerddon 2–1 i ennill lle yn Ewro Merched 2025, eu twrnamaint mawr cyntaf, dan y rheolwr Rhian Wilkinson; yn y rowndiau terfynol yn y Swistir chwaraeasant yn Lucerne a St. Gallen, colli eu tair gêm grŵp a sgorio dwy gôl; Jess Fishlock sydd â’r record gyda 166 o gapiau a 48 gôl, a hi oedd y gyntaf i gyrraedd 100 a 150 o gapiau; Sophie Ingle sy’n ail gyda 152.",
        "Wales_women%27s_national_football_team"),
    "tb-26-wiki": _wiki(
        "2026 Senedd election",
        "Held on 7 May 2026 for all 96 members, in 16 six-member constituencies by closed-list proportional representation, with 49 needed for a majority; Plaid Cymru won 43 seats with 35.4 per cent of the vote, Reform UK 34, Labour 9, the Conservatives 7, the Greens 2 and the Liberal Democrats 1; turnout was about 51.6 per cent; Plaid Cymru became the largest party for the first time, and Labour lost power for the first time since 1999; Rhun ap Iorwerth was elected First Minister on 12 May 2026 with the support of Plaid Cymru and the Greens.",
        "Fe’i cynhaliwyd ar 7 Mai 2026 ar gyfer pob un o’r 96 aelod, mewn 16 etholaeth chwech aelod drwy gynrychiolaeth gyfrannol rhestr gaeedig, gyda 49 yn angenrheidiol am fwyafrif; enillodd Plaid Cymru 43 sedd gyda 35.4 y cant o’r bleidlais, Reform UK 34, Llafur 9, y Ceidwadwyr 7, y Gwyrddion 2 a’r Democratiaid Rhyddfrydol 1; pleidleisiodd tua 51.6 y cant; daeth Plaid Cymru’n blaid fwyaf am y tro cyntaf, a chollodd Llafur rym am y tro cyntaf ers 1999; etholwyd Rhun ap Iorwerth yn Brif Weinidog ar 12 Mai 2026 gyda chefnogaeth Plaid Cymru a’r Gwyrddion.",
        "2026_Senedd_election"),
    "tb-apiorwerth-wiki": _wiki(
        "Ap Iorwerth government",
        "Rhun ap Iorwerth was nominated First Minister on 12 May 2026 and appointed his Cabinet on 13 May, “the first First Minister to come from a party other than Welsh Labour”; the Cabinet: Sioned Williams, Deputy First Minister; Elin Jones, finance; Dafydd Trystan, government effectiveness and the constitution; Siân Gwenllian, local government, housing and planning; Mabon ap Gwynfor, health and care; Adam Price, enterprise, connectivity and energy; Llŷr Gruffydd, rural resilience; Heledd Fychan, culture and sport; Anna Brychan, education and the Welsh language.",
        "Enwebwyd Rhun ap Iorwerth yn Brif Weinidog ar 12 Mai 2026 a phenododd ei Gabinet ar 13 Mai, y Prif Weinidog cyntaf o blaid heblaw Llafur Cymru; y Cabinet: Sioned Williams, Dirprwy Brif Weinidog; Elin Jones, cyllid; Dafydd Trystan, effeithiolrwydd llywodraeth a’r cyfansoddiad; Siân Gwenllian, llywodraeth leol, tai a chynllunio; Mabon ap Gwynfor, iechyd a gofal; Adam Price, menter, cysylltedd ac ynni; Llŷr Gruffydd, cadernid gwledig; Heledd Fychan, diwylliant a chwaraeon; Anna Brychan, addysg a’r Gymraeg.",
        "Ap_Iorwerth_government"),
    "tb-cabinet-nation": dict(
        short=("Nation.Cymru", "Nation.Cymru"), t="Campaigners welcome first Welsh language Cabinet meeting",
        by=("Nation.Cymru, 19 May 2026", "Nation.Cymru, 19 Mai 2026"),
        note=("Cymdeithas yr Iaith welcomed the Cabinet meeting held “through the medium of Welsh for the first time ever”; Mirain Owen called it “an important and historic step that gives the language status at the highest level of government”.",
              "Croesawodd Cymdeithas yr Iaith gyfarfod y Cabinet a gynhaliwyd drwy gyfrwng y Gymraeg am y tro cyntaf erioed; galwodd Mirain Owen ef yn gam pwysig a hanesyddol sy’n rhoi statws i’r iaith ar y lefel uchaf o lywodraeth."),
        url="https://nation.cymru/news/campaigners-welcome-first-welsh-language-cabinet-meeting/", lang="en"),
    "tb-cabinet-gov": dict(
        short=("Welsh Government", "Llywodraeth Cymru"), t="First Minister to chair first Cabinet meeting",
        by=("Welsh Government, 18 May 2026", "Llywodraeth Cymru, 18 Mai 2026"),
        note=("On 18 May 2026 Rhun ap Iorwerth chaired his first Cabinet meeting: “This is a government of action, a government for all, and a government of new ideas”; its priorities were cutting waiting lists, helping families with the cost of living, creating good jobs, raising standards in education and tackling child poverty.",
              "Ar 18 Mai 2026 cadeiriodd Rhun ap Iorwerth ei gyfarfod Cabinet cyntaf: dyma lywodraeth gweithredu, llywodraeth i bawb, a llywodraeth syniadau newydd; ei blaenoriaethau oedd torri rhestrau aros, helpu teuluoedd gyda chostau byw, creu swyddi da, codi safonau addysg a mynd i’r afael â thlodi plant."),
        url="https://www.gov.wales/first-minister-chair-first-cabinet-meeting", lang="en"),
}


LONG = {}

LONG["The Wales Coast Path"] = dict(
    top="path",
    figs={
        'path': fig('Llwybr Arfordir Cymru - Wales Coast Path - geograph.org.uk - 3172685.jpg', 'Alan Fryer', SA2, 'A Llwybr Arfordir Cymru sign, 2012', 'Arwydd Llwybr Arfordir Cymru, 2012', 4000, 3000),
        'saltney': fig('Wales coast path start at Saltney.jpg', 'RobinLeicester', SA4, 'The stone pillars at Saltney, where the path begins on the border', 'Y pileri cerrig yn Saltney, lle mae’r llwybr yn dechrau ar y ffin', 2915, 2077),
        'marloes': fig('Marloes peninsula, Pembrokeshire coast, Wales, UK.JPG', 'Donar Reiskoffer', BY3, 'The Marloes peninsula, Pembrokeshire', 'Penrhyn Marloes, Sir Benfro', 1200, 1600),
    },
    en=[
        "On 5 May 2012 the Wales Coast Path was opened: 870 miles of walking, from Chepstow in the south to the mouth of the Dee in Flintshire in the north. It was the world’s first coastal path to cover a whole country.[[cite:g17-bbc-coast-2012,g17-guardian-coast-2012]]",
        "|| Opened | 5 May 2012",
        "|| Length | 870 miles, or 1,400 km",
        "|| From and to | Chepstow to the border near Chester",
        "|| Cost | £14.6 million",
        "## A walk around a whole nation",
        "Joined to Offa’s Dyke Path along the border, it makes one walk of 1,030 miles around the whole of Wales.[[cite:g29-bbc-coastpath]]",
        "!! saltney",
        "## First in the world",
        "Lonely Planet had already named the coast of Wales the greatest region on Earth to visit in 2012, because Wales was to be the first country with a footpath along its entire coastline.[[cite:g29-walesonline-lonelyplanet]]",
        "In the west the path meets the Pembrokeshire Coast, Britain’s only coastal national park, whose own Coast Path, opened in 1970, runs for 186 miles.[[cite:g39-visitwales-pembs,g17-wo-pembs-path]]",
        "!! marloes",
    ],
    cy=[
        "Ar 5 Mai 2012 agorwyd Llwybr Arfordir Cymru: 870 milltir o gerdded, o Gas-gwent yn y de hyd aber afon Dyfrdwy yn Sir y Fflint yn y gogledd. Hwn oedd llwybr arfordir cyntaf y byd i gwmpasu gwlad gyfan.[[cite:g17-bbc-coast-2012,g17-guardian-coast-2012]]",
        "|| Agorwyd | 5 Mai 2012",
        "|| Hyd | 870 milltir, neu 1,400 km",
        "|| O ac i | Cas-gwent hyd y ffin ger Caer",
        "|| Cost | £14.6 miliwn",
        "## Taith o amgylch cenedl gyfan",
        "O’i gysylltu â Llwybr Clawdd Offa ar hyd y ffin, mae’n gwneud un daith o 1,030 milltir o amgylch Cymru gyfan.[[cite:g29-bbc-coastpath]]",
        "!! saltney",
        "## Y cyntaf yn y byd",
        "Roedd Lonely Planet eisoes wedi enwi arfordir Cymru y rhanbarth gorau ar y ddaear i ymweld ag ef yn 2012, am mai Cymru fyddai’r wlad gyntaf â llwybr troed ar hyd ei harfordir i gyd.[[cite:g29-walesonline-lonelyplanet]]",
        "Yn y gorllewin daw’r llwybr at Arfordir Penfro, unig barc cenedlaethol arfordirol Prydain, a’i Lwybr Arfordir ei hun, a agorwyd yn 1970, yn 186 milltir o hyd.[[cite:g39-visitwales-pembs,g17-wo-pembs-path]]",
        "!! marloes",
    ],
    refs=[COAST_SITE, ENCYC],
)

LONG["Swansea lift the League Cup"] = dict(
    top="liberty",
    figs={
        'liberty': fig('Liberty Stadium, Swansea - geograph.org.uk - 4996438.jpg', 'Bill Boaden', SA2, 'The Liberty Stadium, Swansea City’s home', 'Stadiwm Liberty, cartref Dinas Abertawe', 6000, 4000),
        'west': fig('West side of the Liberty Stadium, Swansea - geograph.org.uk - 6000416.jpg', 'Jaggery', SA2, 'The west side of the Liberty Stadium', 'Ochr orllewinol Stadiwm Liberty', 1024, 813),
    },
    en=[
        "On 24 February 2013 Swansea City beat Bradford City 5–0 at Wembley to win the League Cup, the first major honour in the club’s hundred years.[[cite:tb-swansea-itv]]",
        "|| Final | 24 February 2013, Wembley",
        "|| Score | Swansea City 5, Bradford City 0",
        "|| Manager | Michael Laudrup",
        "|| Man of the match | Nathan Dyer",
        "## A centenary season crowned",
        "Nathan Dyer scored twice, Michu once and Jonathan de Guzmán twice, one of them from the spot. No League Cup final had ever been won by so wide a margin.[[cite:tb-swansea-itv]]",
        "It was the first time the cup had gone to a club from outside England.[[cite:g39-c4-swansea]]",
        "!! west",
        "## Into Europe",
        "The win carried Swansea into the Europa League for the season of 2013–14.[[cite:g17-bbc-lc-final,tb-swansea-itv,g17-bbc-uefa-2012]]",
    ],
    cy=[
        "Ar 24 Chwefror 2013 curodd Dinas Abertawe Ddinas Bradford 5–0 yn Wembley i ennill Cwpan y Gynghrair, anrhydedd fawr gyntaf y clwb yn ei gan mlynedd.[[cite:tb-swansea-itv]]",
        "|| Rownd derfynol | 24 Chwefror 2013, Wembley",
        "|| Sgôr | Dinas Abertawe 5, Dinas Bradford 0",
        "|| Rheolwr | Michael Laudrup",
        "|| Seren y gêm | Nathan Dyer",
        "## Coroni tymor y canmlwyddiant",
        "Sgoriodd Nathan Dyer ddwywaith, Michu unwaith a Jonathan de Guzmán ddwywaith, un ohonynt o’r smotyn. Nid oedd unrhyw rownd derfynol Cwpan y Gynghrair erioed wedi’i hennill o gymaint.[[cite:tb-swansea-itv]]",
        "Dyma’r tro cyntaf i’r cwpan fynd i glwb o’r tu allan i Loegr.[[cite:g39-c4-swansea]]",
        "!! west",
        "## I Ewrop",
        "Aeth y fuddugoliaeth ag Abertawe i Gynghrair Europa ar gyfer tymor 2013–14.[[cite:g17-bbc-lc-final,tb-swansea-itv,g17-bbc-uefa-2012]]",
    ],
    refs=[SPORT_WALES, JOHNES],
)

LONG["The NATO summit"] = dict(
    top="leaders",
    figs={
        'leaders': fig('2014 NATO Summit with heads of state, September 2014.jpg', 'US Secretary of Defense', BY2, 'Heads of state at the NATO summit in Wales, 5 September 2014', 'Penaethiaid gwladwriaethau yn uwchgynhadledd NATO yng Nghymru, 5 Medi 2014', 4928, 3280),
        'castle': fig('NATO Summit 2014 Cardiff Castle Security (1).jpg', 'Sean Kisby', SA4, 'The steel fence and police outside Cardiff Castle during the summit', 'Y ffens ddur a’r heddlu y tu allan i Gastell Caerdydd yn ystod yr uwchgynhadledd', 840, 630),
        'resort': fig('The Resort Hotel, Celtic Manor Resort.jpg', 'Ian Capper', SA2, 'The Resort Hotel, Celtic Manor, Newport', 'Gwesty’r Resort, y Celtic Manor, Casnewydd', 640, 426),
    },
    en=[
        "On 4 and 5 September 2014 the leaders of NATO met at the Celtic Manor outside Newport, with other meetings in and around Cardiff.[[cite:g18-crs-nato,tb-nato-gov,g18-bbc-nato-numbers]] It was the largest gathering of world leaders the UK had ever hosted.[[cite:tb-nato-gov]]",
        "|| Dates | 4 and 5 September 2014",
        "|| Place | The Celtic Manor, Newport",
        "|| Leaders | About 60",
        "|| Police | 9,500",
        "## The world comes to Newport",
        "Among the leaders were Barack Obama, Angela Merkel, François Hollande and David Cameron, the host, with 70 foreign ministers, 70 defence ministers and more than 2,000 journalists.[[cite:tb-nato-itv,g18-guardian-nato-ukraine,g18-usat-nato]]",
        "!! resort",
        "The Celtic Manor took on more than 800 extra staff, and twelve miles of fencing nine feet high made a ring of steel around the meetings.[[cite:tb-nato-itv]]",
        "!! castle",
        "## The Wales Summit Declaration",
        "The summit agreed the Wales Summit Declaration and a Readiness Action Plan, and the allies pledged to move towards spending two per cent of their wealth on defence within a decade. Beforehand Admiral James Stavridis, NATO’s former Supreme Allied Commander, had called it clearly the most important summit since the fall of the Berlin Wall.[[cite:g18-crs-nato,g18-gov-transatlantic,g18-usat-nato]]",
    ],
    cy=[
        "Ar 4 a 5 Medi 2014 cyfarfu arweinwyr NATO yn y Celtic Manor y tu allan i Gasnewydd, gyda chyfarfodydd eraill yng Nghaerdydd a’r cyffiniau.[[cite:g18-crs-nato,tb-nato-gov,g18-bbc-nato-numbers]] Hwn oedd y cynulliad mwyaf o arweinwyr y byd a gynhaliwyd erioed yn y Deyrnas Unedig.[[cite:tb-nato-gov]]",
        "|| Dyddiadau | 4 a 5 Medi 2014",
        "|| Lle | Y Celtic Manor, Casnewydd",
        "|| Arweinwyr | Tua 60",
        "|| Heddlu | 9,500",
        "## Y byd yn dod i Gasnewydd",
        "Ymhlith yr arweinwyr roedd Barack Obama, Angela Merkel, François Hollande a David Cameron, y gwesteiwr, gyda 70 o weinidogion tramor, 70 o weinidogion amddiffyn a thros 2,000 o newyddiadurwyr.[[cite:tb-nato-itv,g18-guardian-nato-ukraine,g18-usat-nato]]",
        "!! resort",
        "Cyflogodd y Celtic Manor dros 800 o staff ychwanegol, a gwnaeth deuddeg milltir o ffens naw troedfedd o uchder gylch dur o amgylch y cyfarfodydd.[[cite:tb-nato-itv]]",
        "!! castle",
        "## Datganiad Uwchgynhadledd Cymru",
        "Cytunodd yr uwchgynhadledd ar Ddatganiad Uwchgynhadledd Cymru a Chynllun Gweithredu Parodrwydd, ac addawodd y cynghreiriaid symud tuag at wario dau y cant o’u cyfoeth ar amddiffyn o fewn degawd. Ymlaen llaw roedd y Llyngesydd James Stavridis, cyn-Brif Gadlywydd y Cynghreiriaid yn NATO, wedi’i galw’n amlwg yr uwchgynhadledd bwysicaf ers cwymp Wal Berlin.[[cite:g18-crs-nato,g18-gov-transatlantic,g18-usat-nato]]",
    ],
    refs=[JOHNES, ENCYC],
)

LONG["The Future Generations Act"] = dict(
    top="howe",
    figs={
        'howe': fig('Sophie Howe Change Now.jpg', 'ChangeNOW', BY2, 'Sophie Howe, the first Future Generations Commissioner, speaking in 2022', 'Sophie Howe, Comisiynydd cyntaf Cenedlaethau’r Dyfodol, yn siarad yn 2022', 5000, 3333),
        'portrait': fig('Official portrait of Sophie Howe (cropped).jpg', 'UK Government', OGL1, 'Sophie Howe, Future Generations Commissioner for Wales', 'Sophie Howe, Comisiynydd Cenedlaethau’r Dyfodol Cymru', 490, 654),
    },
    en=[
        "In 2015 Wales became the first country in the world to pass a law in the interests of future generations.[[cite:tb-fg-commissioner]]",
        "|| Royal Assent | 29 April 2015",
        "|| In force | April 2016",
        "|| Goals | Seven",
        "|| First Commissioner | Sophie Howe, 2016 to 2023",
        "## Seven goals",
        "The Act sets seven goals: a prosperous Wales, a resilient Wales, a healthier Wales, a more equal Wales, a Wales of cohesive communities, a Wales of vibrant culture and thriving Welsh language, and a globally responsible Wales.[[cite:g39-leg-wfg4,g39-fgc-act]]",
        "Public bodies are to work in five ways: thinking for the long term, preventing problems, joining things up, working together and involving people.[[cite:g39-leg-wfg5,g39-fgc-act]]",
        "!! portrait",
        "## What Wales does today",
        "Nikhil Seth, then an Assistant Secretary General of the United Nations, said: “What Wales is doing today, the world will do tomorrow.”[[cite:tb-fg-commissioner]]",
        "Money that would have gone on a motorway through a nature reserve went to sustainable travel instead, and the Act lies at the core of the new curriculum for schools.[[cite:tb-fg-commissioner]]",
    ],
    cy=[
        "Yn 2015 Cymru oedd y wlad gyntaf yn y byd i basio deddf er budd cenedlaethau’r dyfodol.[[cite:tb-fg-commissioner]]",
        "|| Cydsyniad Brenhinol | 29 Ebrill 2015",
        "|| Mewn grym | Ebrill 2016",
        "|| Nodau | Saith",
        "|| Comisiynydd cyntaf | Sophie Howe, 2016 hyd 2023",
        "## Saith nod",
        "Mae’r Ddeddf yn gosod saith nod: Cymru lewyrchus, Cymru gydnerth, Cymru iachach, Cymru sy’n fwy cyfartal, Cymru o gymunedau cydlynus, Cymru â diwylliant bywiog lle mae’r Gymraeg yn ffynnu, a Chymru sy’n gyfrifol ar lefel fyd-eang.[[cite:g39-leg-wfg4,g39-fgc-act]]",
        "Mae cyrff cyhoeddus i weithio mewn pum ffordd: meddwl yn yr hirdymor, atal problemau, cydgysylltu, cydweithio a chynnwys pobl.[[cite:g39-leg-wfg5,g39-fgc-act]]",
        "!! portrait",
        "## Yr hyn y mae Cymru’n ei wneud heddiw",
        "Meddai Nikhil Seth, Is-Ysgrifennydd Cyffredinol Cynorthwyol y Cenhedloedd Unedig ar y pryd: “Yr hyn y mae Cymru’n ei wneud heddiw, bydd y byd yn ei wneud yfory.”[[cite:tb-fg-commissioner]]",
        "Aeth arian a fyddai wedi mynd ar draffordd drwy warchodfa natur at deithio cynaliadwy yn lle hynny, ac mae’r Ddeddf wrth galon y cwricwlwm newydd i’r ysgolion.[[cite:tb-fg-commissioner]]",
    ],
    refs=[FUTUREGEN, FG_SITE],
)

LONG["Euro 2016"] = dict(
    top="mural",
    figs={
        'mural': fig('Welsh “still here” mural depicting footballer Gareth Bale, Bangor, 2023.jpg', 'Melenn14', CC0, 'A Yma o Hyd mural of Gareth Bale in Bangor, 2023', 'Murlun Yma o Hyd o Gareth Bale ym Mangor, 2023', 3472, 3472),
        'parade': fig('Gareth Bale Euro 2016 parade.png', 'Jon Candy', SA2, 'Gareth Bale at the homecoming in Cardiff, July 2016', 'Gareth Bale yn y croeso adref yng Nghaerdydd, Gorffennaf 2016', 525, 788),
    },
    en=[
        "On 1 July 2016, in Lille, Wales beat Belgium 3–1 to reach the semi-finals of the European Championship, the first semi-final of a major tournament in their history.[[cite:tb-euro-442]]",
        "|| Quarter-final | 1 July 2016, Lille",
        "|| Score | Wales 3, Belgium 1",
        "|| Scorers | Williams, Robson-Kanu, Vokes",
        "|| Manager | Chris Coleman",
        "## The night in Lille",
        "Radja Nainggolan put Belgium ahead. Ashley Williams headed in Aaron Ramsey’s corner, Hal Robson-Kanu put Wales in front after a cross from Ramsey, and Sam Vokes headed the third from Chris Gunter’s cross.[[cite:tb-euro-442]]",
        "!! parade",
        "## Fifty-eight years",
        "It was Wales’s first quarter-final since the World Cup of 1958, and in the semi-final they met Portugal.[[cite:tb-euro-442]]",
        "Gareth Bale scored in all three of Wales’s group games at that tournament. He went on to win 111 caps and score 41 goals for his country, both records for the men’s team.[[cite:g39-sky-bale]]",
    ],
    cy=[
        "Ar 1 Gorffennaf 2016, yn Lille, curodd Cymru Wlad Belg 3–1 i gyrraedd rownd gynderfynol Pencampwriaeth Ewrop, y rownd gynderfynol gyntaf mewn twrnamaint mawr yn eu hanes.[[cite:tb-euro-442]]",
        "|| Rownd gogynderfynol | 1 Gorffennaf 2016, Lille",
        "|| Sgôr | Cymru 3, Gwlad Belg 1",
        "|| Sgorwyr | Williams, Robson-Kanu, Vokes",
        "|| Rheolwr | Chris Coleman",
        "## Y noson yn Lille",
        "Rhoddodd Radja Nainggolan Wlad Belg ar y blaen. Peniodd Ashley Williams gic gornel Aaron Ramsey i’r rhwyd, rhoddodd Hal Robson-Kanu Gymru ar y blaen wedi croesiad gan Ramsey, a pheniodd Sam Vokes y drydedd o groesiad Chris Gunter.[[cite:tb-euro-442]]",
        "!! parade",
        "## Wedi 58 mlynedd",
        "Hon oedd rownd gogynderfynol gyntaf Cymru ers Cwpan y Byd 1958, ac yn y rownd gynderfynol cwrddon nhw â Phortiwgal.[[cite:tb-euro-442]]",
        "Sgoriodd Gareth Bale ym mhob un o dair gêm grŵp Cymru yn y twrnamaint hwnnw. Aeth ymlaen i ennill 111 o gapiau a sgorio 41 o goliau dros ei wlad, y ddau’n record i dîm y dynion.[[cite:g39-sky-bale]]",
    ],
    refs=[RED_DRAGONS, SPORT_WALES],
)

LONG["A million Welsh speakers"] = dict(
    top="maesd",
    figs={
        'maesd': fig('Pebyll Maes D yn yr Eisteddfod Genedlaethol 2024.jpg', 'Sionk', SA4, 'The tents of Maes D, the learners’ area, at the National Eisteddfod in Pontypridd, 2024', 'Pebyll Maes D, maes y dysgwyr, yn yr Eisteddfod Genedlaethol ym Mhontypridd, 2024', 1600, 1200),
        'map': fig('Welsh speakers in the 2021 census.svg', 'Isochrone', SA4, 'Where Welsh was spoken in the census of 2021', 'Lle siaredid y Gymraeg yng nghyfrifiad 2021', 512, 561),
        'maesd26': fig('Maes D yr Eisteddfod 2026.jpg', 'Sionk', BY4, 'Maes D at the National Eisteddfod in Pembrokeshire, 2026', 'Maes D yn yr Eisteddfod Genedlaethol yn Sir Benfro, 2026', 1800, 1200),
    },
    en=[
        "On 11 July 2017 the First Minister, Carwyn Jones, and the minister for the Welsh language, Alun Davies, launched Cymraeg 2050: A million Welsh speakers.[[cite:tb-c2050-gov]]",
        "|| Launched | 11 July 2017",
        "|| Goal | A million speakers by 2050",
        "|| Daily use | From 10 to 20 per cent",
        "|| Set in law | 2025",
        "## Nearly twice as many",
        "The plan aims for a million Welsh speakers by 2050, and for the share who speak Welsh every day to rise from 10 to 20 per cent.[[cite:tb-c2050-gov]]",
        "!! map",
        "## Schools and nursery groups",
        "Welsh-medium education is to grow from 22 per cent of each year group to 30 per cent by 2031 and 40 per cent by 2050, with 150 more nursery groups over ten years and more teachers able to teach through Welsh.[[cite:tb-c2050-gov]]",
        "In 2025 the Senedd passed a law that holds to the target of at least a million speakers and aims for every pupil to leave school able to use Welsh on their own.[[cite:wr-act2025]]",
        "!! maesd26",
    ],
    cy=[
        "Ar 11 Gorffennaf 2017 lansiodd y Prif Weinidog, Carwyn Jones, a’r gweinidog dros y Gymraeg, Alun Davies, Cymraeg 2050: Miliwn o siaradwyr.[[cite:tb-c2050-gov]]",
        "|| Lansiwyd | 11 Gorffennaf 2017",
        "|| Nod | Miliwn o siaradwyr erbyn 2050",
        "|| Defnydd bob dydd | O 10 i 20 y cant",
        "|| Mewn cyfraith | 2025",
        "## Bron ddwywaith cymaint",
        "Nod y cynllun yw miliwn o siaradwyr Cymraeg erbyn 2050, a bod cyfran y rhai sy’n siarad Cymraeg bob dydd yn codi o 10 i 20 y cant.[[cite:tb-c2050-gov]]",
        "!! map",
        "## Ysgolion a chylchoedd meithrin",
        "Mae addysg cyfrwng Cymraeg i dyfu o 22 y cant o bob grŵp blwyddyn i 30 y cant erbyn 2031 a 40 y cant erbyn 2050, gyda 150 yn rhagor o gylchoedd meithrin dros ddeng mlynedd a rhagor o athrawon a all ddysgu drwy’r Gymraeg.[[cite:tb-c2050-gov]]",
        "Yn 2025 pasiodd y Senedd ddeddf sy’n glynu wrth y nod o filiwn o siaradwyr o leiaf, gyda’r nod i bob disgybl adael yr ysgol yn gallu defnyddio’r Gymraeg yn annibynnol.[[cite:wr-act2025]]",
        "!! maesd26",
    ],
    refs=[GOV_WALES, JANET_DAVIES_LANG],
)

LONG["Geraint Thomas wins the Tour"] = dict(
    top="alpe",
    figs={
        'alpe': fig('Tour de France 2018, Stage 12, Geraint Thomas.jpg', 'Konstantin Kleine', SA4, 'Geraint Thomas in the yellow jersey on the climb to Alpe d’Huez, 19 July 2018', 'Geraint Thomas yn y crys melyn ar y dringo i Alpe d’Huez, 19 Gorffennaf 2018', 987, 1308),
        'yellow': fig('12ème étape Tour de France 2018 (Maillot jaune à St-Jean-de-Maurienne).JPG', 'Florian Pépellin', SA4, 'The yellow jersey at Saint-Jean-de-Maurienne, stage 12', 'Y crys melyn yn Saint-Jean-de-Maurienne, cymal 12', 2814, 2087),
        'pau': fig('2018 Tour de France -18 Pau (42999257424).jpg', 's.yuki', BY2, 'The Tour de France at Pau, 2018', 'Y Tour de France yn Pau, 2018', 6000, 4000),
    },
    en=[
        "In 2018 Geraint Thomas of Cardiff became the first Welshman to win the Tour de France, and the third Briton.[[cite:g18-cw-gt21,g18-bbc-gt-wins]]",
        "|| Born | Cardiff, 25 May 1986",
        "|| First club | The Maindy Flyers, at ten",
        "|| Stages won | La Rosière and Alpe d’Huez",
        "|| Olympic gold | 2008 and 2012",
        "## From Maindy to the Alps",
        "He began cycling at ten with the Maindy Flyers, won Olympic gold in the team pursuit in 2008 and 2012, and took Commonwealth gold in the road race in 2014.[[cite:g18-cw-gt21,g18-gov-gt-stdavid,g18-guardian-gt2014]]",
        "!! yellow",
        "## Alpe d’Huez in yellow",
        "He won stage 11 at La Rosière and stage 12 at Alpe d’Huez. Wearing the yellow jersey, he became the first British rider to win a Tour stage on Alpe d’Huez.[[cite:g18-cw-gt-stage11,g39-cw-alpe]]",
        "!! pau",
        "## Home to Cardiff",
        "On 9 August 2018 more than 3,000 people greeted him outside the Senedd, and 8,000 lined the streets of Cardiff as he rode to Cardiff Castle.[[cite:g39-bbc-gt-home]] He came second in the Tour in 2019, behind his teammate Egan Bernal, and third in 2022, which made him only the ninth rider ever to finish on all three steps of its podium.[[cite:g39-cn-gt-podium,g39-cw-gt-podium]]",
    ],
    cy=[
        "Yn 2018 Geraint Thomas o Gaerdydd oedd y Cymro cyntaf i ennill y Tour de France, a’r trydydd Prydeiniwr.[[cite:g18-cw-gt21,g18-bbc-gt-wins]]",
        "|| Ganed | Caerdydd, 25 Mai 1986",
        "|| Clwb cyntaf | Y Maindy Flyers, yn ddeg oed",
        "|| Cymalau a enillodd | La Rosière ac Alpe d’Huez",
        "|| Aur Olympaidd | 2008 a 2012",
        "## O Maindy i’r Alpau",
        "Dechreuodd seiclo yn ddeg oed gyda’r Maindy Flyers, enillodd aur Olympaidd yn y ras ymlid tîm yn 2008 a 2012, a chipio aur y Gymanwlad yn y ras ffordd yn 2014.[[cite:g18-cw-gt21,g18-gov-gt-stdavid,g18-guardian-gt2014]]",
        "!! yellow",
        "## Alpe d’Huez yn y crys melyn",
        "Enillodd gymal 11 yn La Rosière a chymal 12 yn Alpe d’Huez. Yn gwisgo’r crys melyn, ef oedd y reidiwr Prydeinig cyntaf i ennill cymal o’r Tour ar Alpe d’Huez.[[cite:g18-cw-gt-stage11,g39-cw-alpe]]",
        "!! pau",
        "## Adref i Gaerdydd",
        "Ar 9 Awst 2018 croesawyd ef gan fwy na 3,000 o bobl y tu allan i’r Senedd, a safodd 8,000 ar strydoedd Caerdydd wrth iddo seiclo i Gastell Caerdydd.[[cite:g39-bbc-gt-home]] Daeth yn ail yn y Tour yn 2019, y tu ôl i’w gyd-aelod Egan Bernal, ac yn drydydd yn 2022, gan ddod yn ddim ond y nawfed reidiwr erioed i orffen ar bob un o dri gris ei bodiwm.[[cite:g39-cn-gt-podium,g39-cw-gt-podium]]",
    ],
    refs=[TOUR_G, SPORT_WALES],
)

LONG["Another Grand Slam"] = dict(
    top="alunwyn",
    figs={
        'alunwyn': fig('Alun Wyn Jones 2019.jpg', 'Senedd Cymru', BY2, 'Alun Wyn Jones at the Grand Slam homecoming, March 2019', 'Alun Wyn Jones yn y croeso adref wedi’r Gamp Lawn, Mawrth 2019', 1640, 2188),
        'gatland': fig('Warren Gatland. Wales Grand Slam Celebration, Senedd 19 March 2012 Warren Gatland. Dathliadau Camp Lawn Cymru, Senedd 19 Mawrth 2012 (7008503787).jpg', 'Senedd Cymru', BY2, 'Warren Gatland at the Senedd, celebrating the Grand Slam of 2012', 'Warren Gatland yn y Senedd, yn dathlu Camp Lawn 2012', 4288, 2848),
    },
    en=[
        "On 16 March 2019 Wales beat Ireland 25–7 in Cardiff to win every match of the Six Nations, a Grand Slam, their third in eleven years.[[cite:g17-bbc-wales-2019]]",
        "|| Won | All five matches",
        "|| Points | 114 for, 65 against",
        "|| Captain | Alun Wyn Jones",
        "|| Coach | Warren Gatland",
        "## From 16–0 down in Paris",
        "The campaign began in Paris on 1 February, where Wales came back to win 24–19 after trailing 16–0 at half-time, the biggest comeback in their history. On 23 February they beat England 21–13 in Cardiff, a twelfth win in a row that broke a record more than a century old.[[cite:g18-guardian-fra-wal19,g18-guardian-eng19]]",
        "Against Ireland, Hadleigh Parkes gathered Gareth Anscombe’s chip for a try in the very first minutes, and Wales led 16–0 at half-time.[[cite:g17-bbc-wales-2019]]",
        "!! gatland",
        "## Records",
        "It was the third Grand Slam under Warren Gatland, after 2008 and 2012, and in his fiftieth and last Six Nations match in charge he became the first coach in the history of the championship to win three.[[cite:g17-bbc-wales-2019]]",
        "The captain, Alun Wyn Jones, was named player of the tournament, and the win over Ireland stretched Wales’s record-breaking winning run to fourteen matches.[[cite:g18-bbc-awj-spoty19,g17-bbc-wales-2019]]",
    ],
    cy=[
        "Ar 16 Mawrth 2019 curodd Cymru Iwerddon 25–7 yng Nghaerdydd i ennill pob gêm yn y Chwe Gwlad, Camp Lawn, eu trydedd mewn un mlynedd ar ddeg.[[cite:g17-bbc-wales-2019]]",
        "|| Enillwyd | Pob un o’r pum gêm",
        "|| Pwyntiau | 114 o blaid, 65 yn erbyn",
        "|| Capten | Alun Wyn Jones",
        "|| Hyfforddwr | Warren Gatland",
        "## O 16–0 ar ei hôl hi ym Mharis",
        "Dechreuodd yr ymgyrch ym Mharis ar 1 Chwefror, lle daeth Cymru’n ôl i ennill 24–19 wedi bod 16–0 ar ei hôl hi ar hanner amser, y dychweliad mwyaf yn eu hanes. Ar 23 Chwefror curasant Loegr 21–13 yng Nghaerdydd, deuddegfed buddugoliaeth yn olynol a dorrodd record a oedd yn fwy na chanrif oed.[[cite:g18-guardian-fra-wal19,g18-guardian-eng19]]",
        "Yn erbyn Iwerddon, daliodd Hadleigh Parkes gic fach Gareth Anscombe am gais yn y munudau cyntaf un, ac roedd Cymru 16–0 ar y blaen ar hanner amser.[[cite:g17-bbc-wales-2019]]",
        "!! gatland",
        "## Recordiau",
        "Hon oedd y drydedd Gamp Lawn dan Warren Gatland, wedi 2008 a 2012, ac yn ei hanner canfed gêm Chwe Gwlad a’r olaf wrth y llyw ef oedd yr hyfforddwr cyntaf yn hanes y bencampwriaeth i ennill tair.[[cite:g17-bbc-wales-2019]]",
        "Enwyd y capten, Alun Wyn Jones, yn chwaraewr y bencampwriaeth, ac estynnodd y fuddugoliaeth dros Iwerddon rediad di-guro record Cymru i bedair gêm ar ddeg.[[cite:g18-bbc-awj-spoty19,g17-bbc-wales-2019]]",
    ],
    refs=[SPORT_WALES, JOHNES],
)

LONG["Cofiwch Dryweryn across Wales"] = dict(
    top="wall",
    figs={
        'wall': fig('Cofiwch Dryweryn (after 2019 repair) Llanrhystud.jpg 01.jpg', 'Peter Brown', SA4, 'The Cofiwch Dryweryn wall near Llanrhystud after its repair in 2019', 'Wal Cofiwch Dryweryn ger Llanrhystud wedi’i hatgyweirio yn 2019', 4640, 3480),
        'ruthin': fig('Cofiwch Dryweryn, Ysgol Pen Barras, Rhuthun 01.jpg', 'Llywelyn2000', SA4, 'Cofiwch Dryweryn painted by the pupils of Ysgol Pen Barras, Ruthin', 'Cofiwch Dryweryn wedi’i baentio gan ddisgyblion Ysgol Pen Barras, Rhuthun', 4896, 3672),
        'bridgend': fig('Murlun o’r graffiti ‘Cofiwch Dryweryn’ ym Mhenybont ar Ogwr.jpg', 'Hywel72', SA4, 'A Cofiwch Dryweryn mural in Bridgend, 2019', 'Murlun Cofiwch Dryweryn ym Mhen-y-bont ar Ogwr, 2019', 3024, 3024),
    },
    en=[
        "On the night of Friday 12 April 2019 part of the Cofiwch Dryweryn wall near Llanrhystud was smashed, a day after it had been repainted. Volunteers from Aberystwyth stepped in to build it up again.[[cite:g18-bbc-cof-rebuilt]]",
        "|| Wall | Near Llanrhystud, on the A487",
        "|| First painted | Early 1960s, by Meic Stephens",
        "|| Knocked down | 12 April 2019",
        "|| Rebuilt | 13 April 2019",
        "## Remember Tryweryn",
        "Meic Stephens painted the words, Cofiwch Tryweryn, on the wall of an old barn about a mile north of Llanrhystud in the autumn of 1963 or 1964, and other hands later put right the mutation. After the attack of 2019 more than £1,000 was raised to secure the wall’s future.[[cite:g18-bbccf-meic,g15-bbc-meicstephens,g18-bbc-cof-rebuilt]]",
        "In February 2019 the slogan had been painted over with the word Elvis, and was put right within days.[[cite:g18-bbc-cof-elvis,g18-bbccf-cof-red,g18-bbc-cof-rebuilt]]",
        "!! ruthin",
        "## A hundred walls",
        "In the weeks that followed more than a hundred new murals were painted across Wales, on quarry ruins, coal tips, pubs, shops and bus shelters, and tributes appeared as far afield as Chicago and Ohio.[[cite:pcw-cofiwch,tx-cof-pcwblog,tx-cof-wo]]",
        "!! bridgend",
    ],
    cy=[
        "Nos Wener 12 Ebrill 2019 chwalwyd rhan o wal Cofiwch Dryweryn ger Llanrhystud, ddiwrnod wedi iddi gael ei hailbaentio. Camodd gwirfoddolwyr o Aberystwyth i mewn i’w hailgodi.[[cite:g18-bbc-cof-rebuilt]]",
        "|| Wal | Ger Llanrhystud, ar yr A487",
        "|| Paentiwyd gyntaf | Dechrau’r 1960au, gan Meic Stephens",
        "|| Bwriwyd i lawr | 12 Ebrill 2019",
        "|| Ailgodwyd | 13 Ebrill 2019",
        "## Cofiwch Dryweryn",
        "Paentiodd Meic Stephens y geiriau, Cofiwch Tryweryn, ar wal hen ysgubor tua milltir i’r gogledd o Lanrhystud yn hydref 1963 neu 1964, a chywirodd dwylo eraill y treiglad yn ddiweddarach. Wedi ymosodiad 2019 codwyd dros £1,000 i ddiogelu dyfodol y wal.[[cite:g18-bbccf-meic,g15-bbc-meicstephens,g18-bbc-cof-rebuilt]]",
        "Ym mis Chwefror 2019 roedd y slogan wedi’i baentio drosodd â’r gair Elvis, a’i adfer o fewn dyddiau.[[cite:g18-bbc-cof-elvis,g18-bbccf-cof-red,g18-bbc-cof-rebuilt]]",
        "!! ruthin",
        "## Cant o waliau",
        "Yn yr wythnosau wedyn paentiwyd dros gant o furluniau newydd ledled Cymru, ar adfeilion chwareli, tomenni glo, tafarnau, siopau a llochesi bysiau, ac ymddangosodd teyrngedau mor bell â Chicago ac Ohio.[[cite:pcw-cofiwch,tx-cof-pcwblog,tx-cof-wo]]",
        "!! bridgend",
    ],
    refs=[TRYWERYN_DAWN, JOHNES],
)

LONG["Senedd Cymru"] = dict(
    top="sign",
    figs={
        'sign': fig('Senedd Cymru sign at the Senedd building.jpg', 'Seth Whales', SA4, 'The Senedd Cymru sign at the Senedd building', 'Arwydd Senedd Cymru wrth adeilad y Senedd', 4032, 3024),
        'chamber': fig('Inside the chamber, Senedd Cymru - geograph.org.uk - 7640044.jpg', 'Alan Hughes', SA2, 'Inside the chamber of Senedd Cymru, 2023', 'Y tu mewn i siambr Senedd Cymru, 2023', 4032, 3024),
    },
    en=[
        "On 6 May 2020 the National Assembly took a new name: Senedd Cymru, the Welsh Parliament.[[cite:g18-senedd-names,g17-senedd-history]]",
        "|| Renamed | 6 May 2020",
        "|| The law | Senedd and Elections (Wales) Act 2020",
        "|| Royal Assent | 15 January 2020",
        "|| Languages | Welsh and English",
        "## From Assembly to Senedd",
        "The Government of Wales Act 2006 had widened the Assembly’s powers, and the referendum of 2011 gave it direct powers to make laws in twenty devolved areas. The new name came with the Senedd and Elections (Wales) Act 2020.[[cite:g17-senedd-history,g17-bbc-ref2011,g18-senedd-names]]",
        "!! chamber",
        "## A parliament in two languages",
        "The Senedd is a bilingual body: by law Welsh and English are both official languages of its proceedings, with interpretation from one to the other and its papers published in both.[[cite:g39-leg-offlang]]",
    ],
    cy=[
        "Ar 6 Mai 2020 cymerodd y Cynulliad Cenedlaethol enw newydd: Senedd Cymru, the Welsh Parliament.[[cite:g18-senedd-names,g17-senedd-history]]",
        "|| Ailenwyd | 6 Mai 2020",
        "|| Y gyfraith | Deddf Senedd ac Etholiadau (Cymru) 2020",
        "|| Cydsyniad Brenhinol | 15 Ionawr 2020",
        "|| Ieithoedd | Cymraeg a Saesneg",
        "## O Gynulliad i Senedd",
        "Roedd Deddf Llywodraeth Cymru 2006 wedi ehangu pwerau’r Cynulliad, a rhoddodd refferendwm 2011 bwerau uniongyrchol iddo i wneud deddfau mewn ugain maes datganoledig. Daeth yr enw newydd gyda Deddf Senedd ac Etholiadau (Cymru) 2020.[[cite:g17-senedd-history,g17-bbc-ref2011,g18-senedd-names]]",
        "!! chamber",
        "## Senedd mewn dwy iaith",
        "Corff dwyieithog yw’r Senedd: yn ôl y gyfraith mae’r Gymraeg a’r Saesneg ill dwy yn ieithoedd swyddogol ei thrafodion, gyda chyfieithu o’r naill i’r llall a’i phapurau’n cael eu cyhoeddi yn y ddwy.[[cite:g39-leg-offlang]]",
    ],
    refs=[SENEDD_SITE, WALES_SAYS_YES],
)

LONG["Votes at sixteen"] = dict(
    top="dinas",
    figs={
        'dinas': fig('Gorsaf bleidleisio-polling station, Dinas - geograph.org.uk - 1844323.jpg', 'ceridwen', SA2, 'Gorsaf bleidleisio, a polling station in Dinas', 'Gorsaf bleidleisio yn Ninas', 800, 600),
        'barry': fig('Polling station in Barry 2024-07-04.jpg', 'Suntooooth', SA4, 'A polling station in Barry', 'Gorsaf bleidleisio yn y Barri', 2572, 3434),
    },
    en=[
        "On Thursday 6 May 2021 sixteen and seventeen-year-olds cast their votes in Wales for the first time, and so did foreign nationals living legally in Wales.[[cite:g18-senedd-names,tx-v16-senedd,g18-senres-turnout21]]",
        "|| Polling day | 6 May 2021",
        "|| New young voters | About 70,000",
        "|| Turnout | 46.6 per cent",
        "|| First Minister | Mark Drakeford",
        "## The widest vote since 1969",
        "It was the largest widening of the vote in Wales since 1969.[[cite:g18-senedd-names,tx-v16-senedd]]",
        "!! barry",
        "## The result",
        "Labour won 30 of the 60 seats, one short of a majority, and Plaid Cymru 13, and Mark Drakeford stayed on as First Minister.[[cite:g18-guardian-coop21,g17-senedd-election-2026]]",
    ],
    cy=[
        "Ddydd Iau 6 Mai 2021 bwriodd pobl ifanc un ar bymtheg ac ail ar bymtheg oed eu pleidlais yng Nghymru am y tro cyntaf, a dinasyddion tramor sy’n byw’n gyfreithlon yng Nghymru hefyd.[[cite:g18-senedd-names,tx-v16-senedd,g18-senres-turnout21]]",
        "|| Diwrnod pleidleisio | 6 Mai 2021",
        "|| Pleidleiswyr ifanc newydd | Tua 70,000",
        "|| Pleidleisiodd | 46.6 y cant",
        "|| Prif Weinidog | Mark Drakeford",
        "## Y bleidlais ehangaf ers 1969",
        "Dyma’r estyniad mwyaf ar yr hawl i bleidleisio yng Nghymru ers 1969.[[cite:g18-senedd-names,tx-v16-senedd]]",
        "!! barry",
        "## Y canlyniad",
        "Enillodd Llafur 30 o’r 60 sedd, un yn brin o fwyafrif, a Phlaid Cymru 13, ac arhosodd Mark Drakeford yn Brif Weinidog.[[cite:g18-guardian-coop21,g17-senedd-election-2026]]",
    ],
    refs=[SENEDD_SITE, WALES_SAYS_YES],
)

LONG["The slate landscape, World Heritage"] = dict(
    top="dinorwig",
    figs={
        'dinorwig': fig('Chwarel Dinorwig World Heritage Site, from a drone 02.jpg', 'Llywelyn2000', SA4, 'Chwarel Dinorwig at sunset, from the air', 'Chwarel Dinorwig ar fachlud haul, o’r awyr', 4032, 3024),
        'penrhyn': fig('Aerial image of Penrhyn Quarry, Carnedd y Filiast and surrounding Eryri National Park 07.jpg', 'Llywelyn2000', SA4, 'Penrhyn quarry from the air, with Carnedd y Filiast', 'Chwarel y Penrhyn o’r awyr, gyda Charnedd y Filiast', 4032, 3024),
        'charles': fig('Penrhyn Slate Quarry (1534231).jpg', 'Geoff Charles', SA4, 'Penrhyn Slate Quarry, photographed by Geoff Charles', 'Chwarel Lechi’r Penrhyn, wedi’i thynnu gan Geoff Charles', 1822, 1200),
    },
    en=[
        "In July 2021 the slate landscape of north-west Wales (Gwynedd) was inscribed by UNESCO as a World Heritage Site, the UK’s thirty-third.[[cite:g13-bbc-slatewhs,sl-unesco]]",
        "|| Inscribed | 28 July 2021",
        "|| Parts | Six",
        "|| Railways | Ffestiniog and Talyllyn",
        "|| Slate sent to | Ireland, France, Germany, the United States",
        "## Roofing the world",
        "By the late 19th century the region produced about a third of the world’s roofing slates.[[cite:slate-unesco]]",
        "Its slate was sent all over the world, and its skilled quarrymen took their craft to the slate industries of the United States, continental Europe and Ireland.[[cite:pd-unesco,g13-bbc-slatewhs]]",
        "!! penrhyn",
        "## Six parts",
        "The site has six parts: Penrhyn Quarry and Dyffryn Ogwen; Dinorwig Quarry; Dyffryn Nantlle; the Gorseddau and Prince of Wales quarries; Ffestiniog and Porthmadog, with the Ffestiniog Railway; and Abergynolwyn and Bryn Eglwys, with the Talyllyn Railway.[[cite:sl-unesco]]",
        "!! charles",
    ],
    cy=[
        "Ym mis Gorffennaf 2021 rhoddwyd tirwedd llechi gogledd-orllewin Cymru (Gwynedd) gan UNESCO ar Restr Treftadaeth y Byd, y trydydd safle ar ddeg ar hugain yn y Deyrnas Unedig.[[cite:g13-bbc-slatewhs,sl-unesco]]",
        "|| Ar y Rhestr | 28 Gorffennaf 2021",
        "|| Rhannau | Chwech",
        "|| Rheilffyrdd | Ffestiniog a Thalyllyn",
        "|| Aeth y llechi i | Iwerddon, Ffrainc, yr Almaen, yr Unol Daleithiau",
        "## Toi’r byd",
        "Erbyn diwedd y 19eg ganrif roedd yr ardal yn cynhyrchu tua thraean o lechi toi’r byd.[[cite:slate-unesco]]",
        "Anfonwyd ei llechi dros y byd i gyd, ac aeth ei chwarelwyr medrus â’u crefft i ddiwydiannau llechi’r Unol Daleithiau, cyfandir Ewrop ac Iwerddon.[[cite:pd-unesco,g13-bbc-slatewhs]]",
        "!! penrhyn",
        "## Chwe rhan",
        "Mae chwe rhan i’r safle: Chwarel y Penrhyn a Dyffryn Ogwen; Chwarel Dinorwig; Dyffryn Nantlle; chwareli Gorseddau a Prince of Wales; Ffestiniog a Phorthmadog, gyda Rheilffordd Ffestiniog; ac Abergynolwyn a Bryn Eglwys, gyda Rheilffordd Talyllyn.[[cite:sl-unesco]]",
        "!! charles",
    ],
    refs=[UNESCO_SLATE, LINDSAY_SLATE],
)

LONG["Back at the World Cup"] = dict(
    top="qatar",
    figs={
        'qatar': fig('Iran v Wales in the 2022 FIFA World Cup Match 17 - 04.jpg', 'Hossein Zohrevand', BY4, 'Wales play Iran at the World Cup in Qatar, 25 November 2022', 'Cymru’n chwarae Iran yng Nghwpan y Byd yn Qatar, 25 Tachwedd 2022', 800, 557),
        'cardiff': fig('Cardiff City Stadium Ground - geograph.org.uk - 6271141.jpg', 'Steve Barnes', SA2, 'Cardiff City Stadium, where Wales beat Ukraine', 'Stadiwm Dinas Caerdydd, lle curodd Cymru Wcráin', 4320, 3240),
    },
    en=[
        "On 21 November 2022, at the Ahmad Bin Ali Stadium in Qatar, Wales played at the World Cup for the first time since 1958.[[cite:tb-wc22-week]]",
        "|| Qualified | 5 June 2022, Wales 1, Ukraine 0",
        "|| First match | 21 November 2022, against the United States",
        "|| Score | Wales 1, USA 1",
        "|| Manager | Rob Page",
        "## The night against Ukraine",
        "On 5 June 2022 Gareth Bale’s free kick, won when Daniel James was fouled, was headed into his own net by Andriy Yarmolenko. Wayne Hennessey made save after save and was named man of the match.[[cite:tb-wc22-f365]]",
        "Before the play-off semi-final against Austria, the players had asked Dafydd Iwan to sing his song Yma o Hyd, written in 1982, at Cardiff City Stadium, and he sang it again before the final against Ukraine.[[cite:g18-guardian-ymaohyd,g18-bbc-iwan-bowsout,g18-wo-bale-ymaohyd]]",
        "!! cardiff",
        "## Qatar",
        "Timothy Weah scored for the United States, and Bale levelled from the penalty spot with eight minutes left, while the Welsh fans sang Hen Wlad Fy Nhadau in a way that sent shivers down the spine.[[cite:tb-wc22-week]]",
        "Bale, the most capped player and top scorer of Wales’s men’s team, had led his country to its first World Cup in 64 years.[[cite:g39-sky-bale,g39-rte-bale]][[cite:tb-wc22-f365]]",
    ],
    cy=[
        "Ar 21 Tachwedd 2022, yn Stadiwm Ahmad Bin Ali yn Qatar, chwaraeodd Cymru yng Nghwpan y Byd am y tro cyntaf ers 1958.[[cite:tb-wc22-week]]",
        "|| Cyrraedd | 5 Mehefin 2022, Cymru 1, Wcráin 0",
        "|| Gêm gyntaf | 21 Tachwedd 2022, yn erbyn yr Unol Daleithiau",
        "|| Sgôr | Cymru 1, UDA 1",
        "|| Rheolwr | Rob Page",
        "## Y noson yn erbyn Wcráin",
        "Ar 5 Mehefin 2022 peniodd Andriy Yarmolenko gic rydd Gareth Bale, a enillwyd pan faeddwyd Daniel James, i’w rwyd ei hun. Gwnaeth Wayne Hennessey arbediad ar ôl arbediad a’i enwi’n seren y gêm.[[cite:tb-wc22-f365]]",
        "Cyn y rownd gynderfynol ail gyfle yn erbyn Awstria, roedd y chwaraewyr wedi gofyn i Dafydd Iwan ganu ei gân Yma o Hyd, a ysgrifennwyd yn 1982, yn Stadiwm Dinas Caerdydd, a chanodd hi eto cyn y rownd derfynol yn erbyn Wcráin.[[cite:g18-guardian-ymaohyd,g18-bbc-iwan-bowsout,g18-wo-bale-ymaohyd]]",
        "!! cardiff",
        "## Qatar",
        "Sgoriodd Timothy Weah i’r Unol Daleithiau, a daeth Bale â hi’n gyfartal o’r smotyn gydag wyth munud yn weddill, tra canai cefnogwyr Cymru Hen Wlad Fy Nhadau mewn ffordd a yrrai ias i lawr y cefn.[[cite:tb-wc22-week]]",
        "Roedd Bale, y chwaraewr â’r mwyaf o gapiau a’r prif sgoriwr i dîm dynion Cymru, wedi arwain ei wlad i’w Chwpan y Byd cyntaf ers 64 mlynedd.[[cite:g39-sky-bale,g39-rte-bale]][[cite:tb-wc22-f365]]",
    ],
    refs=[RED_DRAGONS, FAW_SITE],
)

LONG["The Curriculum for Wales"] = dict(
    top="glantaf",
    figs={
        'glantaf': fig('Ysgol Gyfun Gymraeg Glantaf-geograph-4978477-by-Jaggery.jpg', 'Jaggery', SA2, 'Ysgol Gyfun Gymraeg Glantaf, Cardiff', 'Ysgol Gyfun Gymraeg Glantaf, Caerdydd', 800, 582),
        'evanjames': fig('Northern side of Ysgol Gynradd Gymraeg Evan James, Pontypridd - geograph.org.uk - 3442888.jpg', 'Jaggery', SA2, 'Ysgol Gynradd Gymraeg Evan James, Pontypridd', 'Ysgol Gynradd Gymraeg Evan James, Pontypridd', 800, 583),
    },
    en=[
        "From September 2022 every primary school in Wales, and secondary schools from Year 7, began to teach the new Curriculum for Wales.[[cite:tb-cfw-gov]]",
        "|| Began | September 2022",
        "|| Areas of Learning | Six",
        "|| Purposes | Four",
        "|| Mandatory | The history of Wales",
        "## Made in Wales",
        "Schools, teachers and experts began working on it together in 2017, and teachers are free to decide what to teach, and how, within a national framework.[[cite:tb-cfw-gov]]",
        "!! evanjames",
        "## Four purposes",
        "It aims for every learner to become an ambitious, capable learner; an enterprising, creative contributor; an ethical, informed citizen of Wales and the world; and a healthy, confident individual.[[cite:tb-cfw-gov]]",
        "Learning the history of Wales is mandatory, as are the stories of Black, Asian and minority ethnic people, and the Well-being of Future Generations Act is at its heart.[[cite:tb-cfw-gov]][[cite:tb-fg-commissioner]]",
    ],
    cy=[
        "O fis Medi 2022 dechreuodd pob ysgol gynradd yng Nghymru, ac ysgolion uwchradd o Flwyddyn 7, ddysgu’r Cwricwlwm i Gymru newydd.[[cite:tb-cfw-gov]]",
        "|| Dechreuodd | Medi 2022",
        "|| Meysydd Dysgu | Chwech",
        "|| Dibenion | Pedwar",
        "|| Gorfodol | Hanes Cymru",
        "## Wedi’i wneud yng Nghymru",
        "Dechreuodd ysgolion, athrawon ac arbenigwyr weithio arno gyda’i gilydd yn 2017, ac mae athrawon yn rhydd i benderfynu beth i’w addysgu, a sut, o fewn fframwaith cenedlaethol.[[cite:tb-cfw-gov]]",
        "!! evanjames",
        "## Pedwar diben",
        "Ei nod yw bod pob dysgwr yn dod yn ddysgwr uchelgeisiol, galluog; yn gyfrannwr mentrus, creadigol; yn ddinesydd egwyddorol, gwybodus o Gymru a’r byd; ac yn unigolyn iach, hyderus.[[cite:tb-cfw-gov]]",
        "Mae dysgu hanes Cymru yn orfodol, fel y mae straeon pobl Ddu, Asiaidd a lleiafrifoedd ethnig, ac mae Deddf Llesiant Cenedlaethau’r Dyfodol wrth ei chraidd.[[cite:tb-cfw-gov]][[cite:tb-fg-commissioner]]",
    ],
    refs=[HWB_CFW, FG_SITE],
)

LONG["Wales women at the Euros"] = dict(
    top="austria",
    figs={
        'austria': fig('20150922 1827 W AUT WAL 3986.jpg', 'Ailura', SA3, 'Wales women play Austria in a Euro qualifier, 2015', 'Merched Cymru’n chwarae Awstria mewn gêm ragbrofol yr Ewros, 2015', 810, 1217),
        'fishlock': fig('Jess Fishlock Gotham v Seattle 8 Nov 2026-108.jpg', 'Bryan Berlin', SA4, 'Jess Fishlock, Wales’s most capped player, in 2026', 'Jess Fishlock, y chwaraewr â’r mwyaf o gapiau dros Gymru, yn 2026', 5000, 3333),
    },
    en=[
        "In December 2024 Wales made history, beating the Republic of Ireland 2–1 in Dublin, 3–2 on aggregate, to reach Women’s Euro 2025, the first major tournament in the team’s story.[[cite:g39-bbc-ww-dublin,tx-ww-sky]]",
        "|| Qualified | 3 December 2024",
        "|| Play-off | Wales 2, Republic of Ireland 1",
        "|| Manager | Rhian Wilkinson",
        "|| Most caps | Jess Fishlock, 166",
        "## Switzerland",
        "At the finals in Switzerland, against France in St Gallen, Jess Fishlock scored Wales’s first ever goal at a major women’s tournament, and became the oldest goalscorer in the history of the Women’s Euro.[[cite:tx-ww-faw]]",
        "!! fishlock",
        "## Jess Fishlock",
        "Fishlock was the first Welsh player to reach 150 caps, and she captained the side on her 166th and last appearance for Wales.[[cite:g18-bbc-ww-kosovo,g18-faw-fishlock]]",
    ],
    cy=[
        "Ym mis Rhagfyr 2024 gwnaeth Cymru hanes, gan guro Gweriniaeth Iwerddon 2–1 yn Nulyn, 3–2 dros y ddau gymal, i gyrraedd Ewro Merched 2025, y twrnamaint mawr cyntaf yn hanes y tîm.[[cite:g39-bbc-ww-dublin,tx-ww-sky]]",
        "|| Cyrraedd | 3 Rhagfyr 2024",
        "|| Gêm ail gyfle | Cymru 2, Gweriniaeth Iwerddon 1",
        "|| Rheolwr | Rhian Wilkinson",
        "|| Mwyaf o gapiau | Jess Fishlock, 166",
        "## Y Swistir",
        "Yn y rowndiau terfynol yn y Swistir, yn erbyn Ffrainc yn St Gallen, sgoriodd Jess Fishlock gôl gyntaf erioed Cymru mewn twrnamaint mawr i fenywod, a daeth yn sgoriwr hynaf yn hanes Ewro’r Merched.[[cite:tx-ww-faw]]",
        "!! fishlock",
        "## Jess Fishlock",
        "Fishlock oedd y chwaraewr cyntaf o Gymru i gyrraedd 150 o gapiau, a hi oedd yn gapten ar ei hymddangosiad olaf, ei 166fed, dros Gymru.[[cite:g18-bbc-ww-kosovo,g18-faw-fishlock]]",
    ],
    refs=[FAW_SITE, SPORT_WALES],
)

LONG["Epynt remembered, 85 years on"] = dict(
    top="drovers",
    figs={
        'drovers': fig("The Drover's Arms, Eppynt.jpg", 'Qcne', SA4, 'The Drover’s Arms, an inn taken by the army on Epynt', 'Tafarn y Drover’s Arms, tafarn a gymerwyd gan y fyddin ar Epynt', 4032, 3024),
        'babell': fig('Babell chapel - geograph.org.uk - 1176185.jpg', 'Graham Horn', SA2, 'The plaque where Babell chapel stood', 'Y plac lle safai capel y Babell', 640, 427),
        'moor': fig('Across Mynydd Epynt - geograph.org.uk - 1179778.jpg', 'Graham Horn', SA2, 'The old drove road across Mynydd Epynt', 'Yr hen ffordd borthmyn ar draws Mynydd Epynt', 640, 427),
    },
    en=[
        "In 1940 the army took Mynydd Epynt for the Sennybridge Training Area, and 219 people from 54 homes had to leave.[[cite:ep-llangammarch]] Eighty-five years on, Grŵp Epynt, the descendants of those families, brought the old names home.[[cite:ep-brecon-85]]",
        "|| Cleared | By 30 June 1940",
        "|| People | 219, from 54 homes",
        "|| Remembered by | Grŵp Epynt",
        "|| Visitors | About 300",
        "## Farm 1, Farm 2",
        "The army had called the farms Farm 1, Farm 2 and so on. Slates carved with their own Welsh names were set back where they had stood.[[cite:ep-brecon-85]]",
        "!! babell",
        "## The day of remembering",
        "About 300 people came, many of them descendants, and visited Babell chapel, Cilieni school and the Drovers Arms. A slate with the names of everyone who had to leave was unveiled at the Epynt Centre, a tree was planted, and the play Iorwerth o’r Epynt toured the schools.[[cite:ep-brecon-85]]",
        "!! moor",
        "## Keys in the doors",
        "In 1940 many of the families believed they would one day come back, and at Abercriban the fields were ploughed that spring.[[cite:g14-bbc-epynt2020]] The letters came on 2 March, the day after St David’s Day; the last family left on Sunday 30 June, and the guns began the next day.[[cite:ep-nfu]]",
    ],
    cy=[
        "Yn 1940 cymerodd y fyddin Fynydd Epynt ar gyfer Maes Hyfforddi Pontsenni, a bu’n rhaid i 219 o bobl o 54 o gartrefi adael.[[cite:ep-llangammarch]] Wyth deg pump o flynyddoedd yn ddiweddarach, daeth Grŵp Epynt, disgynyddion y teuluoedd hynny, â’r hen enwau adref.[[cite:ep-brecon-85]]",
        "|| Cliriwyd | Erbyn 30 Mehefin 1940",
        "|| Pobl | 219, o 54 o gartrefi",
        "|| Yn eu cofio | Grŵp Epynt",
        "|| Ymwelwyr | Tua 300",
        "## Fferm 1, Fferm 2",
        "Roedd y fyddin wedi galw’r ffermydd yn Fferm 1, Fferm 2 ac yn y blaen. Gosodwyd llechi â’u henwau Cymraeg eu hunain wedi’u cerfio arnynt yn ôl lle buont yn sefyll.[[cite:ep-brecon-85]]",
        "!! babell",
        "## Y diwrnod cofio",
        "Daeth tua 300 o bobl, llawer ohonynt yn ddisgynyddion, ac ymweld â chapel y Babell, ysgol Cilieni a’r Drovers Arms. Dadorchuddiwyd llechen ag enwau pawb y bu’n rhaid iddynt adael yng Nghanolfan Epynt, plannwyd coeden, ac aeth y ddrama Iorwerth o’r Epynt ar daith o amgylch yr ysgolion.[[cite:ep-brecon-85]]",
        "!! moor",
        "## Allweddi yn y drysau",
        "Yn 1940 credai llawer o’r teuluoedd y byddent yn dod yn ôl ryw ddydd, ac yn Abercriban arddwyd y caeau y gwanwyn hwnnw.[[cite:g14-bbc-epynt2020]] Daeth y llythyrau ar 2 Mawrth, y diwrnod wedi Gŵyl Ddewi; gadawodd y teulu olaf ddydd Sul 30 Mehefin, a dechreuodd y gynnau y diwrnod wedyn.[[cite:ep-nfu]]",
    ],
    refs=[HUGHES_EPYNT, JOHNES],
)

LONG["A bigger Senedd"] = dict(
    top="siambr",
    figs={
        'siambr': fig('Y Siambr 2.jpg', 'Mx. Granger', CC0, 'Y Siambr, from the public gallery', 'Y Siambr, o’r oriel gyhoeddus', 4096, 3072),
        'gallery': fig('The public gallery at the Senedd building 2022.jpg', 'Seth Whales', SA4, 'The public gallery of the Siambr', 'Oriel gyhoeddus y Siambr', 4032, 3024),
    },
    en=[
        "On 7 May 2026 Wales elected 96 members of the Senedd, where there had been 60 before.[[cite:g18-senres-election2026,g18-senedd-changes]]",
        "|| Polling day | 7 May 2026",
        "|| Members | 96, up from 60",
        "|| Constituencies | 16, of six members each",
        "|| Needed for a majority | 49 seats",
        "## A new way of voting",
        "Members are now chosen by closed-list proportional representation, in sixteen constituencies that each elect six.[[cite:g18-senedd-blog-voting,g18-senedd-changes]]",
        "!! gallery",
        "## More voters",
        "About 51.7 per cent of voters took part, against 46.6 per cent in 2021.[[cite:g18-senres-election2026,g18-senres-turnout21]]",
    ],
    cy=[
        "Ar 7 Mai 2026 etholodd Cymru 96 o aelodau i’r Senedd, lle bu 60 o’r blaen.[[cite:g18-senres-election2026,g18-senedd-changes]]",
        "|| Diwrnod pleidleisio | 7 Mai 2026",
        "|| Aelodau | 96, i fyny o 60",
        "|| Etholaethau | 16, o chwe aelod yr un",
        "|| I gael mwyafrif | 49 sedd",
        "## Ffordd newydd o bleidleisio",
        "Bellach dewisir yr aelodau drwy gynrychiolaeth gyfrannol rhestr gaeedig, mewn un ar bymtheg o etholaethau sydd bob un yn ethol chwech.[[cite:g18-senedd-blog-voting,g18-senedd-changes]]",
        "!! gallery",
        "## Rhagor yn pleidleisio",
        "Pleidleisiodd tua 51.7 y cant, o’i gymharu â 46.6 y cant yn 2021.[[cite:g18-senres-election2026,g18-senres-turnout21]]",
    ],
    refs=[SENEDD_SITE, WALES_SAYS_YES],
)

LONG["Plaid Cymru leads Wales"] = dict(
    top="rhun",
    figs={
        'rhun': fig('Official portrait of First Minister Rhun ap Iorwerth, 2026 (cropped).jpg', 'Welsh Government', OGL3, 'Rhun ap Iorwerth, First Minister of Wales, 2026', 'Rhun ap Iorwerth, Prif Weinidog Cymru, 2026', 2555, 3401),
        'cilmeri': fig('Plaid Cymru Rally in Cilmery (1459946).jpg', 'Geoff Charles', SA4, 'A Plaid Cymru rally at Cilmeri, photographed by Geoff Charles', 'Rali Plaid Cymru yng Nghilmeri, wedi’i thynnu gan Geoff Charles', 1628, 1249),
        'birthplace': fig('Man Geni Plaid Cymru - The Birthplace of Plaid Cymru - geograph.org.uk - 644934.jpg', 'Alan Fryer', SA2, 'The plaque in Pwllheli where Plaid Cymru was founded', 'Y plac ym Mhwllheli lle sefydlwyd Plaid Cymru', 640, 428),
    },
    en=[
        "At the election of 7 May 2026 Plaid Cymru won 43 of the 96 seats, with 35.4 per cent of the vote, and became the largest party in the Senedd for the first time.[[cite:g18-senres-election2026,g14-ifg-senedd2026,g17-senedd-election-2026]]",
        "|| Plaid Cymru | 43 seats",
        "|| Reform UK | 34",
        "|| Labour | 9",
        "|| Others | Conservatives 7, Greens 2, Liberal Democrats 1",
        "## Rhun ap Iorwerth, First Minister",
        "On 12 May the Senedd chose Rhun ap Iorwerth as First Minister, with 44 votes, and the Greens backed him.[[cite:g18-bbc-fm-live,g18-guardian-apg-coop]] He leads the first Welsh government not led by Labour, which had governed Wales since devolution began in 1999.[[cite:g18-bbc-fm-live,g18-guardian-plaid-wins]]",
        "!! cilmeri",
        "## From Pwllheli, 1925",
        "The party was founded as Plaid Genedlaethol Cymru at Pwllheli on 5 August 1925, during the National Eisteddfod, by six people at its first meeting: Lewis Valentine, H. R. Jones, Moses Gruffydd, D. E. Williams, Saunders Lewis and Fred Jones.[[cite:g18-nlw-ymgyrchu,g23-canrif-1925,g14-dwb-slewis]]",
        "!! birthplace",
    ],
    cy=[
        "Yn etholiad 7 Mai 2026 enillodd Plaid Cymru 43 o’r 96 sedd, gyda 35.4 y cant o’r bleidlais, a daeth yn blaid fwyaf y Senedd am y tro cyntaf.[[cite:g18-senres-election2026,g14-ifg-senedd2026,g17-senedd-election-2026]]",
        "|| Plaid Cymru | 43 sedd",
        "|| Reform UK | 34",
        "|| Llafur | 9",
        "|| Eraill | Ceidwadwyr 7, Gwyrddion 2, Democratiaid Rhyddfrydol 1",
        "## Rhun ap Iorwerth, Prif Weinidog",
        "Ar 12 Mai dewisodd y Senedd Rhun ap Iorwerth yn Brif Weinidog, gyda 44 o bleidleisiau, a chafodd gefnogaeth y Gwyrddion.[[cite:g18-bbc-fm-live,g18-guardian-apg-coop]] Ef sy’n arwain y llywodraeth gyntaf yng Nghymru nad yw Llafur yn ei harwain, a Llafur wedi llywodraethu Cymru ers dechrau datganoli yn 1999.[[cite:g18-bbc-fm-live,g18-guardian-plaid-wins]]",
        "!! cilmeri",
        "## O Bwllheli, 1925",
        "Sefydlwyd y blaid fel Plaid Genedlaethol Cymru ym Mhwllheli ar 5 Awst 1925, adeg yr Eisteddfod Genedlaethol, gan chwech o bobl yn ei chyfarfod cyntaf: Lewis Valentine, H. R. Jones, Moses Gruffydd, D. E. Williams, Saunders Lewis a Fred Jones.[[cite:g18-nlw-ymgyrchu,g23-canrif-1925,g14-dwb-slewis]]",
        "!! birthplace",
    ],
    refs=[DAVIES_PLAID, SENEDD_SITE],
)

LONG["A Cabinet that meets in Welsh"] = dict(
    top="cabinet",
    figs={
        'cabinet': fig('Rhun ap Iorwerth Government, 13 May 2026.jpg', 'Welsh Government', OGL3, 'Rhun ap Iorwerth’s government, 13 May 2026', 'Llywodraeth Rhun ap Iorwerth, 13 Mai 2026', 2048, 1638),
        'cathays': fig('Welsh Government Building Cardiff (27664701740).jpg', 'Jeremy Segrott', BY2, 'The Welsh Government building in Cathays Park, Cardiff', 'Adeilad Llywodraeth Cymru ym Mharc Cathays, Caerdydd', 5080, 3391),
    },
    en=[
        "On 13 May 2026 Rhun ap Iorwerth named his Cabinet, and on 18 May he chaired its first meeting.[[cite:g18-gov-ws-cabinet26,tb-cabinet-gov]]",
        "|| Named | 13 May 2026",
        "|| First meeting | 18 May 2026",
        "|| Deputy First Minister | Sioned Williams",
        "|| Welsh language | Anna Brychan, with education",
        "## In Welsh, for the first time ever",
        "Cymdeithas yr Iaith welcomed a Cabinet meeting held through the medium of Welsh for the first time ever. Mirain Owen called it “an important and historic step that gives the language status at the highest level of government”.[[cite:tb-cabinet-nation]]",
        "!! cathays",
        "## The Cabinet",
        "Beside Sioned Williams sat Elin Jones for finance, Dafydd Trystan for the constitution, Siân Gwenllian for housing and local government, Mabon ap Gwynfor for health and care, Adam Price for enterprise and energy, Llŷr Gruffydd for rural resilience, Heledd Fychan for culture and sport, and Anna Brychan for education and the Welsh language.[[cite:g18-gov-ws-cabinet26,g18-nation-cabinet26]]",
        "## Its first aims",
        "“This is a government of action, a government for all, and a government of new ideas,” the First Minister said. Its first aims were shorter waiting lists, help for families with the cost of living, good jobs, higher standards in schools and tackling child poverty.[[cite:tb-cabinet-gov]]",
    ],
    cy=[
        "Ar 13 Mai 2026 enwodd Rhun ap Iorwerth ei Gabinet, ac ar 18 Mai cadeiriodd ei gyfarfod cyntaf.[[cite:g18-gov-ws-cabinet26,tb-cabinet-gov]]",
        "|| Enwyd | 13 Mai 2026",
        "|| Cyfarfod cyntaf | 18 Mai 2026",
        "|| Dirprwy Brif Weinidog | Sioned Williams",
        "|| Y Gymraeg | Anna Brychan, gydag addysg",
        "## Yn Gymraeg, am y tro cyntaf erioed",
        "Croesawodd Cymdeithas yr Iaith gyfarfod Cabinet a gynhaliwyd drwy gyfrwng y Gymraeg am y tro cyntaf erioed. Galwodd Mirain Owen ef yn “gam pwysig a hanesyddol sy’n rhoi statws i’r iaith ar y lefel uchaf o lywodraeth”.[[cite:tb-cabinet-nation]]",
        "!! cathays",
        "## Y Cabinet",
        "Wrth ochr Sioned Williams roedd Elin Jones dros gyllid, Dafydd Trystan dros y cyfansoddiad, Siân Gwenllian dros dai a llywodraeth leol, Mabon ap Gwynfor dros iechyd a gofal, Adam Price dros fenter ac ynni, Llŷr Gruffydd dros gadernid gwledig, Heledd Fychan dros ddiwylliant a chwaraeon, ac Anna Brychan dros addysg a’r Gymraeg.[[cite:g18-gov-ws-cabinet26,g18-nation-cabinet26]]",
        "## Ei nodau cyntaf",
        "“Dyma lywodraeth gweithredu, llywodraeth i bawb, a llywodraeth syniadau newydd,” meddai’r Prif Weinidog. Ei nodau cyntaf oedd rhestrau aros byrrach, help i deuluoedd gyda chostau byw, swyddi da, safonau uwch yn yr ysgolion a mynd i’r afael â thlodi plant.[[cite:tb-cabinet-gov]]",
    ],
    refs=[GOV_WALES, JANET_DAVIES_LANG],
)
