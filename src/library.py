"""The library: the old Welsh books printed in full, the old Welsh beside the old English translation.

Ifan asked (17 November 2026): "add all the old books, all the old manuscripts", in full, "as long as we use the old
printed editions": the medieval Welsh belongs to nobody, and editions printed before about 1925 are out of copyright,
so their Welsh texts and their old English translations can be printed whole, with credit.

  library.html                      the hub: every book, with its chapters        /en/library/   /cy/llyfrgell/
  library-<book>.html               one book: what it is, the editions, contents  /en/library/<book>
  library-<book>-<chapter>.html     one chapter, Welsh beside English             /en/library/<book>-<chapter>

The words themselves are in src/library_texts/<book>.json, made from the old editions by tools/library_make.py:
  {"chapters": [{"id", "en", "cy", "welsh": [paragraph, ...], "english": [paragraph, ...]}, ...]}
A chapter may have only one of "welsh" and "english" (a Latin life has its English only, for instance).
Each book's entry in BOOKS below names the editions the words come from; every page credits them.
The pages use only the old printed editions, never a modern (copyright) one. EDITORIAL.md applies to everything
written here (the introductions); the old texts themselves are printed as they were printed.
"""
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
g = {}

# One entry per book. ed: the editions, as (what, English credit, Welsh credit). about: the site's own page about the
# book or tale, if any. pic: the page whose picture the book's pages share. era: the age the book belongs to.
BOOKS = [
    dict(id="mabinogion", en="The Mabinogion", cy="Y Mabinogion", era="medieval", date="c. 1050–1400", dateCy="tua 1050–1400",
         about="mabinogion.html", pic="book-red.html", partEn="the whole tale", partCy="y chwedl gyfan",
         sumEn="The eleven tales of the Mabinogion and the Tale of Taliesin, in full: the Welsh of the White Book of Rhydderch and the Red Book of Hergest beside Lady Charlotte Guest’s English.",
         sumCy="Un chwedl ar ddeg y Mabinogion a Hanes Taliesin yn llawn: Cymraeg Llyfr Gwyn Rhydderch a Llyfr Coch Hergest wrth ochr Saesneg yr Arglwyddes Charlotte Guest.",
         introEn=["These are the tales of the Mabinogion, every word of them, as the old books keep them. The Welsh is the Welsh of the medieval manuscripts, mostly the Red Book of Hergest, written down about 1400, as Lady Charlotte Guest printed it beside her translation between 1838 and 1849. The English is her translation, the first in English, which brought the tales to the whole world.",
                  "Lady Charlotte Guest learnt Welsh after she came to Dowlais as the wife of the ironmaster John Guest, and she worked on the tales with the help of the scholars of the Abergavenny Cymreigyddion, above all John Jones (Tegid), who copied the Welsh for her from the Red Book in Jesus College, Oxford. Her English is a Victorian English, stately and a little old-fashioned even in her own day, and in a few places she chose gentler words for her readers. It is still the translation that made the Mabinogion famous. The Tale of Taliesin, which she added to the eleven, she printed from a later manuscript in the collection of Iolo Morganwg.",
                  "Each tale opens on a page of its own, with the Welsh and the English side by side. On a phone, the buttons at the top of each tale switch between the two."],
         introCy=["Dyma chwedlau’r Mabinogion, pob gair ohonynt, fel y mae’r hen lyfrau yn eu cadw. Cymraeg y llawysgrifau canoloesol yw’r Gymraeg, yn bennaf Llyfr Coch Hergest a ysgrifennwyd tua 1400, fel yr argraffodd yr Arglwyddes Charlotte Guest hi wrth ochr ei chyfieithiad rhwng 1838 a 1849. Ei chyfieithiad hi yw’r Saesneg, y cyntaf yn Saesneg, a ddaeth â’r chwedlau i’r byd i gyd.",
                  "Dysgodd yr Arglwyddes Charlotte Guest Gymraeg ar ôl dod i Ddowlais yn wraig i’r meistr haearn John Guest, a gweithiodd ar y chwedlau gyda chymorth ysgolheigion Cymreigyddion y Fenni, yn anad neb John Jones (Tegid), a gopïodd y Gymraeg iddi o’r Llyfr Coch yng Ngholeg Iesu, Rhydychen. Saesneg Fictoraidd yw ei Saesneg, urddasol ac ychydig yn hen ffasiwn hyd yn oed yn ei dydd ei hun, ac mewn ambell fan dewisodd eiriau tynerach i’w darllenwyr. Hwn yw’r cyfieithiad a wnaeth y Mabinogion yn enwog o hyd. Hanes Taliesin, a ychwanegodd hi at yr un ar ddeg, a argraffodd o lawysgrif ddiweddarach yng nghasgliad Iolo Morganwg.",
                  "Mae pob chwedl yn agor ar dudalen ei hun, gyda’r Gymraeg a’r Saesneg ochr yn ochr. Ar ffôn, mae’r botymau ar frig pob chwedl yn newid rhwng y ddwy."],
         ed=[("Welsh", "The Welsh text as printed by Lady Charlotte Guest in The Mabinogion, from the Llyfr Coch o Hergest and other ancient Welsh manuscripts (London and Llandovery, 1838–1849), copied from the Red Book of Hergest (Jesus College, Oxford, MS 111) by John Jones (Tegid)",
              "Y testun Cymraeg fel yr argraffwyd ef gan yr Arglwyddes Charlotte Guest yn The Mabinogion, from the Llyfr Coch o Hergest and other ancient Welsh manuscripts (Llundain a Llanymddyfri, 1838–1849), wedi’i gopïo o Lyfr Coch Hergest (Coleg Iesu, Rhydychen, llsgr. 111) gan John Jones (Tegid)"),
             ("English", "Lady Charlotte Guest’s translation, The Mabinogion (1838–1849; revised one-volume edition, London: Bernard Quaritch, 1877)",
              "Cyfieithiad yr Arglwyddes Charlotte Guest, The Mabinogion (1838–1849; argraffiad diwygiedig mewn un gyfrol, Llundain: Bernard Quaritch, 1877)")]),
    dict(id="brut-tywysogion", en="Brut y Tywysogion", cy="Brut y Tywysogion", era="medieval", date="681–1282", dateCy="681–1282",
         about="book-brut-tywysogion.html", pic="book-brut-tywysogion.html", also=["story-bruts.html"],
         partEn="the chronicle of these years", partCy="cronicl y blynyddoedd hyn",
         translator="John Williams ab Ithel", translatorCy="John Williams ab Ithel",
         sumEn="The Chronicle of the Princes in full, year by year from the death of Cadwaladr in 681 to the fall of Llywelyn ap Gruffudd in 1282: the Welsh of the Red Book of Hergest beside John Williams ab Ithel’s English of 1860.",
         sumCy="Cronicl y Tywysogion yn llawn, flwyddyn wrth flwyddyn o farw Cadwaladr yn 681 hyd gwymp Llywelyn ap Gruffudd yn 1282: Cymraeg Llyfr Coch Hergest wrth ochr Saesneg John Williams ab Ithel o 1860.",
         introEn=["This is the history of Wales as the Welsh themselves wrote it, every year of it, from the death of Cadwaladr the Blessed, the last king of the Britons to wear the crown of the Island, to the death of Llywelyn ap Gruffudd, Prince of Wales, in 1282. It was kept in Latin by the monks of Wales, above all at Strata Florida, and turned into Welsh about 1300. The Latin is lost; the Welsh survives, and it is some of the finest prose in the language.",
                  "The Welsh here is the text of the Red Book of Hergest, written down about 1400, as John Williams ab Ithel printed it for the Rolls Series in 1860, the first time the chronicle was printed whole with an English translation. Where the Red Book left words out, ab Ithel added them from other manuscripts, and printed them in square brackets. The English is his own translation, made, as he wrote, “as literal as possible”, so that a reader can follow the Welsh line by line.",
                  "I have divided the chronicle into eight parts, by the great reigns and risings. Each opens on a page of its own, with the Welsh and the English side by side, and each year marked in both. On a phone, the buttons at the top of each part switch between the two."],
         introCy=["Dyma hanes Cymru fel yr ysgrifennodd y Cymry eu hunain ef, pob blwyddyn ohono, o farw Cadwaladr Fendigaid, brenin olaf y Brythoniaid i wisgo coron yr Ynys, hyd farw Llywelyn ap Gruffudd, Tywysog Cymru, yn 1282. Fe’i cadwyd yn Lladin gan fynachod Cymru, yn anad unman yn Ystrad Fflur, a’i droi i’r Gymraeg tua 1300. Collwyd y Lladin; erys y Gymraeg, ac mae ymhlith y rhyddiaith orau yn yr iaith.",
                  "Testun Llyfr Coch Hergest, a ysgrifennwyd tua 1400, yw’r Gymraeg yma, fel yr argraffodd John Williams ab Ithel ef yng nghyfres y Rolls yn 1860, y tro cyntaf i’r cronicl gael ei argraffu’n gyfan gyda chyfieithiad Saesneg. Lle gadawodd y Llyfr Coch eiriau allan, ychwanegodd ab Ithel hwy o lawysgrifau eraill, a’u hargraffu rhwng bachau sgwâr. Ei gyfieithiad ef ei hun yw’r Saesneg, a wnaed, fel yr ysgrifennodd, “mor llythrennol ag sydd modd”, fel y gall darllenydd ddilyn y Gymraeg linell wrth linell.",
                  "Rhennais y cronicl yn wyth rhan, yn ôl y teyrnasiadau a’r gwrthryfeloedd mawr. Mae pob un yn agor ar dudalen ei hun, gyda’r Gymraeg a’r Saesneg ochr yn ochr, a phob blwyddyn wedi’i nodi yn y ddwy. Ar ffôn, mae’r botymau ar frig pob rhan yn newid rhwng y ddwy."],
         ed=[("Welsh", "The Welsh text of the Red Book of Hergest (Jesus College, Oxford, MS 111), with words from other manuscripts in square brackets, as printed by John Williams ab Ithel in Brut y Tywysogion; or, The Chronicle of the Princes (Rolls Series, London: Longman, Green, Longman, and Roberts, 1860)",
              "Testun Cymraeg Llyfr Coch Hergest (Coleg Iesu, Rhydychen, llsgr. 111), gyda geiriau o lawysgrifau eraill rhwng bachau sgwâr, fel yr argraffwyd ef gan John Williams ab Ithel yn Brut y Tywysogion; or, The Chronicle of the Princes (Cyfres y Rolls, Llundain: Longman, Green, Longman, and Roberts, 1860)"),
             ("English", "John Williams ab Ithel’s translation, in the same volume (1860)",
              "Cyfieithiad John Williams ab Ithel, yn yr un gyfrol (1860)")]),
    dict(id="meddygon-myddfai", en="The Physicians of Myddfai", cy="Meddygon Myddfai", era="medieval", date="c. 1240–1743", dateCy="tua 1240–1743",
         about="book-myddfai.html", pic="book-myddfai.html", partEn="the cures of these sections", partCy="meddyginiaethau’r adrannau hyn",
         translator="John Pughe", translatorCy="John Pughe",
         sumEn="Every cure of the Physicians of Myddfai, Rhiwallon and his sons, physicians to Rhys Gryg: the Welsh of the Red Book of Hergest and of the later book of their descendants beside John Pughe’s English of 1861, with the legend of the Lady of Llyn y Fan.",
         sumCy="Pob meddyginiaeth gan Feddygon Myddfai, Rhiwallon a’i feibion, meddygon Rhys Gryg: Cymraeg Llyfr Coch Hergest a llyfr diweddarach eu disgynyddion wrth ochr Saesneg John Pughe o 1861, gyda chwedl Morwyn Llyn y Fan.",
         introEn=["Rhiwallon the physician and his three sons, Cadwgan, Gruffudd and Einion, served Rhys Gryg, lord of Dinefwr, in the thirteenth century, and they wrote down their cures so that their skill would not be lost when they were gone. Their family went on healing the sick of Myddfai, at the foot of the Black Mountain, for five hundred years, and the last of them, John Jones, physician of Myddfai, was still practising in the 1700s. No other family in Europe kept a medical tradition so long.",
                  "Here is the whole of their book as the Welsh Manuscripts Society printed it at Llandovery in 1861. The first part is the oldest: the Welsh of the Red Book of Hergest, written down about 1400, 188 short sections that begin with the head and run through the whole body, with the physician’s fees and the wise sayings of the healer. The second part is far larger, 815 cures said to have been gathered by Hywel the Physician, a descendant of Einion son of Rhiwallon, from the books of the first physicians. It was copied from the book of John Jones in 1743 and again by Iolo Morganwg in 1801, and it is in a later, easier Welsh. The English of both is by John Pughe, a surgeon of Aberdyfi, and the book was edited by John Williams ab Ithel.",
                  "First comes the legend of the Lady of Llyn y Fan Fach, the fairy bride who rose from the lake and gave her sons their gift of healing, as William Rees of Tonn wrote it down in 1841 and printed it at the front of the book. Each part of the cures opens on a page of its own, the Welsh and the English side by side, every cure numbered as it was printed so the two can be followed together. On a phone, the buttons at the top switch between them. These are the cures of the Middle Ages, printed for their history and their language: they are not advice for anyone to follow today."],
         introCy=["Bu Rhiwallon feddyg a’i dri mab, Cadwgan, Gruffudd ac Einion, yn gwasanaethu Rhys Gryg, arglwydd Dinefwr, yn y drydedd ganrif ar ddeg, ac ysgrifennwyd eu meddyginiaethau i lawr ganddynt rhag i’w gwybodaeth fynd ar goll ar eu hôl. Aeth eu teulu yn ei flaen i iacháu cleifion Myddfai, wrth droed y Mynydd Du, am bum can mlynedd, ac roedd yr olaf ohonynt, John Jones, meddyg Myddfai, yn dal i feddyginiaethu yn y 1700au. Ni chadwodd yr un teulu arall yn Ewrop draddodiad meddygol cyhyd.",
                  "Dyma’r llyfr cyfan fel yr argraffodd Cymdeithas Llawysgrifau Cymreig ef yn Llanymddyfri yn 1861. Y rhan gyntaf yw’r hynaf: Cymraeg Llyfr Coch Hergest, a ysgrifennwyd tua 1400, 188 o adrannau byr sy’n dechrau gyda’r pen ac yn rhedeg drwy’r corff cyfan, gyda thâl y meddyg a doethinebau’r iachawr. Mae’r ail ran yn llawer mwy, 815 o feddyginiaethau a gasglwyd, meddir, gan Hywel Feddyg, un o ddisgynyddion Einion fab Rhiwallon, o lyfrau’r meddygon cyntaf. Fe’i copïwyd o lyfr John Jones yn 1743 ac eto gan Iolo Morganwg yn 1801, ac mae mewn Cymraeg diweddarach, haws. Gwaith John Pughe, llawfeddyg o Aberdyfi, yw Saesneg y ddwy ran, a golygwyd y llyfr gan John Williams ab Ithel.",
                  "Yn gyntaf daw chwedl Morwyn Llyn y Fan Fach, y briodferch o’r tylwyth teg a gododd o’r llyn ac a roddodd eu dawn i iacháu i’w meibion, fel yr ysgrifennodd William Rees o’r Tonn hi i lawr yn 1841 a’i hargraffu ar ddechrau’r llyfr. Mae pob rhan o’r meddyginiaethau yn agor ar dudalen ei hun, y Gymraeg a’r Saesneg ochr yn ochr, a phob meddyginiaeth wedi’i rhifo fel yr argraffwyd hi fel y gellir dilyn y ddwy gyda’i gilydd. Ar ffôn, mae’r botymau ar y brig yn newid rhyngddynt. Meddyginiaethau’r Oesoedd Canol yw’r rhain, wedi’u hargraffu am eu hanes a’u hiaith: nid cyngor i neb ei ddilyn heddiw ydynt."],
         ed=[("Welsh", "The Physicians of Myddvai; Meddygon Myddfai, from ancient MSS. in the libraries of Jesus College, Oxford, Llanover, and Tonn, edited by John Williams ab Ithel for the Welsh MSS. Society (Llandovery: D. J. Roderic, 1861): part one from the Red Book of Hergest (Jesus College, Oxford, MS 111), part two from Iolo Morganwg’s copy (1801) of the book of John Jones, physician of Myddfai",
              "The Physicians of Myddvai; Meddygon Myddfai, o hen lawysgrifau yn llyfrgelloedd Coleg Iesu, Rhydychen, Llanofer a’r Tonn, golygwyd gan John Williams ab Ithel i Gymdeithas Llawysgrifau Cymreig (Llanymddyfri: D. J. Roderic, 1861): y rhan gyntaf o Lyfr Coch Hergest (Coleg Iesu, Rhydychen, llsgr. 111), yr ail ran o gopi Iolo Morganwg (1801) o lyfr John Jones, meddyg Myddfai"),
             ("English", "John Pughe’s translation, in the same volume (1861); the legend of the Lady of Llyn y Fan as written down by William Rees of Tonn in 1841 and printed in the same volume",
              "Cyfieithiad John Pughe, yn yr un gyfrol (1861); chwedl Morwyn Llyn y Fan fel yr ysgrifennwyd hi gan William Rees o’r Tonn yn 1841 ac a argraffwyd yn yr un gyfrol")]),
    dict(id="hanes-gruffudd-ap-cynan", en="The History of Gruffudd ap Cynan", cy="Hanes Gruffudd ap Cynan", era="medieval", date="c. 1250", dateCy="tua 1250",
         about="book-peniarth-17.html", pic="book-peniarth-17.html", also=["person-gruffudd-ap-cynan.html"],
         partEn="these sections of the history", partCy="adrannau hyn o’r hanes",
         translator="Arthur Jones", translatorCy="Arthur Jones",
         sumEn="The life of Gruffudd ap Cynan, King of Gwynedd, in full: his birth in Dublin, his wars for his father’s kingdom, Mynydd Carn, his escape from Chester and his long peaceful reign, the Welsh of Peniarth MS 17 beside Arthur Jones’s English of 1910.",
         sumCy="Buchedd Gruffudd ap Cynan, brenin Gwynedd, yn llawn: ei eni yn Nulyn, ei ryfeloedd am deyrnas ei dad, Mynydd Carn, ei ddihangfa o Gaer a’i deyrnasiad hir a heddychlon, Cymraeg Llawysgrif Peniarth 17 wrth ochr Saesneg Arthur Jones o 1910.",
         introEn=["Gruffudd ap Cynan was born in Dublin, the son of Cynan, the exiled heir of Gwynedd, and of Ragnell, daughter of the Norse king of Dublin. He crossed the sea again and again to win back his father’s kingdom, fought at Bron yr Erw and Mynydd Carn, was betrayed and held in chains at Chester for many years, escaped, and in the end ruled Gwynedd in peace until his death in 1137, old and blind, the father of Owain Gwynedd. Soon after his death his life was written in Latin, and it was turned into Welsh. It is the only life of a Welsh king written in the Middle Ages, and it tells his story as his own people told it.",
                  "Here is the whole of it as Arthur Jones printed it at Manchester in 1910, the Welsh beside his English. The Welsh is the text of Peniarth MS 17, written in the middle of the thirteenth century and the only old copy of the history. It breaks off in the tenth section, and Arthur Jones finished it from Peniarth MS 267, copied in the seventeenth century by John Jones of Gellilyfdy, which is why the Welsh of the last part reads more like later Welsh. The English is Arthur Jones’s own translation, made close to the Welsh, with his words in square brackets where he added them to make the sense plain.",
                  "Arthur Jones divided the history into twelve sections, and gave each a title, which you will find in the English. I have put them on three pages, four sections to a page, with the Welsh and the English side by side. On a phone, the buttons at the top of each page switch between the two."],
         introCy=["Ganwyd Gruffudd ap Cynan yn Nulyn, mab i Gynan, etifedd alltud Gwynedd, ac i Ragnell, merch brenin Llychlynnaidd Dulyn. Croesodd y môr dro ar ôl tro i ennill teyrnas ei dad yn ôl, ymladdodd ym Mron yr Erw ac ym Mynydd Carn, cafodd ei fradychu a’i gadw mewn cadwynau yng Nghaer am flynyddoedd lawer, dihangodd, ac yn y diwedd teyrnasodd ar Wynedd mewn heddwch hyd ei farw yn 1137, yn hen ac yn ddall, yn dad i Owain Gwynedd. Yn fuan ar ôl ei farw ysgrifennwyd ei fywyd yn Lladin, a throwyd ef i’r Gymraeg. Dyma’r unig fuchedd brenin o Gymro a ysgrifennwyd yn yr Oesoedd Canol, ac mae’n adrodd ei hanes fel yr adroddai ei bobl ei hun ef.",
                  "Dyma’r cyfan fel yr argraffodd Arthur Jones ef ym Manceinion yn 1910, y Gymraeg wrth ochr ei Saesneg. Testun Llawysgrif Peniarth 17 yw’r Gymraeg, a ysgrifennwyd yng nghanol y drydedd ganrif ar ddeg, yr unig hen gopi o’r hanes. Mae’n torri i ffwrdd yn y ddegfed adran, a gorffennodd Arthur Jones ef o Lawysgrif Peniarth 267, a gopïwyd yn yr ail ganrif ar bymtheg gan John Jones o Gellilyfdy, a dyna pam mae Cymraeg y rhan olaf yn debycach i Gymraeg diweddarach. Cyfieithiad Arthur Jones ei hun yw’r Saesneg, a wnaed yn agos at y Gymraeg, gyda’i eiriau ef rhwng bachau sgwâr lle’u hychwanegodd i wneud yr ystyr yn glir.",
                  "Rhannodd Arthur Jones yr hanes yn ddeuddeg adran, a rhoi teitl i bob un, a welwch yn y Saesneg. Rhoddais hwy ar dair tudalen, pedair adran i dudalen, gyda’r Gymraeg a’r Saesneg ochr yn ochr. Ar ffôn, mae’r botymau ar frig pob tudalen yn newid rhwng y ddwy."],
         ed=[("Welsh", "The History of Gruffydd ap Cynan: the Welsh text with translation, introduction, and notes by Arthur Jones (Manchester: at the University Press, 1910): the text of Peniarth MS 17 (National Library of Wales), completed from Peniarth MS 267",
              "The History of Gruffydd ap Cynan: the Welsh text with translation, introduction, and notes gan Arthur Jones (Manceinion: Gwasg y Brifysgol, 1910): testun Llawysgrif Peniarth 17 (Llyfrgell Genedlaethol Cymru), wedi’i gwblhau o Lawysgrif Peniarth 267"),
             ("English", "Arthur Jones’s translation, in the same volume (1910)",
              "Cyfieithiad Arthur Jones, yn yr un gyfrol (1910)")]),
    dict(id="lives-of-the-saints", en="The Lives of the Welsh Saints", cy="Bucheddau’r Saint", era="medieval", date="c. 1090–1350", dateCy="tua 1090–1350",
         about="saints.html", pic="place-llanddewibrefi.html", partEn="this life", partCy="y fuchedd hon",
         aboutLab=("About this life", "Am y fuchedd hon"),
         translator="W. J. Rees", translatorCy="W. J. Rees",
         labEn=("The English of W. J. Rees", "Saesneg W. J. Rees"),
         sumEn="Twenty-one lives and records of the saints in full: Dewi, Cadog, Illtud, Beuno, Padarn, Cybi, Gwenfrewi, Brynach, Tathyw and more, with the pedigrees of the saints and the hymns to Curig, the Latin and the Welsh beside W. J. Rees’s English of 1853.",
         sumCy="Un ar hugain o fucheddau a chofnodion y saint yn llawn: Dewi, Cadog, Illtud, Beuno, Padarn, Cybi, Gwenfrewi, Brynach, Tathyw a mwy, gyda Bonedd y Saint a’r emynau i Gurig, y Lladin a’r Gymraeg wrth ochr Saesneg W. J. Rees o 1853.",
         introEn=["The saints of Wales lived in the fifth and sixth centuries, in the age after Rome, when the Britons kept the Christian faith alive in the west. Five hundred years later the churches they founded wrote down their lives: Rhygyfarch of Llanbadarn wrote the life of Dewi about 1095, Lifris of Llancarfan the life of Cadog, and other clerks the lives of Illtud, Padarn, Gwynllyw, Cybi, Brynach, Carannog and Tathyw. Most of these Latin lives were copied into one great book about the year 1200, which is now in the British Library (Cotton Vespasian A. xiv). In the fourteenth century the lives of Dewi and Beuno were turned into Welsh, in the Book of the Anchorite of Llanddewi Brefi.",
                  "Here is the whole of the book in which the Rev. William Jenkins Rees, rector of Cascob in Radnorshire, gathered them for the Welsh Manuscripts Society in 1853: twenty-one lives and records, each in its own tongue, Latin or Welsh, beside his English. Beside the Welsh saints are three lives the Welsh read and copied, of Catherine and Margaret and of the Irish saints Aidan of Ferns and Brendan the voyager; the pedigrees of the saints, Bonedd y Saint; the account of Brychan and his many children; the six Welsh hymns to the martyr Curig; and a short history of the Britons and their church.",
                  "The lives are full of wonders: springs that rise where a saint’s blood falls, wolves turned to stone, a wild stag tamed by Illtud. They are also the oldest records of many Welsh churches and of the lands given to them, with the names of kings and witnesses. Each life has a page of its own, with Rees’s chapter titles where he gave them. On a phone, the buttons at the top of each page switch between the original and the English."],
         introCy=["Bu saint Cymru fyw yn y bumed a’r chweched ganrif, yn yr oes wedi Rhufain, pan gadwodd y Brythoniaid y ffydd Gristnogol yn fyw yn y gorllewin. Bum can mlynedd yn ddiweddarach ysgrifennodd yr eglwysi a sefydlwyd ganddynt eu bucheddau: ysgrifennodd Rhygyfarch o Lanbadarn fuchedd Dewi tua 1095, Lifris o Lancarfan fuchedd Cadog, a chlerigwyr eraill fucheddau Illtud, Padarn, Gwynllyw, Cybi, Brynach, Carannog a Thathyw. Copïwyd y rhan fwyaf o’r bucheddau Lladin hyn i un llyfr mawr tua’r flwyddyn 1200, sydd bellach yn y Llyfrgell Brydeinig (Cotton Vespasian A. xiv). Yn y bedwaredd ganrif ar ddeg troswyd bucheddau Dewi a Beuno i’r Gymraeg, yn Llyfr Ancr Llanddewi Brefi.",
                  "Dyma’r cyfan o’r llyfr y casglodd y Parchedig William Jenkins Rees, rheithor Casgob yn Sir Faesyfed, hwy ynddo i Gymdeithas Llawysgrifau Cymru yn 1853: un ar hugain o fucheddau a chofnodion, pob un yn ei iaith ei hun, Lladin neu Gymraeg, wrth ochr ei Saesneg ef. Ochr yn ochr â saint Cymru mae tair buchedd a ddarllenai ac a gopïai’r Cymry, rhai Catrin a Margred a seintiau Iwerddon Aeddan o Ferns a Brendan y mordwywr; Bonedd y Saint; hanes Brychan a’i blant niferus; chwe emyn Cymraeg i Gurig ferthyr; a hanes byr y Brythoniaid a’u heglwys.",
                  "Mae’r bucheddau’n llawn rhyfeddodau: ffynhonnau’n codi lle syrth gwaed sant, bleiddiaid wedi’u troi’n garreg, carw gwyllt wedi’i ddofi gan Illtud. Hwy hefyd yw’r cofnodion hynaf o lawer o eglwysi Cymru ac o’r tiroedd a roddwyd iddynt, gydag enwau brenhinoedd a thystion. Mae gan bob buchedd ei thudalen ei hun, gyda theitlau penodau Rees lle rhoddodd ef hwy. Ar ffôn, mae’r botymau ar frig pob tudalen yn newid rhwng y gwreiddiol a’r Saesneg."],
         ed=[("Latin", "Lives of the Cambro British Saints, of the fifth and immediate succeeding centuries, from ancient Welsh & Latin MSS. in the British Museum and elsewhere, with English translations and explanatory notes, by the Rev. W. J. Rees (Llandovery: William Rees, for the Welsh MSS. Society, 1853): the Latin lives chiefly from Cotton MS Vespasian A. xiv (British Library)",
              "Lives of the Cambro British Saints … gan y Parch. W. J. Rees (Llanymddyfri: William Rees, dros Gymdeithas Llawysgrifau Cymru, 1853): y bucheddau Lladin yn bennaf o Lawysgrif Cotton Vespasian A. xiv (y Llyfrgell Brydeinig)"),
             ("Welsh", "The Welsh lives, pedigrees and hymns, in the same volume (1853), from manuscripts in the British Museum, Jesus College, Oxford, and elsewhere",
              "Y bucheddau, yr achau a’r emynau Cymraeg, yn yr un gyfrol (1853), o lawysgrifau yn yr Amgueddfa Brydeinig, Coleg Iesu, Rhydychen, ac mewn mannau eraill"),
             ("English", "W. J. Rees’s translation, in the same volume (1853)",
              "Cyfieithiad W. J. Rees, yn yr un gyfrol (1853)")]),
    dict(id="liber-landavensis", en="The Book of Llandaf", cy="Llyfr Llandaf", era="medieval", date="c. 1120–1134", dateCy="tua 1120–1134",
         about="book-llandaf.html", pic="book-llandaf.html", also=["place-llandaf.html", "town-llandaff.html"], partEn="this chapter", partCy="y bennod hon",
         orig=("Latin", "Lladin"), labCy=("The Latin and Old Welsh", "Y Lladin a’r Hen Gymraeg"),
         translator="W. J. Rees", translatorCy="W. J. Rees",
         labEn=("The English of W. J. Rees", "Saesneg W. J. Rees"),
         sumEn="The great book of the church of Llandaf in full: the lives of Dyfrig, Teilo and Euddogwy, the grants of land by the kings of Glywysing, Gwent and Ergyng with their bounds in Old Welsh, and the letters of the popes, the Latin beside W. J. Rees’s English of 1840.",
         sumCy="Llyfr mawr eglwys Llandaf yn llawn: bucheddau Dyfrig, Teilo ac Euddogwy, rhoddion tir brenhinoedd Glywysing, Gwent ac Erging gyda’u terfynau yn yr Hen Gymraeg, a llythyrau’r pabau, y Lladin wrth ochr Saesneg W. J. Rees o 1840.",
         introEn=["The Book of Llandaf was written at Llandaf in the years about 1120 to 1134, in the time of Bishop Urban. It gathers everything the church of Llandaf held dear: the lives of its three founding saints, Dyfrig, Teilo and Euddogwy; the Privilege of Teilo, the freedoms of his church; and about a hundred and fifty records of gifts of land, made by the kings of Glywysing, Gwent and Ergyng from the sixth century to the eleventh. Most of the grants end with the bounds of the land walked out in Old Welsh, from ford to stone to stream, and with the names of the witnesses, clergy and laity. The manuscript itself is now in the National Library of Wales.",
                  "Here is the whole of the book as the Rev. William Jenkins Rees, rector of Cascob in Radnorshire, printed it at Llandovery in 1840, the first book of the Welsh Manuscripts Society, from the copies in the libraries of Hengwrt and of Jesus College, Oxford. The Latin, with its Old Welsh names and bounds, stands beside his English, chapter by chapter, as he set it out: the lives first, then the grants bishop by bishop, from Ufelwy and Berthwyn down to Herewald, then the letters of Pope Calixtus, Pope Honorius and Pope Innocent to Bishop Urban. At the end are the old notes of gifts to Teilo written in the margins of the Gospel book of Saint Chad, the gospels that once lay on the altar at Llandeilo.",
                  "The grants are the heart of the book. King after king, Meurig son of Tewdrig, Morgan, Ithael, Hywel and Gruffudd ap Llywelyn, gives land “to God, and to Saint Dubricius, Saint Teilo and Saint Oudoceus”, for his soul or in penance for a wrong, and the names of hundreds of places in south-east Wales are written down here for the first time. Rees’s own notes are left out. On a phone, the buttons at the top of each page switch between the Latin and the English."],
         introCy=["Ysgrifennwyd Llyfr Llandaf yn Llandaf tua’r blynyddoedd 1120 i 1134, yn amser yr Esgob Urban. Mae’n casglu popeth a oedd yn annwyl gan eglwys Llandaf: bucheddau ei thri sant sefydlu, Dyfrig, Teilo ac Euddogwy; Braint Teilo, rhyddid ei eglwys; a thua chant a hanner o gofnodion o roddion tir, a wnaed gan frenhinoedd Glywysing, Gwent ac Erging o’r chweched ganrif hyd yr unfed ar ddeg. Daw’r rhan fwyaf o’r rhoddion i ben gyda therfynau’r tir wedi’u cerdded yn yr Hen Gymraeg, o ryd i garreg i nant, a chydag enwau’r tystion, yn glerigwyr ac yn lleygwyr. Mae’r llawysgrif ei hun bellach yn Llyfrgell Genedlaethol Cymru.",
                  "Dyma’r llyfr cyfan fel yr argraffodd y Parchedig William Jenkins Rees, rheithor Casgob yn Sir Faesyfed, ef yn Llanymddyfri yn 1840, llyfr cyntaf Cymdeithas Llawysgrifau Cymru, o’r copïau yn llyfrgelloedd Hengwrt a Choleg Iesu, Rhydychen. Saif y Lladin, gyda’i henwau a’i therfynau yn yr Hen Gymraeg, wrth ochr ei Saesneg ef, bennod wrth bennod, fel y’i gosododd: y bucheddau yn gyntaf, yna’r rhoddion esgob wrth esgob, o Ufelwy a Berthwyn hyd Herewald, yna llythyrau’r Pab Calixtus, y Pab Honorius a’r Pab Innocent at yr Esgob Urban. Ar y diwedd mae’r hen nodiadau am roddion i Deilo a ysgrifennwyd ar ymylon Llyfr Efengylau Sant Chad, yr efengylau a fu unwaith ar yr allor yn Llandeilo.",
                  "Y rhoddion yw calon y llyfr. Mae brenin ar ôl brenin, Meurig ap Tewdrig, Morgan, Ithel, Hywel a Gruffudd ap Llywelyn, yn rhoi tir “i Dduw, ac i Sant Dyfrig, Sant Teilo a Sant Euddogwy”, er mwyn ei enaid neu’n benyd am gam, ac ysgrifennir enwau cannoedd o leoedd yn ne-ddwyrain Cymru yma am y tro cyntaf. Gadawyd nodiadau Rees ei hun allan. Ar ffôn, mae’r botymau ar frig pob tudalen yn newid rhwng y Lladin a’r Saesneg."],
         ed=[("Latin", "The Liber Landavensis, Llyfr Teilo, or the Ancient Register of the Cathedral Church of Llandaff; from MSS. in the libraries of Hengwrt, and of Jesus College, Oxford: with an English translation and explanatory notes, by the Rev. W. J. Rees (Llandovery: William Rees, for the Welsh MSS. Society, 1840)",
              "The Liber Landavensis, Llyfr Teilo … gan y Parch. W. J. Rees (Llanymddyfri: William Rees, dros Gymdeithas Llawysgrifau Cymru, 1840), o lawysgrifau yn llyfrgelloedd Hengwrt a Choleg Iesu, Rhydychen"),
             ("English", "W. J. Rees’s translation, in the same volume (1840)",
              "Cyfieithiad W. J. Rees, yn yr un gyfrol (1840)")]),
    dict(id="brut-tysilio", en="Brut y Brenhinedd: the Brut of Tysilio", cy="Brut y Brenhinedd: Brut Tysilio", era="medieval", date="Brutus to Cadwaladr", dateCy="Brutus hyd Gadwaladr",
         about="text-tysilio.html", pic="book-brut-brenhinedd.html", also=["book-brut-brenhinedd.html"], partEn="this book of the history", partCy="y llyfr hwn o’r hanes",
         translator="Peter Roberts", translatorCy="Peter Roberts",
         sumEn="The history of the kings of Britain in Welsh, from Brutus of Troy to Cadwaladr the Blessed, in the copy the old scholars called the Brut of Tysilio: the Welsh of the Myvyrian Archaiology beside Peter Roberts’s English of 1811.",
         sumCy="Hanes brenhinoedd Prydain yn Gymraeg, o Frutus o Gaerdroea hyd Gadwaladr Fendigaid, yn y copi a alwai’r hen ysgolheigion yn Frut Tysilio: Cymraeg y Myvyrian Archaiology wrth ochr Saesneg Peter Roberts o 1811.",
         introEn=["Brut y Brenhinedd, the Chronicle of the Kings, is the history of the Britons as the Welsh told it for five hundred years: Brutus and his Trojans coming to the Island of Britain and naming it after himself, Lear and his daughters, Dyfnwal Moelmud the lawgiver, Beli and Brân, Lludd who rebuilt London, Caswallon who fought Julius Caesar, Elen Luyddog and Macsen, Vortigern and the two dragons of Dinas Emrys, Merlin, Uther and Arthur, down to Cadwaladr the Blessed, the last king of the Britons to wear the crown of the Island. Every Welsh library of the Middle Ages had a copy, and the poets and the princes knew it as the story of their own people.",
                  "There are many copies, each a little different. This is the one the scholars of the eighteenth century called the Brut of Tysilio, after Saint Tysilio of Meifod. It ends with the words of Walter, Archdeacon of Oxford, who says that he turned the book from Welsh into Latin, and in his old age turned it again from Latin into Welsh; Geoffrey of Monmouth wrote that Walter had given him “a very ancient book in the British tongue”, and the scholars of the revival believed this might be that book. The Welsh here is the text as the Myvyrian Archaiology of Wales printed it, in the second edition of 1870, with the spelling of the old copy: v for f, y for u and often for w, d for dd. The English is Peter Roberts’s translation of 1811, The Chronicle of the Kings of Britain, the first time this Welsh Brut was put into English.",
                  "Roberts printed his translation in four books, and I have kept them, cutting the long fourth book in three: the coming of the Saxons and Merlin, the reign of Arthur, and the kings after Arthur. His long notes, and the second version he printed under the first in book one (the Book of Basingwerk), are left out. Each part opens on a page of its own, with the Welsh and the English side by side; on a phone, the buttons at the top switch between the two."],
         introCy=["Brut y Brenhinedd yw hanes y Brythoniaid fel yr adroddodd y Cymry ef am bum can mlynedd: Brutus a’i Droeaid yn dod i Ynys Prydain ac yn ei henwi ar ei ôl ei hun, Llŷr a’i ferched, Dyfnwal Moelmud y deddfwr, Beli a Brân, Lludd a ailadeiladodd Lundain, Caswallon a ymladdodd ag Iŵl Cesar, Elen Luyddog a Macsen, Gwrtheyrn a dwy ddraig Dinas Emrys, Myrddin, Uthr ac Arthur, hyd Gadwaladr Fendigaid, brenin olaf y Brythoniaid i wisgo coron yr Ynys. Roedd copi ym mhob llyfrgell Gymreig yn yr Oesoedd Canol, ac roedd y beirdd a’r tywysogion yn ei adnabod fel hanes eu pobl eu hunain.",
                  "Mae llawer o gopïau, pob un ychydig yn wahanol. Hwn yw’r un a alwodd ysgolheigion y ddeunawfed ganrif yn Frut Tysilio, ar ôl Sant Tysilio o Feifod. Mae’n gorffen gyda geiriau Gwallter, Archddiacon Rhydychen, sy’n dweud iddo droi’r llyfr o’r Gymraeg i’r Lladin, ac yn ei henaint ei droi eilwaith o’r Lladin i’r Gymraeg; ysgrifennodd Sieffre o Fynwy fod Gwallter wedi rhoi iddo “lyfr hen iawn yn yr iaith Frythoneg”, a chredai ysgolheigion y dadeni y gallai mai hwn oedd y llyfr hwnnw. Y Gymraeg yma yw’r testun fel yr argraffodd y Myvyrian Archaiology of Wales ef, yn ail argraffiad 1870, gydag orgraff yr hen gopi: v am f, y am u ac yn aml am w, d am dd. Y Saesneg yw cyfieithiad Peter Roberts o 1811, The Chronicle of the Kings of Britain, y tro cyntaf i’r Brut Cymraeg hwn gael ei roi yn Saesneg.",
                  "Argraffodd Roberts ei gyfieithiad mewn pedwar llyfr, ac rwyf wedi’u cadw, gan dorri’r pedwerydd llyfr hir yn dri: dyfodiad y Saeson a Myrddin, teyrnasiad Arthur, a’r brenhinoedd ar ôl Arthur. Gadawyd allan ei nodiadau hir, a’r ail fersiwn a argraffodd o dan y cyntaf yn llyfr un (Llyfr Dinas Basing). Mae pob rhan yn agor ar dudalen ei hun, gyda’r Gymraeg a’r Saesneg ochr yn ochr; ar ffôn, mae’r botymau ar y brig yn newid rhwng y ddwy."],
         ed=[("Welsh", "The Welsh text of Brut Tysilio as printed in The Myvyrian Archaiology of Wales, collected out of ancient manuscripts, by Owen Jones, Edward Williams and William Owen Pughe (second edition, Denbigh: Thomas Gee, 1870; first printed 1801)",
              "Testun Cymraeg Brut Tysilio fel yr argraffwyd ef yn The Myvyrian Archaiology of Wales, gan Owen Jones, Edward Williams a William Owen Pughe (ail argraffiad, Dinbych: Thomas Gee, 1870; argraffwyd gyntaf 1801)"),
             ("English", "Peter Roberts’s translation, The Chronicle of the Kings of Britain; translated from the Welsh copy attributed to Tysilio (London: E. Williams, 1811)",
              "Cyfieithiad Peter Roberts, The Chronicle of the Kings of Britain; translated from the Welsh copy attributed to Tysilio (Llundain: E. Williams, 1811)")]),
    dict(id="cyfraith-hywel", en="The Laws of Hywel Dda", cy="Cyfraith Hywel Dda", era="medieval", date="c. 940; copied 1200–1500", dateCy="tua 940; copïwyd 1200–1500",
         about="book-laws.html", pic="book-laws.html", also=["story-hywel.html"], partEn="this part of the laws", partCy="y rhan hon o’r gyfraith",
         translator="Aneurin Owen", translatorCy="Aneurin Owen",
         sumEn="The laws of Wales as Hywel Dda gave them, in full in all three of their old forms, the laws of Gwynedd, Dyfed and Gwent: the Welsh of the medieval law books beside Aneurin Owen’s English of 1841.",
         sumCy="Cyfraith Cymru fel y rhoddodd Hywel Dda hi, yn llawn yn ei thair hen ffurf, cyfraith Gwynedd, Dyfed a Gwent: Cymraeg llyfrau cyfraith yr Oesoedd Canol wrth ochr Saesneg Aneurin Owen o 1841.",
         introEn=["The law of Hywel Dda was the law of Wales for four hundred years. The old law books open by telling how Hywel the Good, son of Cadell, king of the Welsh, called six men from every commote of Wales to the White House on the Taf, at Whitland, in Lent, and how with them he looked over the old laws, kept some, mended some, set aside others and made new ones. The laws that came from it are some of the most remarkable of medieval Europe: a man’s worth and his honour each had their price, wrongs were settled by payment to the injured and his kin rather than by revenge, and a wife kept her own share of the household if a marriage ended. They set out everything from the duties of the king’s court and its twenty-four officers to the value of a cat, a harp and a hawk.",
                  "The laws come down in three forms, each from its own part of Wales, which Aneurin Owen named the Venedotian Code (Gwynedd), the Dimetian Code (Dyfed) and the Gwentian Code (Gwent); scholars today call them the Book of Iorwerth, the Book of Blegywryd and the Book of Cyfnerth. Owen, the son of the lexicographer William Owen Pughe, spent years on the manuscripts for the Record Commission, and his Ancient Laws and Institutes of Wales (1841) was the first time the laws were printed whole. The Welsh here is the text as he printed it, each code from its best manuscript, keeping their old spelling (in the Gwynedd code e is often written for y, and u for w); the words in square brackets he added from other manuscripts. The English is his translation, printed on the facing page.",
                  "Each code is printed in its books as Owen gave them, the long books in two or three parts. Owen’s notes and the readings of the other manuscripts, printed at the foot of his pages, are left out. On a phone, the buttons at the top of each page switch between the Welsh and the English."],
         introCy=["Cyfraith Hywel Dda oedd cyfraith Cymru am bedwar can mlynedd. Mae’r hen lyfrau cyfraith yn agor drwy adrodd sut y galwodd Hywel Dda fab Cadell, brenin y Cymry, chwe gŵr o bob cwmwd yng Nghymru i’r Tŷ Gwyn ar Daf, yn Hendy-gwyn, yn y Grawys, a sut yr edrychodd gyda hwy dros yr hen gyfreithiau, gan gadw rhai, diwygio rhai, rhoi eraill o’r neilltu a gwneud rhai newydd. Mae’r cyfreithiau a ddaeth ohono ymhlith rhai mwyaf rhyfeddol Ewrop yr Oesoedd Canol: roedd i werth dyn a’i sarhad eu pris, setlwyd camweddau drwy dâl i’r un a gafodd gam ac i’w genedl yn hytrach na thrwy ddial, a chadwai gwraig ei chyfran ei hun o’r cartref pe bai priodas yn dod i ben. Maent yn gosod popeth, o ddyletswyddau llys y brenin a’i bedwar swyddog ar hugain hyd werth cath, telyn a hebog.",
                  "Daw’r gyfraith i lawr mewn tair ffurf, pob un o’i rhan ei hun o Gymru, a enwodd Aneurin Owen yn Ddull Gwynedd, Dull Dyfed a Dull Gwent; heddiw gelwir hwy yn Llyfr Iorwerth, Llyfr Blegywryd a Llyfr Cyfnerth. Treuliodd Owen, mab y geiriadurwr William Owen Pughe, flynyddoedd ar y llawysgrifau dros Gomisiwn y Cofnodion, a’i Ancient Laws and Institutes of Wales (1841) oedd y tro cyntaf i’r gyfraith gael ei hargraffu’n gyfan. Y Gymraeg yma yw’r testun fel yr argraffodd ef hi, pob dull o’i lawysgrif orau, gan gadw eu hen orgraff (yn Nhull Gwynedd ysgrifennir e yn aml am y, ac u am w); ychwanegodd ef y geiriau rhwng bachau sgwâr o lawysgrifau eraill. Ei gyfieithiad ef yw’r Saesneg, a argraffwyd ar y dudalen gyferbyn.",
                  "Argraffwyd pob dull yn ei lyfrau fel y rhoddodd Owen hwy, a’r llyfrau hir mewn dwy neu dair rhan. Gadawyd allan nodiadau Owen a darlleniadau’r llawysgrifau eraill, a argraffwyd ar waelod ei dudalennau. Ar ffôn, mae’r botymau ar frig pob tudalen yn newid rhwng y Gymraeg a’r Saesneg."],
         ed=[("Welsh", "The Welsh texts of the Venedotian, Dimetian and Gwentian codes as printed by Aneurin Owen in Ancient Laws and Institutes of Wales (London: Commissioners on the Public Records, 1841), volume one of the octavo edition",
              "Testunau Cymraeg Dull Gwynedd, Dull Dyfed a Dull Gwent fel yr argraffwyd hwy gan Aneurin Owen yn Ancient Laws and Institutes of Wales (Llundain: Comisiynwyr y Cofnodion Cyhoeddus, 1841), cyfrol gyntaf yr argraffiad wythplyg"),
             ("English", "Aneurin Owen’s translation, in the same volume (1841)",
              "Cyfieithiad Aneurin Owen, yn yr un gyfrol (1841)")]),
    dict(id="red-book-histories", en="The Red Book’s histories of Troy and the Saxons", cy="Hanesion y Llyfr Coch: Troea a’r Saeson", era="medieval",
         date="copied c. 1382–1410", dateCy="copïwyd tua 1382–1410", welshOnly=True,
         about="book-red.html", pic="book-red.html", also=[], partEn="the whole of it", partCy="y cyfan",
         sumEn="The shorter histories of the Red Book of Hergest in full, in its own medieval Welsh: the History of Dares and the fall of Troy, the Chronicle of the Saxons, the count of years from Gwrtheyrn to King John, and the Prophecy of the Eagle.",
         sumCy="Hanesion byrrach Llyfr Coch Hergest yn llawn, yn ei Gymraeg canoloesol ei hun: Ystorya Dared a chwymp Troea, Brut y Saesson, cyfrif y blynyddoedd o oes Gwrtheyrn hyd y Brenin Ieuan, a Phroffwydoliaeth yr Eryr.",
         introEn=["The Red Book of Hergest, written for Hopcyn ap Tomas of Ynysforgan near Swansea about 1400, opens with the story of Troy. Ystorya Dared is the Welsh telling of the history said to have been written by Dares the Phrygian, a Trojan who saw the war: Jason and the Argonauts, the first sack of Troy, Paris carrying Helen away, the long siege, Hector and Achilles, and the fall of the city. It stands first because the Britons counted Brutus, great-grandson of Aeneas, as their founder, so the history of Troy was the first chapter of their own.",
                  "After the Brut of the kings and the chronicle of the princes the Red Book has two short histories of its own. Brut y Saesson, the Chronicle of the Saxons, runs from Cadwaladr the Blessed to 1382, the sixth year of Richard II, telling the kings of England beside the deeds of the Welsh princes; the Red Book holds the oldest copy of it. The second counts the years from the age of Gwrtheyrn and Arthur’s victory at Badon down to King John. To these is added the Prophecy of the Eagle, which the eagle spoke at Shaftesbury while the town was being built, as the Brut tells; the Red Book’s own copy has never been printed, so the copy here is the one the Myvyrian Archaiology printed in 1870 from a manuscript in London.",
                  "The Welsh is printed as the Red Book has it, in its own spelling: u and v often stand for w and f, k for c, and a small word is often joined to the next (aelwit for a elwit). John Rhys and J. Gwenogvryn Evans printed the Red Book letter by letter in 1890; the scan of their book reads some letters wrongly, and these have been put right where the sense is plain. No old English translation of these pieces was ever printed, so they are given in Welsh alone."],
         introCy=["Mae Llyfr Coch Hergest, a ysgrifennwyd i Hopcyn ap Tomas o Ynysforgan ger Abertawe tua 1400, yn agor â stori Troea. Ystorya Dared yw’r fersiwn Cymraeg o’r hanes y dywedir i Dared o Ffrygia ei ysgrifennu, gŵr o Droea a welodd y rhyfel: Iason a’r Argonawtiaid, y dinistr cyntaf ar Droea, Paris yn dwyn Helen, y gwarchae hir, Hector ac Achil, a chwymp y ddinas. Mae’n sefyll yn gyntaf am fod y Brythoniaid yn cyfrif Brutus, gorwyr Aeneas, yn sylfaenydd iddynt, felly hanes Troea oedd pennod gyntaf eu hanes eu hunain.",
                  "Ar ôl Brut y Brenhinedd a Brut y Tywysogion mae gan y Llyfr Coch ddau hanes byr ei hun. Mae Brut y Saesson yn rhedeg o Gadwaladr Fendigaid hyd 1382, chweched flwyddyn Rhisiart II, gan adrodd brenhinoedd Lloegr wrth ochr gweithredoedd tywysogion Cymru; yn y Llyfr Coch y mae’r copi hynaf ohono. Mae’r ail yn cyfrif y blynyddoedd o oes Gwrtheyrn a buddugoliaeth Arthur ym Maddon hyd y Brenin Ieuan. Ychwanegir atynt Broffwydoliaeth yr Eryr, a lefarodd yr eryr yng Nghaer Septon tra adeiladwyd y dref, fel y dywed y Brut; ni argraffwyd copi’r Llyfr Coch ei hun erioed, felly’r copi yma yw’r un a argraffodd y Myvyrian Archaiology yn 1870 o lawysgrif yn Llundain.",
                  "Argraffwyd y Gymraeg fel y mae yn y Llyfr Coch, yn ei orgraff ei hun: mae u a v yn aml yn sefyll am w ac f, k am c, a chysylltir gair bach yn aml â’r nesaf (aelwit am a elwit). Argraffodd John Rhys a J. Gwenogvryn Evans y Llyfr Coch lythyren wrth lythyren yn 1890; mae sgan eu llyfr yn darllen rhai llythrennau’n anghywir, a chywirwyd y rhain lle mae’r ystyr yn eglur. Ni argraffwyd hen gyfieithiad Saesneg o’r darnau hyn erioed, felly fe’u rhoddir yn Gymraeg yn unig."],
         ed=[("Welsh", "Ystorya Dared, Brut y Saesson and ‘O oes Gwrtheyrn Gwrtheneu’ from The Text of the Bruts from the Red Book of Hergest, edited by John Rhys and J. Gwenogvryn Evans (Oxford, 1890), pp. 1–39 and 385–406",
              "Ystorya Dared, Brut y Saesson ac ‘O oes Gwrtheyrn Gwrtheneu’ o The Text of the Bruts from the Red Book of Hergest, golygwyd gan John Rhys a J. Gwenogvryn Evans (Rhydychen, 1890), tt. 1–39 a 385–406"),
             ("Welsh", "Proffwydoliaeth yr Eryr from The Myvyrian Archaiology of Wales (Denbigh: Thomas Gee, 1870), p. 561",
              "Proffwydoliaeth yr Eryr o The Myvyrian Archaiology of Wales (Dinbych: Thomas Gee, 1870), t. 561")]),
    dict(id="seint-greal", en="The Holy Grail", cy="Y Seint Greal", era="medieval", date="copied c. 1400", dateCy="copïwyd tua 1400",
         about="text-greal.html", pic="story-joseph.html", also=[], partEn="these chapters of the Grail", partCy="y penodau hyn o’r Greal",
         translator="Robert Williams", translatorCy="Robert Williams",
         sumEn="The whole of the great Welsh book of the Holy Grail: Galaath, Peredur, Bwrt, Lawnslot and Gwalchmei in the quest, Arthur at the chapel of Saint Austin, and the long adventures of Peredur, the Welsh of Peniarth MS 11 beside Robert Williams’s English of 1876.",
         sumCy="Llyfr Cymraeg mawr y Greal Sanctaidd yn gyfan: Galaath, Peredur, Bwrt, Lawnslot a Gwalchmei ar y chwest, Arthur yng nghapel Awstin Sant, ac anturiaethau hir Peredur, Cymraeg Llawysgrif Peniarth 11 wrth ochr Saesneg Robert Williams o 1876.",
         introEn=["Y Seint Greal is the Welsh book of the Holy Grail. A Welsh writer put two French romances into his own language and joined them into one book: first the Quest of the Holy Grail, in which Galaath, son of Lawnslot, sits in the Perilous Seat at Arthur’s court and goes out with Peredur and Bwrt to find the Grail; then the High History of the Grail, in which Arthur rides to the chapel of Saint Austin, and Gwalchmei, Lawnslot and Peredur ride through wasted forests to the castle of the Grail. The knights have their Welsh names, Gwalchmei, Peredur, Cai, Gwenhwyfar, and the Welsh is clear and strong.",
                  "The book was treasured in Wales. In the fifteenth century the poet Guto’r Glyn sent a poem to Trahaearn ab Ieuan ap Meurig of Gwent asking him to lend the Greal to Dafydd, abbot of Valle Crucis, ‘the book of eminent knights, the book of the mystery of all the Round Table’, in Williams’s English, and another poet begged the loan of it for the abbot of Neath. The copy printed here is Peniarth MS 11, written about 1400, which was kept at Hengwrt among the books of Robert Vaughan.",
                  "Here is the whole of it as the Rev. Robert Williams, rector of Rhydycroesau and canon of St Asaph, printed it in London in 1876, the first volume of his Selections from the Hengwrt MSS. He copied the manuscript letter by letter, with its own stops and its own chapters, 255 of them, and gave his own close English translation after it. I have put the two side by side, a few chapters to a page; the names of people and places are printed in small letters in the Welsh, as the manuscript has them. One leaf of the manuscript is lost, with chapter 147, and one page of the scan of the Welsh (page 21) could not be read, so part of chapter 10 is in English only. On a phone, the buttons at the top of each page switch between the Welsh and the English."],
         introCy=["Y Seint Greal yw llyfr Cymraeg y Greal Sanctaidd. Rhoddodd awdur o Gymro ddwy ramant Ffrangeg yn ei iaith ei hun a’u huno’n un llyfr: yn gyntaf Chwest y Greal Sanctaidd, lle mae Galaath, mab Lawnslot, yn eistedd yn y Gadair Beryglus yn llys Arthur ac yn mynd allan gyda Pheredur a Bwrt i chwilio am y Greal; yna Hanes Uchel y Greal, lle mae Arthur yn marchogaeth i gapel Awstin Sant, a Gwalchmei, Lawnslot a Pheredur yn marchogaeth drwy fforestydd diffaith i gastell y Greal. Mae gan y marchogion eu henwau Cymraeg, Gwalchmei, Peredur, Cai, Gwenhwyfar, ac mae’r Gymraeg yn eglur a chadarn.",
                  "Roedd y llyfr yn drysor yng Nghymru. Yn y bymthegfed ganrif anfonodd y bardd Guto’r Glyn gywydd at Drahaearn ab Ieuan ap Meurig o Went yn gofyn iddo fenthyg y Greal i Ddafydd, abad Glyn y Groes, ‘llyvr o enwog varchogion, llyvr o greft yr holl Vord Gron’, a gofynnodd bardd arall am ei fenthyg i abad Glyn-nedd. Y copi a argreffir yma yw Llawysgrif Peniarth 11, a ysgrifennwyd tua 1400, ac a gadwyd yn Hengwrt ymhlith llyfrau Robert Vaughan.",
                  "Dyma’r cyfan fel yr argraffodd y Parchedig Robert Williams, rheithor Rhydycroesau a chanon Llanelwy, ef yn Llundain yn 1876, cyfrol gyntaf ei Selections from the Hengwrt MSS. Copïodd y llawysgrif lythyren wrth lythyren, gyda’i hatalnodau a’i phenodau ei hun, 255 ohonynt, a rhoi ei gyfieithiad Saesneg agos ei hun ar ei hôl. Rhoddais y ddau ochr yn ochr, ychydig benodau i dudalen; argreffir enwau pobl a lleoedd mewn llythrennau bach yn y Gymraeg, fel y maent yn y llawysgrif. Collwyd un ddalen o’r llawysgrif, gyda phennod 147, ac ni ellid darllen un dudalen o sgan y Gymraeg (tudalen 21), felly mae rhan o bennod 10 yn Saesneg yn unig. Ar ffôn, mae’r botymau ar frig pob tudalen yn newid rhwng y Gymraeg a’r Saesneg."],
         ed=[("Welsh", "Y Seint Greal, being the adventures of King Arthur’s knights of the Round Table, in the quest of the Holy Greal, and on other occasions, edited with a translation and glossary by the Rev. Robert Williams (London: printed for the editor by Thomas Richards, 1876), Selections from the Hengwrt MSS. preserved in the Peniarth Library, vol. I: the text of Peniarth MS 11 (formerly Hengwrt), pp. 1–433. Scan: archive.org/details/selectionsfromhe02willuoft",
              "Y Seint Greal, being the adventures of King Arthur’s knights of the Round Table, in the quest of the Holy Greal, and on other occasions, golygwyd gyda chyfieithiad a geirfa gan y Parch. Robert Williams (Llundain: argraffwyd i’r golygydd gan Thomas Richards, 1876), Selections from the Hengwrt MSS. preserved in the Peniarth Library, cyf. I: testun Llawysgrif Peniarth 11 (Hengwrt gynt), tt. 1–433. Sgan: archive.org/details/selectionsfromhe02willuoft"),
             ("English", "Robert Williams’s translation, in the same volume (1876), pp. 437–720",
              "Cyfieithiad Robert Williams, yn yr un gyfrol (1876), tt. 437–720")]),
    dict(id="campeu-charlymaen", en="The Gests of Charlemagne", cy="Campeu Charlymaen", era="medieval", date="13th century; this copy 1336", dateCy="y 13eg ganrif; y copi hwn 1336",
         about="text-charlemagne.html", pic="book-peniarth.html", also=[], partEn="these chapters of the Gests", partCy="y penodau hyn o’r Campeu",
         translator="Robert Williams", translatorCy="Robert Williams",
         sumEn="The great Welsh book of Charlemagne in full: his pilgrimage to Jerusalem and his meeting with Hu Gadarn, the Chronicle of Turpin, the romance of Otuel and the Song of Roland, the Welsh beside Robert Williams’s English of 1892.",
         sumCy="Llyfr Cymraeg mawr Siarlymaen yn gyfan: ei bererindod i Gaersalem a’i gyfarfod â Hu Gadarn, Cronicl Turpin, rhamant Otfel a Chân Rolant, y Gymraeg wrth ochr Saesneg Robert Williams o 1892.",
         introEn=["Campeu Charlymaen, the Gests of Charlemagne, is the book in which the Welsh gathered the great stories of the king of France and his twelve peers. It has four parts. First the Pilgrimage: the queen tells Charlemagne that she knows a king finer than he, Hu Gadarn of Constantinople, and he rides to Jerusalem and on to Hu’s court to see for himself. Then the Chronicle of Turpin, Charlemagne’s wars in Spain against Aigolant, told as if by the archbishop who rode with him. Then the romance of Otuel, the Saracen knight who fights Roland and becomes a Christian. Last the Song of Roland: Gwenwlyd’s treason, and Roland, Oliver and Turpin at Roncesvalles.",
                  "The Welsh is the work of a master of prose. Madog ap Selyf put the Chronicle of Turpin into Welsh for Gruffudd ap Maredudd ab Owain ap Gruffudd ap Rhys, of the line of the Lord Rhys of Deheubarth, and the copy printed here ends with the words of its scribe: ‘This book Madawc ab Selyf translated, which John the Scholar wrote’, in the year 1336.",
                  "Here is the whole of it as the Rev. Robert Williams printed it in London in 1892, in the second volume of his Selections from the Hengwrt MSS., with his own close English translation. He kept the manuscript’s spelling and its 121 chapters; I have put the Welsh and the English side by side, a tale to a page, the long Song of Roland on two pages. The names are printed in small letters in the Welsh, as the manuscript has them. On a phone, the buttons at the top of each page switch between the Welsh and the English."],
         introCy=["Campeu Charlymaen yw’r llyfr lle casglodd y Cymry storïau mawr brenin Ffrainc a’i ddeuddeg cyfoed. Mae iddo bedair rhan. Yn gyntaf y Bererindod: mae’r frenhines yn dweud wrth Siarlymaen ei bod yn adnabod brenin glanach nag ef, Hu Gadarn o Gaergystennin, ac mae yntau’n marchogaeth i Gaersalem ac ymlaen i lys Hu i weld drosto’i hun. Yna Cronicl Turpin, rhyfeloedd Siarlymaen yn Sbaen yn erbyn Aigolant, wedi’u hadrodd fel pe gan yr archesgob a farchogai gydag ef. Yna rhamant Otfel, y marchog Sarasin sy’n ymladd â Rolant ac yn troi’n Gristion. Yn olaf Cân Rolant: brad Gwenwlyd, a Rolant, Oliver a Turpin yn Roncesvalles.",
                  "Gwaith meistr ar ryddiaith yw’r Gymraeg. Rhoddodd Madog ap Selyf Gronicl Turpin yn Gymraeg i Ruffudd ap Maredudd ab Owain ap Gruffudd ap Rhys, o linach yr Arglwydd Rhys o Ddeheubarth, ac mae’r copi a argreffir yma yn gorffen â geiriau ei ysgrifydd: ‘Y llyuyr hwn amchweles Madawc ab Selyf, yr hwn a yscriuennawd Jeuan yscolheic’, yn y flwyddyn 1336.",
                  "Dyma’r cyfan fel yr argraffodd y Parchedig Robert Williams ef yn Llundain yn 1892, yn ail gyfrol ei Selections from the Hengwrt MSS., gyda’i gyfieithiad Saesneg agos ei hun. Cadwodd orgraff y llawysgrif a’i 121 o benodau; rhoddais y Gymraeg a’r Saesneg ochr yn ochr, chwedl i dudalen, a Chân Rolant hir ar ddwy dudalen. Argreffir yr enwau mewn llythrennau bach yn y Gymraeg, fel y maent yn y llawysgrif. Ar ffôn, mae’r botymau ar frig pob tudalen yn newid rhwng y Gymraeg a’r Saesneg."],
         ed=[("Welsh", "Campeu Charlymaen, in Selections from the Hengwrt MSS. preserved in the Peniarth Library, vol. II, edited with a translation by the Rev. Robert Williams, the translation continued by the Rev. G. Hartwell Jones (London: Bernard Quaritch, 1892), pp. 1–118. Scan: archive.org/details/selectionsfromhe01willuoft",
              "Campeu Charlymaen, yn Selections from the Hengwrt MSS. preserved in the Peniarth Library, cyf. II, golygwyd gyda chyfieithiad gan y Parch. Robert Williams, y cyfieithiad wedi’i barhau gan y Parch. G. Hartwell Jones (Llundain: Bernard Quaritch, 1892), tt. 1–118. Sgan: archive.org/details/selectionsfromhe01willuoft"),
             ("English", "Robert Williams’s translation, The Gests of Charlemagne, in the same volume (1892), pp. 437–517",
              "Cyfieithiad Robert Williams, The Gests of Charlemagne, yn yr un gyfrol (1892), tt. 437–517")]),
    dict(id="bown-o-hamtwn", en="Bevis of Hampton", cy="Ystorya Bown de Hamtwn", era="medieval", date="13th century", dateCy="y 13eg ganrif",
         about="text-bown.html", pic="book-white.html", also=[], partEn="these chapters of the tale", partCy="y penodau hyn o’r chwedl",
         translator="Robert Williams", translatorCy="Robert Williams",
         sumEn="The whole Welsh tale of Bown of Hamtwn: sold as a boy, loved by the princess Josian, riding his horse Arwndel through wars and prisons to win back his father’s land, the Welsh beside Robert Williams’s English of 1892.",
         sumCy="Chwedl Gymraeg Bown o Hamtwn yn gyfan: wedi’i werthu’n fachgen, yn annwyl gan y dywysoges Josian, yn marchogaeth ei farch Arwndel drwy ryfeloedd a charcharau i ennill tir ei dad yn ôl, y Gymraeg wrth ochr Saesneg Robert Williams o 1892.",
         introEn=["Bown of Hamtwn is the great adventure tale of the Welsh Middle Ages. Giwn, the old earl of Hamtwn, is slain by the plotting of his young wife, and their son Bown is sold to merchants and carried to the East, to the court of King Ermin. There the princess Josian loves him; he wins the horse Arwndel, fights lions, giants and kings, lies seven years in a dungeon, escapes, and comes home at last to avenge his father and win back his land. The tale was told across Europe, and the Welsh storyteller made it his own, quick, plain and full of life.",
                  "Here is the whole of it as the Rev. Robert Williams printed it in London in 1892, in the second volume of his Selections from the Hengwrt MSS., with his own English translation. I have put the Welsh and the English side by side, in his 71 chapters, on three pages. On a phone, the buttons at the top of each page switch between the Welsh and the English."],
         introCy=["Bown o Hamtwn yw chwedl antur fawr yr Oesoedd Canol yng Nghymru. Lleddir Giwn, hen iarll Hamtwn, drwy gynllwyn ei wraig ifanc, a gwerthir Bown eu mab i fasnachwyr a’i ddwyn i’r Dwyrain, i lys y Brenin Ermin. Yno mae’r dywysoges Josian yn ei garu; mae yntau’n ennill y march Arwndel, yn ymladd â llewod, cewri a brenhinoedd, yn gorwedd saith mlynedd mewn daeargell, yn dianc, ac yn dod adref o’r diwedd i ddial ei dad ac ennill ei dir yn ôl. Adroddid y chwedl ar draws Ewrop, a gwnaeth y cyfarwydd Cymraeg hi’n eiddo iddo’i hun, yn chwim, yn eglur ac yn llawn bywyd.",
                  "Dyma’r cyfan fel yr argraffodd y Parchedig Robert Williams hi yn Llundain yn 1892, yn ail gyfrol ei Selections from the Hengwrt MSS., gyda’i gyfieithiad Saesneg ei hun. Rhoddais y Gymraeg a’r Saesneg ochr yn ochr, yn ei 71 o benodau, ar dair tudalen. Ar ffôn, mae’r botymau ar frig pob tudalen yn newid rhwng y Gymraeg a’r Saesneg."],
         ed=[("Welsh", "Bown o Hamtwn, in Selections from the Hengwrt MSS., vol. II, edited by the Rev. Robert Williams (London: Bernard Quaritch, 1892), pp. 118–188. Scan: archive.org/details/selectionsfromhe01willuoft",
              "Bown o Hamtwn, yn Selections from the Hengwrt MSS., cyf. II, golygwyd gan y Parch. Robert Williams (Llundain: Bernard Quaritch, 1892), tt. 118–188. Sgan: archive.org/details/selectionsfromhe01willuoft"),
             ("English", "Robert Williams’s translation, Bown of Hamtoun, in the same volume (1892), pp. 518–565",
              "Cyfieithiad Robert Williams, Bown of Hamtoun, yn yr un gyfrol (1892), tt. 518–565")]),
    dict(id="purdan-padric", en="Patrick’s Purgatory and other holy tales", cy="Purdan Padric a chwedlau sanctaidd eraill", era="medieval", date="14th century", dateCy="y 14eg ganrif",
         about="book-peniarth.html", pic="book-white.html", also=[], partEn="these tales", partCy="y chwedlau hyn",
         translator="Robert Williams and G. Hartwell Jones", translatorCy="Robert Williams a G. Hartwell Jones",
         sumEn="The holy tales the Welsh read in the Middle Ages: the knight Owain in Patrick’s Purgatory, the Life of Mary, the wood of the Cross, Pilate and Judas, the Sibyl’s prophecy, the Dream of Paul, the Holy Oil, the Land of Prester John and the child Ipotis, the Welsh beside the English of 1892.",
         sumCy="Y chwedlau sanctaidd a ddarllenai’r Cymry yn yr Oesoedd Canol: y marchog Owain ym Mhurdan Padrig, Buchedd Mair, pren y Groes, Pilat a Jwdas, proffwydoliaeth Sibli, Breuddwyd Pawl, yr Olew Bendigaid, Gwlad Ieuan Fendigaid a’r plentyn Ipotis, y Gymraeg wrth ochr y Saesneg o 1892.",
         introEn=["Beside the tales of knights, the Welsh of the Middle Ages read and copied a whole library of holy tales, put into their own tongue from the Latin. This book gathers the ones Robert Williams printed from the Hengwrt manuscripts. First Purdan Padric, Patrick’s Purgatory: the cave in Ireland where the knight Owain goes down alive, passes through the fires and pains, and comes out into the earthly paradise. Then the Life of the Virgin Mary and the childhood of Jesus, the Seven Deadly Sins, the story of the wood of the Cross from Adam’s grave to Calvary, and Y Groglith, the Passion read on Good Friday, with Helen finding the Cross.",
                  "Then come the dark stories of Pilate and Judas, the fifteen signs before Doomsday in englynion, the Prophecy of Sibyl the Wise, daughter of Priam of Troy, and the Dream of Paul, his journey through the pains of hell; the meaning of the Lord’s Prayer, the virtues of the Mass, the Annunciation and the Gospel of John; the story of the Holy Oil with which the kings were anointed, which begins with the hermit Nasciens in the days of Arthur; the letter of Prester John, the priest-king of the East, with all its wonders; and the questions of the Emperor Adrian and the wise child Ipotis, with the Creed of Athanasius after it. Several come from the White Book of Rhydderch.",
                  "Here is the whole of each as the Rev. Robert Williams printed it in London in 1892, in the second volume of his Selections from the Hengwrt MSS. Williams died in 1881, when the translation had reached the middle of the eighth chapter of Patrick’s Purgatory; the Rev. G. Hartwell Jones, professor of Latin at Cardiff, finished it. I have put the Welsh and the English side by side, with their own chapters, on five pages. Two pages of the scan of the Welsh (pages 334 and 335) could not be read, so the end of the Land of Prester John and the start of Ipotis are in English only. On a phone, the buttons at the top of each page switch between the Welsh and the English."],
         introCy=["Wrth ochr chwedlau’r marchogion, darllenai a chopïai Cymry’r Oesoedd Canol lyfrgell gyfan o chwedlau sanctaidd, wedi’u rhoi yn eu hiaith eu hunain o’r Lladin. Mae’r llyfr hwn yn casglu’r rhai a argraffodd Robert Williams o lawysgrifau Hengwrt. Yn gyntaf Purdan Padric: yr ogof yn Iwerddon lle mae’r marchog Owain yn mynd i lawr yn fyw, yn mynd drwy’r tanau a’r poenau, ac yn dod allan i’r baradwys ddaearol. Yna Buchedd Mair Forwyn a mebyd Iesu, y Saith Pechod Marwol, hanes pren y Groes o fedd Adda hyd Galfaria, ac Y Groglith, y Dioddefaint a ddarllenid ddydd Gwener y Groglith, gydag Elen yn cael y Groes.",
                  "Yna daw storïau tywyll Pilat a Jwdas, y pymtheg arwydd cyn Dydd Brawd mewn englynion, Proffwydoliaeth Sibli Ddoeth, merch Priaf o Droea, a Breuddwyd Pawl, ei daith drwy boenau uffern; ystyr Gweddi’r Arglwydd, rhinweddau’r Offeren, y Cyfarchiad ac Efengyl Ieuan; hanes yr Olew Bendigaid yr eneiniwyd y brenhinoedd ag ef, sy’n dechrau gyda’r meudwy Nasciens yn nyddiau Arthur; llythyr Ieuan Fendigaid, brenin-offeiriad y Dwyrain, a’i holl ryfeddodau; a holiadau’r Ymerawdwr Adrian a’r plentyn doeth Ipotis, gyda Chredo Athanasius ar ei ôl. Daw sawl un o Lyfr Gwyn Rhydderch.",
                  "Dyma bob un yn gyfan fel yr argraffodd y Parchedig Robert Williams hwy yn Llundain yn 1892, yn ail gyfrol ei Selections from the Hengwrt MSS. Bu farw Williams yn 1881, pan oedd y cyfieithiad wedi cyrraedd canol wythfed bennod Purdan Padric; gorffennwyd ef gan y Parchedig G. Hartwell Jones, athro Lladin yng Nghaerdydd. Rhoddais y Gymraeg a’r Saesneg ochr yn ochr, gyda’u penodau eu hunain, ar bum tudalen. Ni ellid darllen dwy dudalen o sgan y Gymraeg (tudalennau 334 a 335), felly mae diwedd Gwlad Ieuan Fendigaid a dechrau Ipotis yn Saesneg yn unig. Ar ffôn, mae’r botymau ar frig pob tudalen yn newid rhwng y Gymraeg a’r Saesneg."],
         ed=[("Welsh", "Purdan Padric, Buched Meir Wyry, Y Seith Pechawt Marwawl, Euangel Nicodemus, Y Groglith, Hanes Pontius Pilatus, Historia Judas, Arwydon cyn Dyd Brawt, Prophwydolyaeth Sibli Doeth, Breuddwyt Pawl, Pwyll y Pader, Rinweddeu Gwrando Offeren, Evengyl Ieuan, Yr Olew Bendigeid, Ystorya Gwlat Ieuan Vendigeit, Ipotis Ysprytawl and the Creed, in Selections from the Hengwrt MSS., vol. II, edited by the Rev. Robert Williams (London: Bernard Quaritch, 1892), pp. 188–301 and 324–349. Scan: archive.org/details/selectionsfromhe01willuoft",
              "Purdan Padric, Buched Meir Wyry, Y Seith Pechawt Marwawl, Euangel Nicodemus, Y Groglith, Hanes Pontius Pilatus, Historia Judas, Arwydon cyn Dyd Brawt, Prophwydolyaeth Sibli Doeth, Breuddwyt Pawl, Pwyll y Pader, Rinweddeu Gwrando Offeren, Evengyl Ieuan, Yr Olew Bendigeid, Ystorya Gwlat Ieuan Vendigeit, Ipotis Ysprytawl a’r Credo, yn Selections from the Hengwrt MSS., cyf. II, golygwyd gan y Parch. Robert Williams (Llundain: Bernard Quaritch, 1892), tt. 188–301 a 324–349. Sgan: archive.org/details/selectionsfromhe01willuoft"),
             ("English", "The translation of Robert Williams, continued from the middle of chapter VIII of Patrick’s Purgatory by the Rev. G. Hartwell Jones, in the same volume (1892), pp. 565–646 and 662–679",
              "Cyfieithiad Robert Williams, wedi’i barhau o ganol pennod VIII Purdan Padric gan y Parch. G. Hartwell Jones, yn yr un gyfrol (1892), tt. 565–646 a 662–679")]),
    dict(id="seith-doethion", en="The Seven Sages of Rome", cy="Chwedleu Seith Doethon Rufein", era="medieval", date="14th century", dateCy="y 14eg ganrif",
         about="text-sages.html", pic="book-jesus-20.html", also=[], partEn="the whole tale", partCy="y chwedl gyfan",
         translator="G. Hartwell Jones", translatorCy="G. Hartwell Jones",
         sumEn="The whole Welsh tale of the Seven Sages, ‘from the work of Llewelyn the Priest’: the emperor’s son bound to silence, the empress’s stories and the wise men’s answers, the Welsh beside the English of 1892.",
         sumCy="Chwedl Gymraeg y Saith Doethion yn gyfan, ‘o waith Llewelyn Offeiriad’: mab yr ymerawdwr dan rwymyn tawelwch, storïau’r ymerodres ac atebion y doethion, y Gymraeg wrth ochr y Saesneg o 1892.",
         introEn=["Diocletian, emperor of Rome, sends his only son to seven wise men to be taught. When the young man comes home, the stars warn him that he will die if he speaks for seven days. His stepmother accuses him falsely, and each night she tells the emperor a story to make him put his son to death; each morning one of the seven sages tells another story to save him. On the eighth day the son speaks, and the truth comes out. The tale was told from India to Wales, and the Welsh copy names its maker: ‘from the work of Llewelyn the Priest’.",
                  "Here is the whole of it as the Rev. Robert Williams printed it in London in 1892, in the second volume of his Selections from the Hengwrt MSS., with the English of the Rev. G. Hartwell Jones, who finished the translation after Williams’s death. I have put the Welsh and the English side by side, in their 44 chapters, on one page. On a phone, the buttons at the top of the page switch between the Welsh and the English."],
         introCy=["Mae Dioclesian, ymerawdwr Rhufain, yn anfon ei unig fab at saith gŵr doeth i’w ddysgu. Pan ddaw’r llanc adref, mae’r sêr yn ei rybuddio y bydd farw os llefara am saith niwrnod. Mae ei lysfam yn ei gyhuddo ar gam, a phob nos mae’n adrodd stori wrth yr ymerawdwr i beri iddo ladd ei fab; bob bore mae un o’r saith doethion yn adrodd stori arall i’w achub. Ar yr wythfed dydd mae’r mab yn llefaru, a daw’r gwir i’r golwg. Adroddid y chwedl o India hyd Gymru, ac mae’r copi Cymraeg yn enwi ei lluniwr: ‘o waith Llewelyn Offeiriad’.",
                  "Dyma’r cyfan fel yr argraffodd y Parchedig Robert Williams hi yn Llundain yn 1892, yn ail gyfrol ei Selections from the Hengwrt MSS., gyda Saesneg y Parchedig G. Hartwell Jones, a orffennodd y cyfieithiad ar ôl marw Williams. Rhoddais y Gymraeg a’r Saesneg ochr yn ochr, yn eu 44 o benodau, ar un dudalen. Ar ffôn, mae’r botymau ar frig y dudalen yn newid rhwng y Gymraeg a’r Saesneg."],
         ed=[("Welsh", "Seith Doethion Rufein, in Selections from the Hengwrt MSS., vol. II, edited by the Rev. Robert Williams (London: Bernard Quaritch, 1892), pp. 301–324. Scan: archive.org/details/selectionsfromhe01willuoft",
              "Seith Doethion Rufein, yn Selections from the Hengwrt MSS., cyf. II, golygwyd gan y Parch. Robert Williams (Llundain: Bernard Quaritch, 1892), tt. 301–324. Sgan: archive.org/details/selectionsfromhe01willuoft"),
             ("English", "The translation of the Rev. G. Hartwell Jones, The Seven Wise Men of Rome, in the same volume (1892), pp. 647–662",
              "Cyfieithiad y Parch. G. Hartwell Jones, The Seven Wise Men of Rome, yn yr un gyfrol (1892), tt. 647–662")]),
    dict(id="lucidar", en="Lucidar: the Elucidarium in Welsh", cy="Lucidar", era="medieval", date="before 1346; this copy 1594", dateCy="cyn 1346; y copi hwn 1594",
         about="book-peniarth.html", pic="book-llyfr-ancr.html", also=[], partEn="these chapters of Lucidar", partCy="y penodau hyn o’r Lucidar",
         translator="G. Hartwell Jones", translatorCy="G. Hartwell Jones",
         sumEn="The book of the Disciple and his Master in full: God, the angels, the fall and the coming of Christ, the Church and the sacraments, the last things and the joys of heaven, in questions and answers, the Welsh beside the English of 1892.",
         sumCy="Llyfr y Disgybl a’i Athro yn gyfan: Duw, yr angylion, y cwymp a dyfodiad Crist, yr Eglwys a’r sacramentau, y pethau olaf a llawenydd y nef, mewn holiadau ac atebion, y Gymraeg wrth ochr y Saesneg o 1892.",
         introEn=["Lucidar, ‘in Welsh Egluryn’, the book that makes things clear, is the Welsh version of the Elucidarium, the most widely read handbook of the faith in medieval Europe. A Disciple asks and his Master answers: what God is, why the angels fell, why man was made, why Christ came, what the Church and its sacraments are, what befalls the soul after death, how the world will end, and what the joys of heaven will be. The Disciple even asks what hope there is for merchants, knights and the tillers of the earth. It was loved in Wales: the Book of the Anchorite of Llanddewibrefi has a copy written in 1346, and the poet Dafydd y Coed named the Lusidarius among the books in Hopcyn ap Tomas’s court.",
                  "The copy printed here was made by Thomas Wiliems of Trefriw, the physician and scholar, who finished it in 1594. Here is the whole of it as the Rev. Robert Williams printed it in London in 1892, in the second volume of his Selections from the Hengwrt MSS., with the English of the Rev. G. Hartwell Jones. I have put the Welsh and the English side by side, in their own chapters, on four pages. In the Welsh, D. stands for the Disciple and M. for the Master. On a phone, the buttons at the top of each page switch between the Welsh and the English."],
         introCy=["Lucidar, ‘ynghymraec Egluryn’, y llyfr sy’n gwneud pethau’n eglur, yw’r fersiwn Cymraeg o’r Elucidarium, y llawlyfr ffydd a ddarllenid fwyaf yn Ewrop yr Oesoedd Canol. Mae Disgybl yn holi a’i Athro’n ateb: beth yw Duw, pam y syrthiodd yr angylion, pam y gwnaed dyn, pam y daeth Crist, beth yw’r Eglwys a’i sacramentau, beth a ddaw i’r enaid wedi marw, sut y daw’r byd i ben, a beth fydd llawenydd y nef. Mae’r Disgybl hyd yn oed yn holi pa obaith sydd i borthmyn, marchogion a llafurwyr y tir. Roedd yn annwyl yng Nghymru: mae copi yn Llyfr Ancr Llanddewibrefi a ysgrifennwyd yn 1346, ac enwodd y bardd Dafydd y Coed y Lusidarius ymhlith y llyfrau yn llys Hopcyn ap Tomas.",
                  "Gwnaed y copi a argreffir yma gan Thomas Wiliems o Drefriw, y meddyg a’r ysgolhaig, a’i gorffennodd yn 1594. Dyma’r cyfan fel yr argraffodd y Parchedig Robert Williams ef yn Llundain yn 1892, yn ail gyfrol ei Selections from the Hengwrt MSS., gyda Saesneg y Parchedig G. Hartwell Jones. Rhoddais y Gymraeg a’r Saesneg ochr yn ochr, yn eu penodau eu hunain, ar bedair tudalen. Yn y Gymraeg, mae D. yn sefyll am y Disgybl ac M. am yr Athro. Ar ffôn, mae’r botymau ar frig pob tudalen yn newid rhwng y Gymraeg a’r Saesneg."],
         ed=[("Welsh", "Lucidar, from the copy of Thomas Wiliems of Trefriw (1594), in Selections from the Hengwrt MSS., vol. II, edited by the Rev. Robert Williams (London: Bernard Quaritch, 1892), pp. 349–430. Scan: archive.org/details/selectionsfromhe01willuoft",
              "Lucidar, o gopi Thomas Wiliems o Drefriw (1594), yn Selections from the Hengwrt MSS., cyf. II, golygwyd gan y Parch. Robert Williams (Llundain: Bernard Quaritch, 1892), tt. 349–430. Sgan: archive.org/details/selectionsfromhe01willuoft"),
             ("English", "The translation of the Rev. G. Hartwell Jones, Lucidarius, in the same volume (1892), pp. 679–730",
              "Cyfieithiad y Parch. G. Hartwell Jones, Lucidarius, yn yr un gyfrol (1892), tt. 679–730")]),
    dict(id="ymborth-yr-enaid", en="The Food of the Soul", cy="Ymborth yr Enaid", era="medieval", date="14th century", dateCy="y 14eg ganrif",
         about="book-peniarth.html", pic="book-peniarth.html", also=[], partEn="the whole book", partCy="y llyfr cyfan",
         translator="G. Hartwell Jones", translatorCy="G. Hartwell Jones",
         sumEn="The Welsh book of the inner life in full: the faults to shun and the virtues to keep, the love of God that joins God and man, the visions of the spirit and the nine orders of angels, the Welsh beside the English of 1892.",
         sumCy="Llyfr Cymraeg y bywyd mewnol yn gyfan: y beiau i’w gochel a’r rhinweddau i’w cadw, cariad Duw sy’n cysylltu Duw a dyn, gweledigaethau’r ysbryd a naw gradd yr angylion, y Gymraeg wrth ochr y Saesneg o 1892.",
         introEn=["Ymborth yr Enaid, the Food of the Soul, calls itself the third book of Y Gysegrlan Fuchedd, the Holy Sanctuary of Life. It was written in Welsh by the fourteenth century, by a Welsh master of the spiritual life, and it has three parts: the faults to shun and the virtues to practise; the love of God, by which God and man are joined; and the raptures that come from that love, with the visions the spirit has in them, and the nine orders of the angels in heaven. It is one of the finest works of Welsh devotion.",
                  "Here is the whole of it as the Rev. Robert Williams printed it in London in 1892, in the second volume of his Selections from the Hengwrt MSS., from the copy of Thomas Wiliems of Trefriw; where that copy breaks off, the end was supplied from the Red Book of Talgarth, written in the later fourteenth century. The English is that of the Rev. G. Hartwell Jones. I have put the Welsh and the English side by side, in their own chapters, on one page. On a phone, the buttons at the top of the page switch between the Welsh and the English."],
         introCy=["Mae Ymborth yr Enaid yn galw ei hun yn drydydd llyfr Y Gysegrlan Fuchedd. Fe’i hysgrifennwyd yn Gymraeg erbyn y bedwaredd ganrif ar ddeg, gan feistr Cymreig ar y bywyd ysbrydol, ac mae iddo dair rhan: y beiau i’w gochel a’r rhinweddau i’w harfer; cariad Duw, sy’n cysylltu Duw a dyn; a’r perlewyg a ddaw o’r cariad hwnnw, gyda’r gweledigaethau a gaiff yr ysbryd ynddynt, a naw gradd yr angylion yn y nef. Mae’n un o weithiau gorau defosiwn Cymraeg.",
                  "Dyma’r cyfan fel yr argraffodd y Parchedig Robert Williams ef yn Llundain yn 1892, yn ail gyfrol ei Selections from the Hengwrt MSS., o gopi Thomas Wiliems o Drefriw; lle mae’r copi hwnnw’n torri, cyflenwyd y diwedd o Lyfr Coch Talgarth, a ysgrifennwyd yn niwedd y bedwaredd ganrif ar ddeg. Saesneg y Parchedig G. Hartwell Jones yw’r Saesneg. Rhoddais y Gymraeg a’r Saesneg ochr yn ochr, yn eu penodau eu hunain, ar un dudalen. Ar ffôn, mae’r botymau ar frig y dudalen yn newid rhwng y Gymraeg a’r Saesneg."],
         ed=[("Welsh", "Ymborth yr Enait, in Selections from the Hengwrt MSS., vol. II, edited by the Rev. Robert Williams, the last pages collated by Egerton Phillimore (London: Bernard Quaritch, 1892), pp. 431–456. Scan: archive.org/details/selectionsfromhe01willuoft",
              "Ymborth yr Enait, yn Selections from the Hengwrt MSS., cyf. II, golygwyd gan y Parch. Robert Williams, y tudalennau olaf wedi’u cymharu gan Egerton Phillimore (Llundain: Bernard Quaritch, 1892), tt. 431–456. Sgan: archive.org/details/selectionsfromhe01willuoft"),
             ("English", "The translation of the Rev. G. Hartwell Jones, The Food of the Soul, in the same volume (1892), pp. 730–747",
              "Cyfieithiad y Parch. G. Hartwell Jones, The Food of the Soul, yn yr un gyfrol (1892), tt. 730–747")]),
]
BY_ID = {b["id"]: b for b in BOOKS}


def _load(bid):
    fn = os.path.join(_HERE, "library_texts", bid + ".json")
    if not os.path.exists(fn):
        return []
    return json.load(open(fn, encoding="utf-8"))["chapters"]


for _b in BOOKS:
    _b["chapters"] = _load(_b["id"])
BOOKS = [b for b in BOOKS if b["chapters"]]   # a book shows only once its words are in
for _b in BOOKS:
    for _c in _b["chapters"]:
        assert _c.get("welsh") or _c.get("english"), f"library: {_b['id']}/{_c['id']} has no words"


def ch_href(b, c):
    return f'library-{b["id"]}-{c["id"]}.html'


def words(c):
    return sum(len(p.split()) for p in c.get("welsh", []) + c.get("english", []))


# the chapter of a book that a page of the site tells of: {"mabinogi-pwyll.html": (book, chapter)}, for "Read it in full" links
FOR_PAGE = {}
for _b in BOOKS:
    for _c in _b["chapters"]:
        for _p in ([_c["about"]] if _c.get("about") else []) + _c.get("also", []):
            FOR_PAGE.setdefault(_p, (_b, _c))
    FOR_PAGE.setdefault(_b["about"], (_b, None))
    for _p in _b.get("also", []):
        FOR_PAGE.setdefault(_p, (_b, None))
# text pages that tell of one part of a book whose JSON is made by a script (so the link cannot live in the JSON)
for _p, (_bid, _cid) in {"text-dares.html": ("red-book-histories", "dares-1"), "text-arfon.html": ("cyfraith-hywel", "v2-1"),
                         "text-llyfr-prawf.html": ("cyfraith-hywel", "v3-1"),
                         "text-gwerth-gwyllt-a-dof.html": ("cyfraith-hywel", "v3-1")}.items():
    for _b in BOOKS:
        for _c in (_b["chapters"] if _b["id"] == _bid else []):
            if _c["id"] == _cid:
                FOR_PAGE.setdefault(_p, (_b, _c))


def read_btn(page):
    """The solid "Read it in full" button for a page of the site that tells of a book in the library ("" if none)."""
    hit = FOR_PAGE.get(page)
    if not hit or page.startswith("mabinogi"):
        return ""
    b, c = hit
    if c:
        return (f'<a class="btn solid" href="{ch_href(b, c)}">{bi("Read it in full in the library: " + c["en"] + ", from " + b["en"], "Darllen yn llawn yn y llyfrgell: " + c["cy"] + ", o " + b["cy"])} →</a> ')
    href = f'library-{b["id"]}.html'
    o_en, o_cy = b.get("orig", ("Welsh", "Gymraeg"))
    if b.get("welshOnly"):
        return (f'<a class="btn solid" href="{href}">{bi("Read " + b["en"] + " in full, in the medieval Welsh", "Darllen " + b["cy"] + " yn llawn, yn y Gymraeg ganoloesol")} →</a> ')
    return (f'<a class="btn solid" href="{href}">{bi("Read " + b["en"] + " in full, the " + o_en + " beside the English", "Darllen " + b["cy"] + " yn llawn, y " + o_cy + " wrth ochr y Saesneg")} →</a> ')


CSS = """
.lib-books{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,22rem),1fr));gap:1rem;margin:1.2rem 0 0}
.lib-book{display:grid;grid-template-rows:auto 1fr;border:1px solid var(--line);border-radius:var(--r);background:var(--card);overflow:hidden;text-decoration:none;color:inherit}
.lib-book .th{aspect-ratio:16/7;background:var(--line);overflow:hidden}.lib-book .th img{width:100%;height:100%;object-fit:cover;display:block}
.lib-book .tx{padding:.9rem 1rem 1rem}.lib-book h3{font-family:var(--f-display);font-size:1.3rem;margin:0 0 .15rem}.lib-book:hover h3{text-decoration:underline}
.lib-book .meta{font-family:var(--f-mono);font-size:.74rem;letter-spacing:.05em;text-transform:uppercase;color:var(--muted);margin:0 0 .45rem}
.lib-book p{margin:0;color:var(--muted)}
.lib-toc{list-style:none;padding:0;margin:1rem 0 0;display:grid;gap:.5rem}
.lib-toc a{display:grid;grid-template-columns:2.4rem 1fr auto;gap:.8rem;align-items:baseline;padding:.7rem .9rem;border:1px solid var(--line);border-radius:var(--r);background:var(--card);text-decoration:none;color:inherit}
.lib-toc a:hover b{text-decoration:underline}
.lib-toc .n{font-family:var(--f-mono);color:var(--gold);font-size:.85rem}
.lib-toc b{font-family:var(--f-display);font-weight:600;font-size:1.08rem}.lib-toc small{display:block;color:var(--muted);font-style:italic}
.lib-toc .w{font-family:var(--f-mono);font-size:.72rem;color:var(--muted);white-space:nowrap}
.lib-ed{margin:1.4rem 0 0;padding:1rem 1.1rem;border:1px solid var(--line);border-left:3px solid var(--gold);border-radius:var(--r);background:var(--card);font-size:.93rem}
.lib-ed h3{font-family:var(--f-mono);font-size:.75rem;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:0 0 .5rem}
.lib-ed p{margin:.3rem 0}
.lib-switch{display:none;gap:.4rem;margin:0 0 1rem;flex-wrap:wrap}
.lib-switch button{font:500 .85rem var(--f-mono);padding:.4rem .9rem;border-radius:99px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
.lib-switch button[aria-pressed="true"]{background:var(--gold);border-color:var(--gold);color:#111}
.lib-cols{display:grid;grid-template-columns:1fr 1fr;gap:2.6rem;align-items:start;margin-top:1.6rem}
.lib-col .verse{padding-left:1.2rem;border-left:3px solid var(--line,#ddd)}
.lib-cols.one{grid-template-columns:minmax(0,46rem)}
.lib-col h2{font-family:var(--f-mono);font-size:.78rem;letter-spacing:.08em;text-transform:uppercase;color:var(--gold);margin:0 0 .9rem;padding-bottom:.5rem;border-bottom:1px solid var(--line)}
.lib-col p{margin:0 0 1em;line-height:1.75;font-size:1.04rem}
.lib-col.cym p{font-family:var(--f-body)}
.lib-col h3{font-family:var(--f-display);font-size:1.2rem;margin:1.6rem 0 .6rem}
@media (max-width:900px){
 .js .lib-switch{display:flex}
 .lib-cols{grid-template-columns:minmax(0,1fr);gap:1.6rem}
 .js .lib-cols[data-show="cy"] .lib-col.eng,.js .lib-cols[data-show="en"] .lib-col.cym{display:none}
}
"""

SWITCH_JS = """<script>(function(){var c=document.querySelector(".lib-cols");if(!c)return;var b=document.querySelectorAll(".lib-switch button");
function s(v){c.setAttribute("data-show",v);b.forEach(function(x){x.setAttribute("aria-pressed",x.getAttribute("data-v")===v)});try{localStorage.setItem("hc-lib",v)}catch(e){}}
var v=null;try{v=localStorage.getItem("hc-lib")}catch(e){}if(!v)v=document.documentElement.classList.contains("cy")?"cy":"en";
b.forEach(function(x){x.onclick=function(){s(x.getAttribute("data-v"))}});s(v)})()</script>"""


def setup(build_globals):
    g.update(build_globals)


def bi(en, cy, *a, **k):
    return g["bi"](en, cy, *a, **k)


def e(s):
    return g["e"](s)


def register_pictures():
    """Every page of a book shares the picture of the page named in its pic=."""
    PX = g["PX"]
    for b in BOOKS:
        ref = PX.for_page(b["pic"]) or PX.PAGE.get(b["pic"])
        if not ref:
            raise SystemExit(f"library: no picture for {b['id']} (pic={b['pic']}, src/library.py)")
        PX.PAGE.setdefault(f'library-{b["id"]}.html', ref)
        for c in b["chapters"]:
            PX.PAGE.setdefault(ch_href(b, c), (PX.for_page(c["about"]) if c.get("about") else None) or ref)
    PX.PAGE.setdefault("library.html", PX.for_page(BOOKS[0]["pic"]) if BOOKS else "g:trea-red-book")


def editions(b):
    rows = "".join(f'<p><b>{bi(w, {"Welsh": "Cymraeg", "English": "Saesneg", "Latin": "Lladin"}.get(w, w))}:</b> {bi(en, cy)}</p>' for w, en, cy in b["ed"])
    return (f'<div class="lib-ed"><h3>{bi("Where these words come from", "O ble daw’r geiriau hyn")}</h3>{rows}'
            f'<p>{bi("Both were printed long ago and are out of copyright. They are printed here as they were printed then, old spellings and all; the introductions are my own.", "Argraffwyd y ddau amser maith yn ôl ac maent y tu hwnt i hawlfraint. Fe’u hargreffir yma fel yr argraffwyd hwy bryd hynny, gyda’r hen sillafu a’r cyfan; fy rhai i yw’r cyflwyniadau.")}</p></div>')


def crumbs(b=None):
    s = f'<a href="index.html">{g["SITE"]}</a> / <a href="literature.html">{bi("Literature", "Llenyddiaeth")}</a> / <a href="library.html">{bi("The library", "Y llyfrgell")}</a>'
    if b:
        s += f' / <a href="library-{b["id"]}.html">{bi(b["en"], b["cy"])}</a>'
    return s


def hub_page():
    hero, section, page, card_pic = g["hero"], g["section"], g["page"], g["card_pic"]
    cards = ""
    for b in BOOKS:
        pic = card_pic(f'library-{b["id"]}.html') or card_pic(b["pic"])
        img = f'<img src="{pic[0]}" alt="" loading="lazy" decoding="async" style="object-position:{pic[1]}" onerror="this.remove()">' if pic else ""
        n = len(b["chapters"])
        w = sum(words(c) for c in b["chapters"])
        cards += (f'<a class="lib-book" href="library-{b["id"]}.html"><span class="th">{img}</span><span class="tx"><h3>{bi(b["en"], b["cy"])}</h3>'
                  f'<p class="meta">{bi(b["date"], b["dateCy"])} · {bi(f"{n} parts", f"{n} rhan")} · {bi(f"{w:,} words", f"{w:,} o eiriau")}</p>'
                  f'<p>{bi(b["sumEn"], b["sumCy"])}</p></span></a>')
    intro_en = ["Here the old books of Wales are printed in full: not a summary, not a few lines, but every word, the old Welsh beside the old English translation. They come from editions printed long ago, by the scholars of the nineteenth and early twentieth centuries who first set the manuscripts in type, so they are free for everyone to read.",
                "Where no old English translation was ever printed, as with the shorter histories of the Red Book of Hergest, the Welsh is given alone. The poems of the old books have pages of their own, named one by one on the list of old Welsh texts."]
    intro_cy = ["Yma argreffir hen lyfrau Cymru yn llawn: nid crynodeb, nid ychydig linellau, ond pob gair, yr hen Gymraeg wrth ochr yr hen gyfieithiad Saesneg. Daw’r testunau o argraffiadau a gyhoeddwyd amser maith yn ôl, gan ysgolheigion y bedwaredd ganrif ar bymtheg a dechrau’r ugeinfed a osododd y llawysgrifau mewn teip gyntaf, felly maent yn rhydd i bawb eu darllen.",
                "Lle na argraffwyd hen gyfieithiad Saesneg erioed, fel gyda hanesion byrrach Llyfr Coch Hergest, rhoddir y Gymraeg ar ei phen ei hun. Mae gan gerddi’r hen lyfrau eu tudalennau eu hunain, wedi’u henwi fesul un ar restr yr hen destunau Cymraeg."]
    main = (hero("medieval", f'<a href="index.html">{g["SITE"]}</a> / <a href="literature.html">{bi("Literature", "Llenyddiaeth")}</a>', "book", "c. 1050–1600", "tua 1050–1600",
                 "The library: the old books in full", "Y llyfrgell: yr hen lyfrau yn llawn",
                 "The old Welsh books printed whole, the Welsh of the manuscripts beside the old English translations.",
                 "Yr hen lyfrau Cymraeg wedi’u hargraffu’n gyfan, Cymraeg y llawysgrifau wrth ochr yr hen gyfieithiadau Saesneg.", art="book")
            + section(g["paras"](intro_en, intro_cy) + f'<div class="lib-books">{cards}</div>'
                      + f'<p class="l-links"><a class="btn solid" href="texts.html">{bi("The old Welsh texts", "Yr hen destunau Cymraeg")} →</a> '
                      + f'<a class="btn" href="books.html">{bi("The old books of Wales", "Hen lyfrau Cymru")} →</a> '
                      + f'<a class="btn" href="manuscripts.html">{bi("Every medieval Welsh manuscript", "Pob llawysgrif Gymraeg ganoloesol")} →</a></p>', top=True))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "headline": "The library: the old books of Wales in full", "inLanguage": ["en", "cy"]}
    return g["page"]("library.html", "The library: the old Welsh books in full · History of Wales",
                     "The old books of Wales printed in full, the medieval Welsh beside the old English translations: the Mabinogion and more.",
                     main, era="medieval", ld=ld, og_type="website", active="literature.html", track="page:library")


def book_page(i):
    b = BOOKS[i]
    hero, section = g["hero"], g["section"]
    toc = "".join(
        f'<li><a href="{ch_href(b, c)}"><span class="n">{k:02d}</span><span><b lang="cy">{e(c["cy"])}</b><small lang="en">{e(c["en"])}</small></span>'
        f'<span class="w">{bi(f"{words(c):,} words", f"{words(c):,} o eiriau")}</span></a></li>'
        for k, c in enumerate(b["chapters"], 1))
    about = f'<a class="btn" href="{b["about"]}">{bi("About " + b["en"], "Am " + b["cy"])} →</a> ' if b.get("about") else ""
    first = b["chapters"][0]
    body = section(g["paras"](b["introEn"], b["introCy"])
                   + f'<p class="l-links"><a class="btn solid" href="{ch_href(b, first)}">{bi("Start reading: " + first["en"], "Dechrau darllen: " + first["cy"])} →</a> {about}</p>'
                   + editions(b), top=True)
    contents = section(f'<ol class="lib-toc">{toc}</ol>', "Contents", "Cynnwys")
    prev_b, next_b = (BOOKS[i - 1] if i > 0 else None), (BOOKS[i + 1] if i + 1 < len(BOOKS) else None)
    pager = ((f'<a class="btn" href="library-{prev_b["id"]}.html">← {bi(prev_b["en"], prev_b["cy"])}</a>' if prev_b else f'<a class="btn" href="library.html">← {bi("The library", "Y llyfrgell")}</a>')
             + (f'<a class="btn solid" href="library-{next_b["id"]}.html">{bi(next_b["en"], next_b["cy"])} →</a>' if next_b else f'<a class="btn solid" href="library.html">{bi("The library", "Y llyfrgell")} →</a>'))
    main = (hero(b["era"], crumbs(), "book", b["date"], b["dateCy"], b["en"] + " in full", b["cy"] + " yn llawn", b["sumEn"], b["sumCy"], art="book")
            + body + contents + section(f'<div class="pager">{pager}</div>'))
    ld = {"@context": "https://schema.org", "@type": "Book", "name": b["en"], "alternateName": b["cy"], "inLanguage": ["cy", "en"], "description": b["sumEn"]}
    langs = "in Welsh" if b.get("welshOnly") else f'{b.get("orig", ("Welsh",))[0]} and English'
    return g["page"](f'library-{b["id"]}.html', f'{b["en"]} in full, {langs} · History of Wales', b["sumEn"], main, era=b["era"], ld=ld, active="literature.html", track=f'library:{b["id"]}')


def _paras(ps):
    out = ""
    for p in ps:
        if p.startswith("## "):
            out += f"<h3>{e(p[3:])}</h3>"
        elif "\n" in p:   # a poem: its lines kept
            out += f'<p class="verse">{"<br>".join(e(x) for x in p.split(chr(10)))}</p>'
        else:
            out += f"<p>{e(p)}</p>"
    return out


def chapter_page(b, k):
    c = b["chapters"][k]
    hero, section = g["hero"], g["section"]
    cym, eng = c.get("welsh", []), c.get("english", [])
    lab_cy = c.get("labCy") or b.get("labCy") or ("The Welsh", "Y Gymraeg")
    lab_en = c.get("labEn") or b.get("labEn") or ("The English of " + b.get("translator", "Lady Charlotte Guest"), "Saesneg " + b.get("translatorCy", "yr Arglwyddes Charlotte Guest"))
    cols = ""
    if cym:
        cols += f'<div class="lib-col cym" lang="{c.get("lang", "cy")}"><h2>{bi(*lab_cy)}</h2>{_paras(cym)}</div>'
    if eng:
        cols += f'<div class="lib-col eng" lang="en"><h2>{bi(*lab_en)}</h2>{_paras(eng)}</div>'
    switch = ""
    if cym and eng:
        o_en, o_cy = ("Latin", "Lladin") if c.get("lang") == "la" else ("Welsh", "Cymraeg")
        switch = (f'<div class="lib-switch" role="group" aria-label="Show‖Dangos"><button type="button" data-v="cy" aria-pressed="false">{bi(o_en, o_cy)}</button>'
                  f'<button type="button" data-v="en" aria-pressed="false">{bi("English", "Saesneg")}</button></div>')
    about = f'<a class="btn" href="{c["about"]}">{bi(*(c.get("aboutLab") or b.get("aboutLab", ("About this tale", "Am y chwedl hon"))))} →</a> ' if c.get("about") else ""
    note = (f'<p class="byline"><span>{bi(b["en"], b["cy"])} · {bi(f"part {k + 1} of {len(b["chapters"])}", f"rhan {k + 1} o {len(b["chapters"])}")}</span>'
            f'<span>{bi(f"{words(c):,} words", f"{words(c):,} o eiriau")}</span></p>')
    body = (f'<section class="article"><div class="wrap">{note}<p class="l-links">{about}<a class="btn" href="library-{b["id"]}.html">{bi("Contents", "Cynnwys")} →</a></p>'
            f'{switch}<div class="lib-cols{"" if cym and eng else " one"}">{cols}</div>{editions(b)}</div></section>')
    chs = b["chapters"]
    prev_c, next_c = (chs[k - 1] if k > 0 else None), (chs[k + 1] if k + 1 < len(chs) else None)
    pager = ((f'<a class="btn" href="{ch_href(b, prev_c)}">← {bi(prev_c["en"], prev_c["cy"])}</a>' if prev_c else f'<a class="btn" href="library-{b["id"]}.html">← {bi(b["en"], b["cy"])}</a>')
             + (f'<a class="btn solid" href="{ch_href(b, next_c)}">{bi(next_c["en"], next_c["cy"])} →</a>' if next_c else f'<a class="btn solid" href="library.html">{bi("The library", "Y llyfrgell")} →</a>'))
    part_en, part_cy = b.get("partEn", "the whole text"), b.get("partCy", "y testun cyfan")
    sub_en = c.get("sumEn") or f'{c["en"]}: {part_en}, the Welsh beside the English, from {b["en"]}.'
    sub_cy = c.get("sumCy") or f'{c["cy"]}: {part_cy}, y Gymraeg wrth ochr y Saesneg, o {b["cy"]}.'
    main = (hero(b["era"], crumbs(b), "book", bi_plain(b["en"]), b["cy"], c["cy"], c["cy"], sub_en, sub_cy, art="book")
            + body + section(f'<div class="pager">{pager}</div>'))
    ld = {"@context": "https://schema.org", "@type": "Chapter", "name": c["cy"], "alternateName": c["en"], "inLanguage": ["cy", "en"],
          "isPartOf": {"@type": "Book", "name": b["en"], "alternateName": b["cy"]}}
    return g["page"](ch_href(b, c), f'{c["cy"]} ({c["en"]}) in full · {b["en"]} · History of Wales', sub_en, main, era=b["era"], ld=ld, active="literature.html",
                     track=f'library:{b["id"]}:{c["id"]}', extra=SWITCH_JS if switch else "")


def bi_plain(s):
    return s


def pages():
    out = {"library.html": hub_page()}
    for i, b in enumerate(BOOKS):
        out[f'library-{b["id"]}.html'] = book_page(i)
        for k in range(len(b["chapters"])):
            out[ch_href(b, b["chapters"][k])] = chapter_page(b, k)
    return out
