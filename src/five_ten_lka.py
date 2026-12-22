"""Ten-minute top-ups, batch lka (26 November 2026): Elihu Yale, John Dee and Robert Recorde carried on to about a
2,300-word read, and one new chapter on the Welsh Tract (William Penn's 'New Wales')."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


# ---------------------------------------------------------------- sources
_c("lka-dwb-yale", ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"),
   "YALE family, of Plâs yn Iâl and Plas Grono, Wrexham",
   ("Arthur Herbert Dodd, Dictionary of Welsh Biography (1959), National Library of Wales",
    "Arthur Herbert Dodd, Y Bywgraffiadur Cymreig (1959), Llyfrgell Genedlaethol Cymru"),
   ("The family descended from Osbwrn Wyddel of Cors-y-gedol, whose great-great-grandson Elise married the heiress of "
    "Allt Llwyn Dragon, later Plâs yn Iâl. Thomas Yale (c. 1526–1577), fellow of Queens’ College, Cambridge, and doctor of "
    "laws in 1557, was made chancellor, vicar-general and judge of the court of audience by Archbishop Matthew Parker, was "
    "chancellor of Bangor diocese 1562–1570, Dean of Arches 1567–1573, and on Archbishop Grindal’s sequestration "
    "administered the whole province until his illness in November 1577. David Yale (died 1626) was rector of Llandegla "
    "1564–1573, chancellor of the diocese of Chester from 1587, and in 1598 bought land from the Erddigs of Erddig, keeping "
    "Plas Grono as the family seat until 1721. Elihu Yale lived in London and at Plas Grono, was a liberal benefactor of "
    "Wrexham church, and was buried at Wrexham; Plas Grono went back to the Erddig estate in 1728 and the house was pulled "
    "down in 1876.",
    "Disgynnai’r teulu o Osbwrn Wyddel o Gors-y-gedol; priododd Elise, gor-or-ŵyr iddo, aeres Allt Llwyn Dragon, a "
    "elwid wedyn yn Blas yn Iâl. Gwnaed Thomas Yale (c. 1526–1577), cymrawd yng Ngholeg y Frenhines, Caergrawnt, a doethur "
    "yn y gyfraith yn 1557, yn ganghellor, ficer cyffredinol a barnwr llys y gwrandawiad gan yr Archesgob Matthew Parker; bu’n "
    "ganghellor esgobaeth Bangor 1562–1570, yn Ddeon yr Arches 1567–1573, ac wedi atal yr Archesgob Grindal gweinyddodd yr "
    "holl dalaith hyd ei salwch ym mis Tachwedd 1577. Bu David Yale (bu farw 1626) yn rheithor Llandegla 1564–1573, yn "
    "ganghellor esgobaeth Caer o 1587, ac yn 1598 prynodd dir gan deulu Erddig, gan gadw Plas Grono yn gartref i’r teulu hyd "
    "1721. Bu Elihu Yale yn byw yn Llundain ac ym Mhlas Grono, roedd yn hael i eglwys Wrecsam, a chladdwyd ef yno; aeth Plas "
    "Grono yn ôl i stad Erddig yn 1728 a thynnwyd y tŷ i lawr yn 1876."),
   "https://biography.wales/article/s-YALE-PLA-1500")

_c("lka-dexter", ("Dexter, Governor Elihu Yale", "Dexter, Governor Elihu Yale"),
   "Governor Elihu Yale, in A Selection from the Miscellaneous Historical Papers of Fifty Years, pp. 84–101",
   ("Franklin Bowditch Dexter (New Haven, 1918; first read to the New Haven Colony Historical Society in December 1878), "
    "Internet Archive",
    "Franklin Bowditch Dexter (New Haven, 1918; darllenwyd gyntaf i Gymdeithas Hanes Trefedigaeth New Haven ym mis Rhagfyr "
    "1878), Internet Archive"),
   ("Governor Theophilus Eaton of New Haven had married Anne, widow of David Yale of the ancient family of Yale of "
    "Denbighshire and daughter of Bishop George Lloyd of Chester, ‘a Welshman’; her Yale sons went with the New Haven "
    "settlers, and Elihu’s father later settled in Boston as a merchant. On 11 June 1718 Yale shipped three bales of goods, "
    "Kneller’s portrait of George I, the royal arms and a large box of books, the whole valued at £800; the goods, listed as "
    "calico, Spanish poplin, muslin, camlet and silk crape, sold in Boston at three times their cost, and the gift brought "
    "in £562 12s, by far the largest from any private person in the college’s first twenty years; he stayed its largest "
    "single donor for a full century. At the Commencement that September the trustees ‘named our college by the name of "
    "Yale College’, and Colonel Tailer ‘represented Governor Yale in a speech, expressing his great satisfaction’. Yale died "
    "on 8 July 1721; his body was carried out of London on 17 July, a journey of near two hundred miles, and buried at "
    "Wrexham on the 22nd, in a plain altar-tomb in line with the north wall of the west tower. Dexter prints the verse on "
    "the tomb and ends by calling him ‘the timely giver who made the fluttering, precarious existence of Yale College a "
    "blessed certainty’.",
    "Roedd y Llywodraethwr Theophilus Eaton o New Haven wedi priodi Anne, gweddw David Yale o hen deulu Yale yn sir Ddinbych "
    "a merch yr Esgob George Lloyd o Gaer, ‘a Welshman’; aeth ei meibion hi gyda gwladfawyr New Haven, ac ymsefydlodd tad "
    "Elihu yn fasnachwr yn Boston yn ddiweddarach. Ar 11 Mehefin 1718 anfonodd Yale dri bwndel o nwyddau, portread Kneller o "
    "Siôr I, arfau’r brenin a bocs mawr o lyfrau, gwerth £800 i gyd; gwerthwyd y nwyddau, calico, poplin Sbaen, mwslin, "
    "camlet a chrêp sidan, yn Boston am dair gwaith eu cost, a chododd y rhodd £562 12s, y swm mwyaf o ddigon gan unrhyw "
    "unigolyn yn ugain mlynedd cyntaf y coleg; ef oedd ei roddwr unigol mwyaf am ganrif gyfan. Yn y Commencement y mis Medi "
    "hwnnw enwodd yr ymddiriedolwyr y coleg yn Yale College, a siaradodd y Cyrnol Tailer ar ran y Llywodraethwr Yale gan "
    "fynegi ei foddhad mawr. Bu Yale farw ar 8 Gorffennaf 1721; cludwyd ei gorff o Lundain ar 17 Gorffennaf, taith o bron i "
    "ddau gan milltir, a’i gladdu yn Wrecsam ar y 22ain, mewn bedd allor plaen yn unol â mur gogleddol y tŵr gorllewinol. Mae "
    "Dexter yn argraffu’r pennill ar y bedd ac yn gorffen trwy ei alw’n rhoddwr amserol a wnaeth fywyd ansicr Coleg Yale yn "
    "sicrwydd bendithiol."),
   "https://archive.org/details/selectionfrommis00dext")

_c("lka-wrexham-civic", ("Wrexham Area Civic Society", "Cymdeithas Ddinesig Ardal Wrecsam"),
   "Elihu Yale – Ancestry",
   ("From the booklet Elihu Yale the Great Welsh American, Wrexham Area Civic Society, on Wrecsam.com",
    "O’r llyfryn Elihu Yale the Great Welsh American, Cymdeithas Ddinesig Ardal Wrecsam, ar Wrecsam.com"),
   ("In the late 15th century the family came to Plâs yn Iâl, and they worshipped in the village of Bryn Eglwys at the "
    "church of St Tysilio, where the Yale chapel was ‘built by Dr Iâl in ye time of Queen Elizabeth of whose privy counsel "
    "he was’; the old house of Plâs yn Iâl has been replaced by an 18th- and 19th-century farmhouse; Elihu lived at Plas "
    "Grono, which was later taken into the Erddig estate; Thomas Yale (1526–1577) was a distinguished ecclesiastical lawyer "
    "and Dean of Arches.",
    "Yn niwedd y 15fed ganrif daeth y teulu i Blas yn Iâl, ac addolent ym mhentref Bryneglwys yn eglwys Sant Tysilio, lle "
    "codwyd capel Yale gan ‘Dr Iâl’ yn amser y Frenhines Elisabeth, yr oedd ar ei chyfrin gyngor; mae ffermdy o’r 18fed a’r "
    "19eg ganrif wedi cymryd lle hen dŷ Plas yn Iâl; bu Elihu’n byw ym Mhlas Grono, a aeth wedyn yn rhan o stad Erddig; "
    "roedd Thomas Yale (1526–1577) yn gyfreithiwr eglwysig o fri ac yn Ddeon yr Arches."),
   "https://www.wrecsam.com/elihu-yale-ancestry/")

_c("lka-dwb-dee", ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"),
   "DEE, JOHN (1527 – 1608), mathematician and astronomer",
   ("John James Jones and Llewelyn Gwyn Chambers, Dictionary of Welsh Biography (1959), National Library of Wales",
    "John James Jones a Llewelyn Gwyn Chambers, Y Bywgraffiadur Cymreig (1959), Llyfrgell Genedlaethol Cymru"),
   ("Son of Rowland Dee and grandson of Bedo Ddu of Nant-y-groes, Pilleth, Radnorshire; Dee drew up a pedigree showing his "
    "descent from Rhodri Mawr; his friends included some of the Herberts, Siôn Dafydd Rhys and Morris Kyffin. Under "
    "further reading the entry lists a genealogical roll in the British Library (Cotton Charter XIV.1) of the descent of "
    "John Dee, showing his kinship with the sovereigns of the House of Tudor. Dee wrote seventy-nine works, most still in "
    "manuscript.",
    "Mab Rowland Dee ac ŵyr Bedo Ddu o Nant-y-groes, Pilale, Sir Faesyfed; lluniodd Dee ach yn dangos ei dras o Rodri Mawr; "
    "ymhlith ei gyfeillion roedd rhai o’r Herbertiaid, Siôn Dafydd Rhys a Morus Cyffin. Dan ddarllen pellach mae’r erthygl "
    "yn nodi rhôl achau yn y Llyfrgell Brydeinig (Siarter Cotton XIV.1) o dras John Dee, yn dangos ei berthynas â "
    "theyrnoedd Tŷ Tudur. Ysgrifennodd Dee saith deg naw o weithiau, y rhan fwyaf mewn llawysgrif o hyd."),
   "https://biography.wales/article/s-DEE0-JOH-1527")

_c("lka-fellsmith", ("Fell Smith, John Dee, 1909", "Fell Smith, John Dee, 1909"),
   "John Dee (1527–1608)",
   ("Charlotte Fell Smith (London: Constable, 1909), Internet Archive (Cornell University Library copy)",
    "Charlotte Fell Smith (Llundain: Constable, 1909), Internet Archive (copi Llyfrgell Prifysgol Cornell)"),
   ("On 15 January 1556 Dee gave Queen Mary ‘a Supplication for the recovery and preservation of ancient writers and "
    "monuments’, warning of the scattering of ‘the treasure of all antiquity and the everlasting seeds of continual "
    "excellency within this your Grace’s realm’, and offering to copy manuscripts in the Vatican, St Mark’s in Venice and "
    "elsewhere: the germ of a national library, nearly fifty years before Bodley; nothing came of it, and he gathered a "
    "library of more than 4,000 volumes ‘always at the disposal of the friends who came often to see him’ (pp. 15–17). In "
    "1576 he wrote the volumes of General and Rare Memorials pertayning to the Perfect Arte of Navigation: the British "
    "Monarchy, finished in August and printed in September 1577, the British Complement, ‘larger in bulk than the English "
    "Bible’, with his ‘paradoxall’ compass of 1557, and Famous and Rich Discoveries; he urged ‘a Petty Navy Royall, of "
    "three score tall ships or more’, ‘hardy sea-soldyers’, a ‘Grand Pilot generall of England’, and a contribution from "
    "every subject of this ‘British Empire’; Hakluyt took the whole into his Principal Navigations of 1589 (pp. 39–44). Dee’s "
    "diary: ‘I told Mr. Daniel Rogers, Mr. Hakluyt of the Middle Temple being by, that Kyng Arthur and King Maty, both of "
    "them, did conquer Gelindia, lately called Friseland’, which Hakluyt noted in his manuscript of Geoffrey of Monmouth "
    "(p. 52). His roll of 1580 has a map of ‘Atlantis’, or America, signed ‘Joannes Dee, Anno 1580’, and on the back the "
    "queen’s title under four heads (p. 56). After Frobisher’s three voyages the queen bade him set out her title to Greenland, Estoteland and Friseland, ‘in twelve vellum skins of parchment … Anno 1578’, and on 3 October 1580 he delivered ‘my two Rolls of the Queene’s Majestie’s title unto herself in the garden at Richmond’ (pp. 54–55). Gilbert first came to Mortlake in November 1577; in 1580 Dee wrote instructions and drew a chart for Charles Jackson and Arthur Pett; in June 1581 ‘Young Mr. Hawkins, who had bin with Sir Francis Drake’ and Hugh Smith, back from the Straits of Magellan, came to him (pp. 51, 56–57). From Manchester he later sent Sir Edward Dyer his treatise on ‘The Queen’s "
    "Title Royal and Sea Sovereignty’ (pp. 274–275).",
    "Ar 15 Ionawr 1556 rhoddodd Dee i’r Frenhines Mari ddeiseb dros adfer a diogelu hen awduron a chofebau, gan rybuddio "
    "rhag gwasgaru ‘trysor yr holl hynafiaeth’ yn ei theyrnas, a chynnig copïo llawysgrifau yn y Fatican, yn Sant Marc yn "
    "Fenis ac mewn mannau eraill: hedyn llyfrgell genedlaethol, bron hanner can mlynedd cyn Bodley; ni ddaeth dim ohono, a "
    "chasglodd lyfrgell o fwy na 4,000 o gyfrolau, a oedd bob amser at wasanaeth y cyfeillion a ddeuai’n aml i’w weld (tt. "
    "15–17). Yn 1576 ysgrifennodd gyfrolau General and Rare Memorials pertayning to the Perfect Arte of Navigation: y "
    "British Monarchy, a orffennwyd ym mis Awst ac a argraffwyd ym mis Medi 1577, y British Complement, yn fwy na’r Beibl "
    "Saesneg, gyda’i gwmpawd ‘paradoxall’ o 1557, a Famous and Rich Discoveries; galwodd am ‘Petty Navy Royall’ o drigain o "
    "longau tal o leiaf, am ‘sea-soldyers’ caled, am ‘Grand Pilot generall’ i Loegr, ac am gyfraniad gan bob deiliad yn yr "
    "‘British Empire’ hon; cymerodd Hakluyt y cyfan i’w Principal Navigations yn 1589 (tt. 39–44). Dyddiadur Dee: dywedodd "
    "wrth Daniel Rogers, a Hakluyt yn bresennol, i’r Brenin Arthur a’r Brenin Maty ill dau oresgyn Gelindia, a elwid "
    "Friseland, a nododd Hakluyt hynny yn ei lawysgrif o Sieffre o Fynwy (t. 52). Mae gan ei rôl o 1580 fap o ‘Atlantis’, "
    "sef America, a’r geiriau ‘Joannes Dee, Anno 1580’, ac ar y cefn hawl y frenhines dan bedwar pen (t. 56). Wedi tair mordaith Frobisher gorchmynnodd y frenhines iddo osod allan ei hawl i’r Ynys Las, Estoteland a Friseland, mewn deuddeg croen memrwn, 1578, ac ar 3 Hydref 1580 rhoddodd ei ddwy rôl iddi yng ngardd Richmond (tt. 54–55). Daeth Gilbert i Mortlake gyntaf ym mis Tachwedd 1577; yn 1580 ysgrifennodd Dee gyfarwyddiadau a lluniodd siart i Charles Jackson ac Arthur Pett; ym mis Mehefin 1581 daeth yr Hawkins ifanc, a fu gyda Drake, a Hugh Smith, o Gulfor Magellan, ato (tt. 51, 56–57). O Fanceinion "
    "anfonodd wedyn at Syr Edward Dyer ei draethawd ar ‘The Queen’s Title Royal and Sea Sovereignty’ (tt. 274–275)."),
   "https://archive.org/details/cu31924028928327")

_c("lka-dwb-recorde", ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"),
   "RECORDE, ROBERT (c. 1512 – 1558), mathematician and physician",
   ("Gordon Roberts (2016), with the earlier entry by James Frederick Rees (1959), Dictionary of Welsh Biography, "
    "National Library of Wales",
    "Gordon Roberts (2016), gyda’r erthygl gynharach gan James Frederick Rees (1959), Y Bywgraffiadur Cymreig, Llyfrgell "
    "Genedlaethol Cymru"),
   ("His grandfather Roger Recorde founded a merchant business in Tenby. Late in 1548 the government gave Recorde charge of the Pentyrch iron works near Cardiff; in January 1549 he was made "
    "comptroller of the Durham House mint in the Strand, and soon after of the Bristol mint, where he became under "
    "treasurer; he wrote The Castle of Knowledge, printed in 1556, for the navigators of the Company of Merchant "
    "Adventurers to New Lands (later the Muscovy Company), who sought a north-east passage to China; in May 1551 he was "
    "made surveyor of the Mines and Monies in Ireland and inspector-general of the Dublin mint, overseeing the German "
    "mining captain Joachim Gundelfinger of Augsburg at the silver mines of Clonmines, County Wexford; his last book, The "
    "Whetstone of Witte, brought in the sign =. The Grounde of Artes (1543), a dialogue between a master and a scholar, was printed by Reyner Wolfe. The 1959 entry says his family seems to have lived in the Maudlins, a "
    "medieval foundation for lepers just outside the walls of Tenby, that his mother Rose was a daughter of Thomas Jones of "
    "Machynlleth, and that he was the pioneer of mathematical writing in England, the first to write on arithmetic, "
    "algebra and geometry; he died in 1558.",
    "Sefydlodd ei daid Roger Recorde fusnes masnach yn Ninbych-y-pysgod. Yn niwedd 1548 rhoddodd y llywodraeth ofal gwaith haearn Pentyrch ger Caerdydd i Recorde; ym mis Ionawr 1549 fe’i "
    "gwnaed yn rheolwr bathdy Durham House yn y Strand, ac yn fuan wedyn bathdy Bryste, lle daeth yn is-drysorydd; "
    "ysgrifennodd The Castle of Knowledge, a argraffwyd yn 1556, i forwyr Cwmni’r Anturiaethwyr Masnach i Diroedd Newydd "
    "(Cwmni Muscovy wedyn), a geisiai fordaith y gogledd-ddwyrain i Tsieina; ym mis Mai 1551 fe’i gwnaed yn arolygwr "
    "Mwynfeydd ac Arian Iwerddon ac yn arolygwr cyffredinol bathdy Dulyn, gan oruchwylio’r capten mwyngloddio Almaenig "
    "Joachim Gundelfinger o Augsburg ym mwynfeydd arian Clonmines, Swydd Wexford; ei lyfr olaf, The Whetstone of Witte, a "
    "gyflwynodd yr arwydd =. Argraffwyd The Grounde of Artes (1543), deialog rhwng meistr a disgybl, gan Reyner Wolfe. Dywed erthygl 1959 i’w deulu fyw, mae’n debyg, yn y Maudlins, sefydliad canoloesol i "
    "wahangleifion ychydig y tu allan i furiau Dinbych-y-pysgod, mai merch Thomas Jones o Fachynlleth oedd ei fam Rose, ac "
    "mai ef oedd arloeswr ysgrifennu mathemategol yn Lloegr, y cyntaf i ysgrifennu ar rifyddeg, algebra a geometreg; bu "
    "farw yn 1558."),
   "https://biography.wales/article/s11-RECO-ROB-1558")

_c("lka-mactutor-recorde", ("MacTutor, St Andrews", "MacTutor, St Andrews"), "Robert Recorde: biography",
   ("J. J. O’Connor and E. F. Robertson, MacTutor History of Mathematics, School of Mathematics and Statistics, "
    "University of St Andrews",
    "J. J. O’Connor ac E. F. Robertson, MacTutor History of Mathematics, Ysgol Mathemateg ac Ystadegau, Prifysgol St "
    "Andrews"),
   ("Recorde wrote all his books in English, in clear and simple words, as a complete course meant for everyone, not only "
    "those who could read Latin or Greek, developing ideas step by step and reading his authorities critically. The Grounde "
    "of Artes (1543), ‘teaching the perfect work and practice of Arithmeticke’, had editions in 1549 and 1550 and an "
    "enlarged version in 1552 that took in fractions and ‘false position’. The Pathwaie to Knowledge (1551) is the only one "
    "of his books not written as a dialogue; it explains why the theorems are true. The Castle of Knowledge (1556) "
    "introduces Ptolemy’s astronomy, names Ptolemy, Proclus, Sacrobosco and Oronce Fine as authors he read, corrects textual errors in them, and speaks of Copernicus as ‘a man of great "
    "learning, of much experience, and of wonderful diligence in observation’. The title of The Whetstone of Witte (1557) "
    "is a pun on cos, Latin for a whetstone, and the ‘cossike’ art of algebra; the book was dedicated to the Muscovy "
    "Company, an association of merchant adventurers founded by Sebastian Cabot in 1555 with the monopoly of Anglo-Russian trade and the aim of finding the North-East Passage, which Recorde seems to have advised on navigation; it covered roots, equations and surds and used the sum and product of the roots of a quadratic; B. Hughes argues that Scheubel’s Algebrae compendiosa (Paris, 1551), not Stifel, was its main source. The sign = was not at once popular: || was used by some, and ae or oe, from aequalis, widely into the 1700s. In Ireland "
    "he brought in the silver crown of five shillings, the first English coin dated in Arabic numerals. The Pathwaie to Knowledge is considered by some an abridged version of Euclid’s Elements. Recorde virtually "
    "established the English school of mathematics and first brought algebra into England.",
    "Ysgrifennodd Recorde ei holl lyfrau yn Saesneg, mewn geiriau clir a syml, yn gwrs cyflawn i bawb, nid yn unig i’r rhai "
    "a fedrai ddarllen Lladin neu Roeg, gan ddatblygu syniadau gam wrth gam a darllen ei awdurdodau’n feirniadol. Cafodd The "
    "Grounde of Artes (1543), a ddysgai ymarfer rhifyddeg, argraffiadau yn 1549 a 1550 a fersiwn helaethach yn 1552 a oedd yn "
    "cynnwys ffracsiynau a ‘false position’. The Pathwaie to Knowledge (1551) yw’r unig un o’i lyfrau nad yw’n ddeialog; "
    "mae’n egluro pam y mae’r theoremau’n wir. Mae The Castle of Knowledge (1556) yn cyflwyno seryddiaeth Ptolemy, yn enwi Ptolemy, Proclus, Sacrobosco ac Oronce Fine, yn cywiro "
    "gwallau yn eu testunau, ac yn sôn am Copernicus fel gŵr o ddysg fawr a diwydrwydd rhyfeddol wrth sylwi. Mae teitl "
    "The Whetstone of Witte (1557) yn chwarae ar cos, Lladin am hogfaen, a chelfyddyd ‘cossike’ algebra; cyflwynwyd y llyfr "
    "i Gwmni Muscovy, cymdeithas o anturiaethwyr masnach a sefydlwyd gan Sebastian Cabot yn 1555, a chanddi’r unig hawl i fasnach rhwng Lloegr a Rwsia a’r nod o ganfod Bwlch y Gogledd-ddwyrain, ac a gynghorwyd ar fordwyo gan Recorde mae’n debyg; roedd y llyfr yn trafod gwreiddiau, hafaliadau a syrdiau ac yn defnyddio swm a lluoswm gwreiddiau hafaliad "
    "cwadratig; dadleua B. Hughes mai Algebrae compendiosa Scheubel (Paris, 1551), nid Stifel, oedd ei brif ffynhonnell. Nid oedd yr arwydd = yn boblogaidd ar unwaith: defnyddiai rhai ||, a defnyddiwyd ae neu oe, o aequalis, yn eang hyd y 1700au. Yn Iwerddon cyflwynodd y goron arian o bum swllt, y darn arian Seisnig cyntaf â’i ddyddiad mewn rhifolion "
    "Arabaidd. Ystyria rhai The Pathwaie to Knowledge yn fersiwn talfyredig o Elfennau Euclid. Recorde, i bob pwrpas, a sefydlodd ysgol fathemateg Lloegr, a’r cyntaf i ddwyn algebra i Loegr."),
   "https://mathshistory.st-andrews.ac.uk/Biographies/Recorde/")

_c("lka-mactutor-quotes", ("MacTutor, St Andrews", "MacTutor, St Andrews"), "Quotations by Robert Recorde",
   ("MacTutor History of Mathematics, University of St Andrews",
    "MacTutor History of Mathematics, Prifysgol St Andrews"),
   ("From The Whetstone of Witte: ‘Exercise is the beste instrument in learnyng’; and the passage on the equals sign, "
    "‘To avoide the tediouse repetition of these woordes: is equalle to: …’, with ‘gemowe’ glossed as twin. Also his verse "
    "on the uses of number: ‘Wherefore in all great works are Clerks so much desired? … Because that by number such things "
    "they find, which else would farre excell mans minde.’",
    "O The Whetstone of Witte: ‘Exercise is the beste instrument in learnyng’ (ymarfer yw’r offeryn gorau wrth ddysgu); a’r "
    "darn ar yr arwydd hafal, ‘To avoide the tediouse repetition of these woordes: is equalle to: …’, gydag esboniad mai "
    "efell yw ystyr ‘gemowe’. Hefyd ei bennill ar ddefnyddiau rhif: pam y mae cymaint o alw am glercod ym mhob gwaith mawr? "
    "Am mai trwy rif y canfyddant bethau a fyddai fel arall y tu hwnt i feddwl dyn."),
   "https://mathshistory.st-andrews.ac.uk/Biographies/Recorde/quotations/")

_c("lka-miller-op", ("MacTutor, Earliest Uses of Symbols", "MacTutor, Earliest Uses of Symbols"),
   "Earliest Uses of Symbols of Operation",
   ("Jeff Miller, Earliest Uses of Various Mathematical Symbols, on MacTutor History of Mathematics, University of St "
    "Andrews",
    "Jeff Miller, Earliest Uses of Various Mathematical Symbols, ar MacTutor History of Mathematics, Prifysgol St Andrews"),
   ("Johannes Widmann and Henricus Grammateus used + and − in German books of 1489 and 1518; the signs came into general "
    "use in England only after Robert Recorde used them in The Whetstone of Witte in 1557, where he wrote: ‘There be other "
    "2 signes in often use of which the first is made thus + and betokeneth more: the other is thus made - and betokeneth "
    "lesse.’",
    "Defnyddiodd Johannes Widmann a Henricus Grammateus + a − mewn llyfrau Almaeneg yn 1489 a 1518; daeth yr arwyddion yn "
    "gyffredin yn Lloegr dim ond wedi i Robert Recorde eu defnyddio yn The Whetstone of Witte yn 1557, lle ysgrifennodd fod "
    "dau arwydd arall yn aml ar waith, + sy’n golygu mwy, a - sy’n golygu llai."),
   "https://mathshistory.st-andrews.ac.uk/Miller/mathsym/operation/")

_c("lka-miller-rel", ("MacTutor, Earliest Uses of Symbols", "MacTutor, Earliest Uses of Symbols"),
   "Earliest Uses of Symbols of Relation",
   ("Jeff Miller, Earliest Uses of Various Mathematical Symbols, on MacTutor History of Mathematics, University of St "
    "Andrews",
    "Jeff Miller, Earliest Uses of Various Mathematical Symbols, ar MacTutor History of Mathematics, Prifysgol St Andrews"),
   ("Before the equals sign, printed books wrote equality as a word, such as aequales or gleich. The sign was first used by "
    "Robert Recorde in The Whetstone of Witte in 1557: ‘I will sette as I doe often in woorke use, a paire of parralles, or "
    "Gemowe lines of one lengthe, thus: ==, bicause noe 2, thynges, can be moare equalle.’ He drew it longer than today’s "
    "sign. It did not appear in print again until 1618, in an appendix very probably by William Oughtred, and came back in "
    "1631 in the books of Thomas Harriot and Oughtred.",
    "Cyn yr arwydd hafal, ysgrifennai llyfrau printiedig gydraddoldeb fel gair, megis aequales neu gleich. Robert Recorde a "
    "ddefnyddiodd yr arwydd gyntaf, yn The Whetstone of Witte yn 1557, gan osod pâr o linellau cyfochrog, ‘Gemowe lines of "
    "one lengthe’, am na all dim dau beth fod yn fwy cyfartal. Fe’i lluniodd yn hwy na’r arwydd heddiw. Nid ymddangosodd mewn "
    "print eto hyd 1618, mewn atodiad gan William Oughtred yn ôl pob tebyg, a daeth yn ôl yn 1631 yn llyfrau Thomas Harriot "
    "ac Oughtred."),
   "https://mathshistory.st-andrews.ac.uk/Miller/mathsym/relation/")

_c("lka-nct-tenby", ("National Churches Trust", "National Churches Trust"), "Tenby St Mary",
   ("National Churches Trust, Explore Churches", "National Churches Trust, Explore Churches"),
   ("St Mary’s dates from the 15th century, though there was an earlier church on the site and the base of the tower is "
    "13th century; the south chapel, also 15th century, is dedicated to St Thomas, and here is a memorial to the "
    "mathematician Robert Recorde, famous for inventing the equals sign; in the same chapel are an old curfew bell and the "
    "church’s original font.",
    "Mae eglwys y Santes Fair yn dyddio o’r 15fed ganrif, er bod eglwys gynharach ar y safle a bod gwaelod y tŵr o’r 13eg "
    "ganrif; mae’r capel deheuol, hefyd o’r 15fed ganrif, wedi’i gysegru i Sant Tomos, ac yno mae cofeb i’r mathemategydd "
    "Robert Recorde, sy’n enwog am ddyfeisio’r arwydd hafal; yn yr un capel mae hen gloch hwyrol a bedyddfaen gwreiddiol yr "
    "eglwys."),
   "https://www.nationalchurchestrust.org/church/st-mary-tenby")

_c("lka-hazard", ("Hazard, Annals of Pennsylvania, 1850", "Hazard, Annals of Pennsylvania, 1850"),
   "Annals of Pennsylvania, from the Discovery of the Delaware, 1609–1682, pp. 499–500",
   ("Samuel Hazard (Philadelphia: Hazard and Mitchell, 1850), Internet Archive",
    "Samuel Hazard (Philadelphia: Hazard and Mitchell, 1850), Internet Archive"),
   ("Prints the charter of Pennsylvania, given at Westminster on the 4th day of March 1681, and Penn’s letter ‘To Robert "
    "Turner. 5th of 1st mo. 1681’, dated the next day, which ‘contains a history of the name given to the province’: ‘I "
    "chose New Wales, being, as this, a pretty hilly country, but Penn being Welsh for a head, as Penmanmoire, in Wales, "
    "and Penrith, in Cumberland, and Penn, in Buckinghamshire, the highest land in England, called this Pennsylvania, "
    "which is, the high or head woodlands; for I proposed, when the secretary, a Welshman, refused to have it called New "
    "Wales, Sylvania, and they added Penn to it’; the king would give it that name in honour of Penn’s father, nor could "
    "twenty guineas move the under-secretaries to vary it; Penn hoped God would ‘bless and make it the seed of a nation’. "
    "Hazard took the letter from the Register of Pennsylvania, vol. i, p. 297, and the Memoirs of the Historical Society "
    "of Pennsylvania.",
    "Mae’n argraffu siarter Pennsylvania, a roddwyd yn Westminster ar 4 Mawrth 1681, a llythyr Penn at Robert Turner, "
    "‘5th of 1st mo. 1681’, drannoeth, sy’n adrodd hanes enw’r dalaith: dewisodd Penn New Wales, Cymru Newydd, gwlad go "
    "fryniog fel Cymru, ond am fod ‘pen’ yn Gymraeg am ben, fel ym Mhenmaen-mawr, Penrith a Penn yn swydd Buckingham, galwyd "
    "hi’n Pennsylvania, y coedwigoedd uchel; pan wrthododd yr ysgrifennydd, Cymro, ei galw’n New Wales, cynigiodd Penn "
    "Sylvania, ac ychwanegwyd Penn ati; mynnai’r brenin roi’r enw er anrhydedd i dad Penn, ac ni allai ugain gini symud yr "
    "is-ysgrifenyddion i’w newid; gobeithiai Penn y byddai Duw yn ei bendithio a’i gwneud yn hedyn cenedl. Cymerodd Hazard y "
    "llythyr o’r Register of Pennsylvania, cyf. i, t. 297, ac o Memoirs Cymdeithas Hanes Pennsylvania."),
   "https://archive.org/details/annalspennsylvan00haza")

_LLOYD_IAL = "f14a-lloyd2-ial1086"   # J. E. Lloyd, A History of Wales: the commote of Iâl (five_b14a.py)

# ---------------------------------------------------------------- Elihu Yale
ADD["person:elihu-yale"] = dict(
    en=[
        "## The Land of Iâl",
        "The name that is now spoken in every land began on a high, quiet stretch of north-east Wales. Iâl was one of the "
        "old commotes of the kingdom of Powys, and it had been fought over even before the Domesday Book was written; by "
        "1086, the historian J. E. Lloyd tells us, it had been taken and handed to the Norman Earl Hugh.[[cite:" + _LLOYD_IAL + "]] "
        "In this upland, near the village of Llandegla, stood Plas yn Iâl, ‘the hall in Iâl’. The family that lived there "
        "came down from Osbwrn Wyddel of Cors-y-gedol in Meirionnydd, and the house came to them when Osbwrn’s "
        "great-great-grandson Elise married the heiress of Allt Llwyn Dragon, the old name of the place.[[cite:lka-dwb-yale]]",
        "The family worshipped in the next village, at the church of St Tysilio in Bryneglwys, where their own chapel was "
        "remembered as ‘built by Dr Iâl in ye time of Queen Elizabeth of whose privy counsel he was’. Iâl is simply the "
        "Cymraeg spelling of the name the English wrote as Yale. The old house itself has gone, and a farmhouse of the "
        "eighteenth and nineteenth centuries stands in its place.[[cite:lka-wrexham-civic]]",
        "## Lawyers and Churchmen of the Family",
        "Long before Elihu, the Yales had made their mark. Thomas Yale, born about 1526, became a fellow of Queens’ College, "
        "Cambridge, and a doctor of laws. Archbishop Matthew Parker made him his chancellor and vicar-general and used him as "
        "his right-hand man. He was chancellor of the diocese of Bangor, Dean of Arches from 1567 to 1573, and when "
        "Archbishop Grindal was suspended, it was Thomas Yale who ran the whole province of Canterbury until his last illness "
        "in November 1577.[[cite:lka-dwb-yale,lka-wrexham-civic]]",
        "His nephew David Yale was rector of Llandegla itself from 1564 to 1573, later a doctor of laws and, from 1587, "
        "chancellor of the diocese of Chester. In 1598 he bought land from the Erddig family near Wrexham and kept Plas Grono "
        "as the family’s home, as it remained until 1721.[[cite:lka-dwb-yale]] So the Yales came down from the hills of Iâl "
        "to the edge of Wrexham, and it was to Plas Grono that Elihu would one day come home.",
        "## A Grandmother Who Crossed the Sea",
        "The road from Wales to New Haven ran through one remarkable woman. Anne Yale, widow of Thomas Yale of the old "
        "Denbighshire family, was a daughter of George Lloyd, Bishop of Chester, whom the historian Franklin Dexter called "
        "‘a Welshman’. As her second husband she married the London merchant Theophilus Eaton, who led a company of settlers "
        "across the Atlantic and became governor of New Haven. Her Yale sons went with them, and the name of the "
        "young David Yale stands near the top of the first list of New Haven landholders in 1640. That David later moved to "
        "Boston as a merchant, and it was there that his son Elihu was born.[[cite:lka-dexter,lka-dwb-yale]]",
        "When the old man in London sent his gift to New Haven, then, he was giving to the very town his grandmother and her "
        "husband had helped to found.",
        "## The Ship to Boston",
        "The gift itself left London on 11 June 1718. In a ship bound for Boston went three bales or trunks of valuable "
        "goods, to be sold for the college; with them went the full-length portrait of King George I by Sir Godfrey Kneller, "
        "a carved escutcheon of the royal arms and a large box of books, the whole valued at £800. An invoice of part of the "
        "goods still survives: pieces of calico, worsted stuff, Spanish poplin, plain muslin, camlet and black and white silk "
        "crape. Valued at £130 at cost, they sold in Boston for three times as much, and in all the gift brought the college "
        "£562 12s in hard money.[[cite:lka-dexter]]",
        "It came at the moment of greatest need. The college had just moved to New Haven and was raising its first building, "
        "which is said to have cost nearly £1,000, while a rival college was being run at Wethersfield. Dexter judged that "
        "without this help the trustees could hardly have finished their new building, and that it was by far the largest sum "
        "the college had received from any private person in its first twenty years. For a full century afterwards Elihu "
        "Yale remained the greatest single giver to its funds.[[cite:lka-dexter]]",
        "!! buil-erddig",
        "## The Commencement of 1718",
        "The news of the gift reached New Haven a few days before the Commencement, the great day of the college year, and "
        "that September morning was long remembered. Tutor Johnson, who was there, wrote that the college was ‘favored and honored’ "
        "with the presence of Governor Saltonstall and his lady, Colonel Tailer of Boston, the Lieutenant Governor and the "
        "whole Superior Court. Meeting in the new building, the trustees solemnly ‘named our college by the name of Yale "
        "College’, and Colonel Tailer, who had come all the way from Boston for the day, ‘represented Governor Yale in a "
        "speech, expressing his great satisfaction’.[[cite:lka-dexter]]",
        "At the public exercises in the church there followed a friendly contest of Latin compliments to the absent giver, "
        "from a student of the graduating class, from one of the trustees and, most elegantly of all, from Governor "
        "Saltonstall himself.[[cite:lka-dexter]] Across the ocean, the man from the family of Plas yn Iâl had become "
        "the patron of a college in the New World.",
        "## The Journey Home to Wrexham",
        "Elihu Yale died at his house in Queen Square, London, on 8 July 1721. A London paper that week called him ‘a "
        "gentleman eminently known for his extensive charity’. On 17 July his body was carried out of the city, and after a "
        "journey of nearly two hundred miles it was laid to rest at Wrexham on Saturday the 22nd.[[cite:lka-dexter]]",
        "His tomb is a plain altar-tomb in the churchyard of St Giles, standing in line with the north wall of the great west "
        "tower, the church Dexter called ‘one of the seven wonders of Wales’. The famous verse is cut on its north side, and "
        "it ends with a gentle lesson for every passer-by: ‘You that survive and read this tale take care / For this most "
        "certain exit to prepare, / Where blest in peace the actions of the just / Smell sweet and blossom in the silent "
        "dust.’ In Dexter’s day the church still kept a large picture that he had given it.[[cite:lka-dexter,lka-dwb-yale]]",
        "Plas Grono passed back to the Erddig estate in 1728, and the house was pulled down in 1876.[[cite:lka-dwb-yale]] But "
        "the name of Iâl did not fade. Dexter closed his own account of Yale by calling him ‘the timely giver who made the "
        "fluttering, precarious existence of Yale College a blessed certainty’.[[cite:lka-dexter]] Every student who walks "
        "through New Haven today carries, without knowing it, the name of a hillside commote above Llandegla.",
    ],
    cy=[
        "## Gwlad Iâl",
        "Dechreuodd yr enw a glywir heddiw ym mhob gwlad ar ddarn uchel, tawel o ogledd-ddwyrain Cymru. Roedd Iâl yn un o hen "
        "gymydau teyrnas Powys, a buwyd yn ymladd drosto hyd yn oed cyn ysgrifennu Llyfr Domesday; erbyn 1086, medd yr "
        "hanesydd J. E. Lloyd, roedd wedi’i gipio a’i roi i’r Iarll Hugh, y Norman.[[cite:" + _LLOYD_IAL + "]] Yn yr ucheldir "
        "hwn, ger pentref Llandegla, safai Plas yn Iâl. Disgynnai’r teulu a drigai yno o Osbwrn Wyddel o Gors-y-gedol ym "
        "Meirionnydd, a daeth y tŷ iddynt pan briododd Elise, gor-or-ŵyr Osbwrn, aeres Allt Llwyn Dragon, hen enw’r "
        "lle.[[cite:lka-dwb-yale]]",
        "Addolai’r teulu yn y pentref nesaf, yn eglwys Sant Tysilio ym Mryneglwys, lle cofid i’w capel eu hunain gael ei godi "
        "gan ‘Dr Iâl’ yn amser y Frenhines Elisabeth, yr oedd ar ei chyfrin gyngor. Iâl yn syml yw’r ffurf Gymraeg ar yr enw a "
        "ysgrifennai’r Saeson fel Yale. Mae’r hen dŷ ei hun wedi mynd, a ffermdy o’r ddeunawfed a’r bedwaredd ganrif ar "
        "bymtheg yn sefyll yn ei le.[[cite:lka-wrexham-civic]]",
        "## Cyfreithwyr a Gwŷr Eglwysig y Teulu",
        "Ymhell cyn Elihu, roedd teulu Iâl wedi gadael eu hôl. Daeth Thomas Yale, a aned tua 1526, yn gymrawd yng Ngholeg y "
        "Frenhines, Caergrawnt, ac yn ddoethur yn y gyfraith. Gwnaeth yr Archesgob Matthew Parker ef yn ganghellor ac yn ficer "
        "cyffredinol iddo, a’i ddefnyddio fel ei ddeheulaw. Bu’n ganghellor esgobaeth Bangor ac yn Ddeon yr Arches o 1567 hyd "
        "1573, a phan ataliwyd yr Archesgob Grindal, Thomas Yale a reolodd holl dalaith Caergaint hyd ei salwch olaf ym mis "
        "Tachwedd 1577.[[cite:lka-dwb-yale,lka-wrexham-civic]]",
        "Bu ei nai David Yale yn rheithor Llandegla ei hun o 1564 hyd 1573, wedyn yn ddoethur yn y gyfraith ac, o 1587, yn "
        "ganghellor esgobaeth Caer. Yn 1598 prynodd dir gan deulu Erddig ger Wrecsam a chadw Plas Grono yn gartref i’r teulu, "
        "fel y bu hyd 1721.[[cite:lka-dwb-yale]] Felly daeth teulu Iâl i lawr o fryniau Iâl i gyrion Wrecsam, ac i Blas Grono "
        "y byddai Elihu yn dod adref ryw ddydd.",
        "## Nain a Groesodd y Môr",
        "Rhedai’r ffordd o Gymru i New Haven trwy un wraig ryfeddol. Roedd Anne Yale, gweddw Thomas Yale o’r hen deulu o sir "
        "Ddinbych, yn ferch i George Lloyd, Esgob Caer, a alwyd yn Gymro gan yr hanesydd Franklin Dexter. Yn ail ŵr priododd y "
        "masnachwr o Lundain Theophilus Eaton, a arweiniodd gwmni o wladfawyr dros yr Iwerydd ac a ddaeth yn llywodraethwr "
        "New Haven. Aeth ei meibion o deulu Iâl gyda hwy, ac mae enw’r David Yale ifanc yn agos at frig y rhestr gyntaf "
        "o dirfeddianwyr New Haven yn 1640. Symudodd y David hwnnw wedyn i Boston yn fasnachwr, ac yno y ganed ei fab "
        "Elihu.[[cite:lka-dexter,lka-dwb-yale]]",
        "Pan anfonodd yr hen ŵr yn Llundain ei rodd i New Haven, felly, roedd yn rhoi i’r union dref y bu ei nain a’i gŵr yn "
        "helpu i’w sefydlu.",
        "## Y Llong i Boston",
        "Gadawodd y rhodd ei hun Lundain ar 11 Mehefin 1718. Mewn llong i Boston aeth tri bwndel neu gist o nwyddau "
        "gwerthfawr, i’w gwerthu er budd y coleg; gyda hwy aeth portread llawn-hyd o’r Brenin Siôr I gan Syr Godfrey Kneller, "
        "tarian gerfiedig o arfau’r brenin a bocs mawr o lyfrau, gwerth £800 i gyd. Mae anfoneb am ran o’r nwyddau wedi "
        "goroesi: darnau o galico, brethyn gwlân, poplin Sbaen, mwslin plaen, camlet a chrêp sidan du a gwyn. Eu gwerth oedd "
        "£130 am eu cost, ond gwerthwyd hwy yn Boston am dair gwaith hynny, ac i gyd cododd y rhodd £562 12s mewn arian parod i’r "
        "coleg.[[cite:lka-dexter]]",
        "Daeth ar awr yr angen mwyaf. Roedd y coleg newydd symud i New Haven ac yn codi ei adeilad cyntaf, a gostiodd, meddir, "
        "bron £1,000, tra oedd coleg cystadleuol yn cael ei gynnal yn Wethersfield. Barnodd Dexter na allai’r ymddiriedolwyr "
        "fod wedi gorffen eu hadeilad newydd heb y cymorth hwn, ac mai dyma’r swm mwyaf o ddigon a gafodd y coleg gan unrhyw "
        "unigolyn yn ei ugain mlynedd cyntaf. Am ganrif gyfan wedyn Elihu Yale oedd y rhoddwr unigol mwyaf i’w "
        "gronfeydd.[[cite:lka-dexter]]",
        "!! buil-erddig",
        "## Commencement 1718",
        "Cyrhaeddodd y newyddion am y rhodd New Haven ychydig ddyddiau cyn y Commencement, diwrnod mawr y flwyddyn golegol, a "
        "chofiwyd y bore hwnnw ym mis Medi yn hir. Ysgrifennodd y Tiwtor Johnson, a oedd yno, fod y coleg wedi’i anrhydeddu gan "
        "bresenoldeb y Llywodraethwr Saltonstall a’i wraig, y Cyrnol Tailer o Boston, yr Is-lywodraethwr a’r holl Lys Uwch. Gan "
        "gyfarfod yn yr adeilad newydd, enwodd yr ymddiriedolwyr y coleg yn ddifrifol yn ‘Yale College’, a siaradodd y Cyrnol "
        "Tailer, a ddaethai’r holl ffordd o Boston at y dydd, ar ran y Llywodraethwr Yale, gan fynegi ei foddhad "
        "mawr.[[cite:lka-dexter]]",
        "Yn y gwasanaeth cyhoeddus yn yr eglwys bu ymryson cyfeillgar o glod Lladin i’r rhoddwr absennol, gan fyfyriwr o’r "
        "dosbarth a raddiai, gan un o’r ymddiriedolwyr ac, yn fwyaf cain o’r cyfan, gan y Llywodraethwr Saltonstall "
        "ei hun.[[cite:lka-dexter]] Dros y cefnfor, roedd y gŵr o deulu Plas yn Iâl wedi dod yn noddwr coleg "
        "yn y Byd Newydd.",
        "## Y Daith Adref i Wrecsam",
        "Bu farw Elihu Yale yn ei dŷ yn Queen Square, Llundain, ar 8 Gorffennaf 1721. Galwodd papur o Lundain yr wythnos "
        "honno ef yn ŵr bonheddig a oedd yn adnabyddus am ei elusengarwch helaeth. Ar 17 Gorffennaf cludwyd ei gorff o’r "
        "ddinas, ac wedi taith o bron i ddau gan milltir rhoddwyd ef i orffwys yn Wrecsam ddydd Sadwrn y 22ain.[[cite:lka-dexter]]",
        "Bedd allor plaen yw ei feddrod ym mynwent San Silyn, yn sefyll yn unol â mur gogleddol y tŵr gorllewinol mawr, yr "
        "eglwys a alwodd Dexter yn un o saith rhyfeddod Cymru. Mae’r pennill enwog wedi’i dorri ar ei ochr ogleddol, ac mae’n "
        "gorffen â gwers dyner i bob un a â heibio: chwi sy’n aros ac yn darllen yr hanes hwn, gofalwch baratoi at yr ymadawiad "
        "sicr hwn, lle mae gweithredoedd y cyfiawn, wedi’u bendithio mewn hedd, yn arogli’n bêr ac yn blodeuo yn y llwch "
        "distaw. Yn nyddiau Dexter roedd yr eglwys yn dal i gadw llun mawr a roddodd iddi.[[cite:lka-dexter,lka-dwb-yale]]",
        "Aeth Plas Grono yn ôl i stad Erddig yn 1728, a thynnwyd y tŷ i lawr yn 1876.[[cite:lka-dwb-yale]] Ond ni phylodd enw "
        "Iâl. Caeodd Dexter ei hanes ei hun am Yale trwy ei alw’n rhoddwr amserol a wnaeth fywyd simsan ac ansicr Coleg Yale yn "
        "sicrwydd bendithiol.[[cite:lka-dexter]] Mae pob myfyriwr sy’n cerdded trwy New Haven heddiw yn cario, heb wybod, enw "
        "cwmwd ar y bryniau uwchben Llandegla.",
    ],
)

# ---------------------------------------------------------------- John Dee
ADD["person:john-dee"] = dict(
    en=[
        "## A Library for the Whole Nation",
        "Dee’s great library at Mortlake began with a dream far larger than one house. On 15 January 1556, still a young man, "
        "he laid before Queen Mary ‘a Supplication for the recovery and preservation of ancient writers and monuments’. He "
        "had seen the monasteries closed and their books scattered, some burned and some buried, and he warned the queen that "
        "‘the treasure of all antiquity and the everlasting seeds of continual excellency within this your Grace’s realm’ were "
        "being lost.[[cite:lka-fellsmith]]",
        "His plan was bold and generous. A commission should find out where the precious manuscripts lay; each should be "
        "borrowed and copied, and the original given back if its owner wished; and Dee himself offered to have copies made of "
        "the famous books in the Vatican at Rome, in St Mark’s at Venice and in the great libraries of Bologna, Florence and "
        "Vienna, asking only for the cost of the copying and carriage. His biographer Charlotte Fell Smith saw in it the seed "
        "of a national library, put forward nearly fifty years before Thomas Bodley opened his library at Oxford.[[cite:lka-fellsmith]]",
        "Nothing came of the plan, and so Dee built the library himself. It grew to more than 4,000 volumes, and its doors "
        "were open: the books were ‘always at the disposal of the friends who came often to see him’.[[cite:lka-fellsmith]]",
        "## The Memorials of Navigation",
        "In 1576 Dee set down his vision for the sea in a run of books under one title, General and Rare Memorials pertayning "
        "to the Perfect Arte of Navigation. The first, The British Monarchy, was finished in August and printed in September "
        "1577. The second, The British Complement, was ‘larger in bulk than the English Bible’ and too costly to print, "
        "because of all its tables and figures; much of it explained the ‘paradoxall’ compass that Dee had invented in 1557. "
        "The fourth, Famous and Rich Discoveries, was a work of great historical research, written, as he said, ‘for British "
        "Honour and Wealth’.[[cite:lka-fellsmith]]",
        "In the printed book Dee asked for ‘a Petty Navy Royall, of three score tall ships or more, but in no case fewer’, to "
        "guard the merchants, sound the channels and harbours and chart the coasts. Thousands of men would become ‘hardy "
        "sea-soldyers’, and he called for a ‘Grand Pilot generall of England’, foreshadowing the work of the Trinity House."
        " He told of the Saxon King Edgar sailing round the island every summer with his fleet, and he asked every "
        "subject of this ‘British Empire’ to give a small share of his rents towards the cost.[[cite:lka-fellsmith]]",
        "Dee wanted Britain to be strong at sea, but he wanted her to be just as well: ‘we must keep our own hands and hearts "
        "from doing or intending injury to any foreigner on sea or land’. Richard Hakluyt took the whole of this into his "
        "Principal Navigations of 1589, the great book of the English voyages, with due thanks to Dee.[[cite:lka-fellsmith]]",
        "## Seamen at Mortlake",
        "The book brought the great sailors of the age to his door. Dee was the friend of the Gilberts, of Davis, "
        "Hawkins and Frobisher, and two months after the Memorials came out his diary noted, in November 1577: ‘Sir Umfrey "
        "Gilbert cam to me at Mortlake.’ In 1580 he wrote the instructions and drew a chart for Charles Jackson and Arthur "
        "Pett, two captains setting out by the north-east for Cathay, and in June 1581 ‘Young Mr. Hawkins, who had bin with "
        "Sir Francis Drake, came to me to Mortlake’, with Hugh Smith, newly home from the Straits of Magellan.[[cite:lka-fellsmith]] "
        "The quiet house by the Thames had become a meeting place of the men who were opening the oceans.",
        "## King Arthur and the Northern Seas",
        "For Dee the history of the Britons was a map of the sea. In his diary he wrote down a talk at which the young "
        "Hakluyt was present: ‘I told Mr. Daniel Rogers, Mr. Hakluyt of the Middle Temple being by, that Kyng Arthur and King "
        "Maty, both of them, did conquer Gelindia, lately called Friseland.’ Hakluyt, who had no printed copy, wrote the note "
        "at once into his manuscript of Geoffrey of Monmouth.[[cite:lka-fellsmith]] In Dee’s own words, then, the northern "
        "lands of the Atlantic had first been won by a British king.",
        "The queen herself turned to him. After Frobisher’s three voyages in search of the North-West Passage, she sent for "
        "Dee and bade him set out her title to Greenland, Newfoundland and Friseland. He called the work ‘Her Majestie’s "
        "title Royal to many foreign countreys, kingdomes and provinces: in twelve vellum skins of parchment, fair written "
        "for her Majestie’s use and by her Majestie’s commandment’, and dated it 1578. On Monday 3 October 1580, as his "
        "diary tells, ‘I delivered my two Rolls of the Queene’s Majestie’s title unto herself in the garden at Richmond’, "
        "and that afternoon he was called into her Privy Chamber to tell her more.[[cite:lka-fellsmith]]",
        "Arthur’s conquests stood beside the voyages of Dee’s own day. In 1580 Sir Humphrey Gilbert, who was planning to "
        "settle a colony across the ocean, granted Dee’s written request for the royalties of discovery of all the lands north of the "
        "fiftieth parallel.[[cite:lka-fellsmith]] That same year Dee drew a great roll for the queen. On one side is a map of "
        "‘Atlantis’, as he called America, signed ‘Joannes Dee’ and dated ‘Anno 1580’; on the other he set out the queen’s "
        "title to the lands of the west under four heads: ‘1, The Clayme in Particular. 2. The Reason of the Clayme. 3. The "
        "Credit of the Reason. 4. The value of that Credit by Force of Law.’[[cite:lka-fellsmith]]",
        "!! person-rhodri-mawr",
        "## The Title Royal",
        "Dee never let the case drop. Years later, as warden of the college at Manchester, he sent Sir Edward Dyer a treatise "
        "on ‘The Queen’s Title Royal and Sea Sovereignty in St. Georges Channel and all the Ocean next adjoining to England, "
        "Scotland and Ireland’. It quoted so freely from his British Monarchy, written some twenty years before, that he sent "
        "a copy of the older book with it.[[cite:lka-fellsmith]]",
        "## The Roll of His Fathers",
        "The same pride ran through his own family story. Dee drew up a pedigree tracing his line from his grandfather Bedo "
        "Ddu of Radnorshire back to Rhodri Mawr, and a genealogical roll of his descent, showing his kinship with the Tudor "
        "sovereigns, is kept today among the Cotton charters of the British Library.[[cite:lka-dwb-dee]] To Dee, the queen "
        "he served and the scholar who served her were both heirs of the old British kings.",
        "He wrote seventy-nine works in all, and most of them have never been printed.[[cite:lka-dwb-dee]] They wait in the "
        "libraries still, the papers of a Radnorshire family’s son who dreamed of a library for the nation, a navy for the "
        "seas, and a British realm that reached back to Arthur.",
    ],
    cy=[
        "## Llyfrgell i’r Genedl Gyfan",
        "Dechreuodd llyfrgell fawr Dee ym Mortlake gyda breuddwyd llawer mwy nag un tŷ. Ar 15 Ionawr 1556, ac yntau’n ŵr "
        "ifanc o hyd, gosododd gerbron y Frenhines Mari ddeiseb dros adfer a diogelu hen awduron a chofebau. Roedd wedi gweld "
        "cau’r mynachlogydd a gwasgaru eu llyfrau, rhai wedi’u llosgi a rhai wedi’u claddu, a rhybuddiodd y frenhines fod "
        "trysor yr holl hynafiaeth, a hadau tragwyddol rhagoriaeth barhaus yn ei theyrnas, yn cael eu colli.[[cite:lka-fellsmith]]",
        "Roedd ei gynllun yn feiddgar ac yn hael. Dylai comisiwn ddarganfod ble roedd y llawysgrifau gwerthfawr; dylid benthyg "
        "a chopïo pob un, a rhoi’r gwreiddiol yn ôl os mynnai’r perchennog; a chynigiodd Dee ei hun drefnu copïau o’r llyfrau "
        "enwog yn y Fatican yn Rhufain, yn Sant Marc yn Fenis ac yn llyfrgelloedd mawr Bologna, Fflorens a Fienna, gan ofyn "
        "dim ond am gost y copïo a’r cludo. Gwelodd ei gofiannydd Charlotte Fell Smith yn hyn hedyn llyfrgell genedlaethol, a "
        "gynigiwyd bron hanner can mlynedd cyn i Thomas Bodley agor ei lyfrgell yn Rhydychen.[[cite:lka-fellsmith]]",
        "Ni ddaeth dim o’r cynllun, ac felly cododd Dee y llyfrgell ei hun. Tyfodd i fwy na 4,000 o gyfrolau, ac roedd ei "
        "drysau ar agor: roedd y llyfrau bob amser at wasanaeth y cyfeillion a ddeuai’n aml i’w weld.[[cite:lka-fellsmith]]",
        "## Cofebau’r Mordwyo",
        "Yn 1576 gosododd Dee ei weledigaeth am y môr mewn cyfres o lyfrau dan un teitl, General and Rare Memorials pertayning "
        "to the Perfect Arte of Navigation. Gorffennwyd y cyntaf, The British Monarchy, ym mis Awst a’i argraffu ym mis Medi "
        "1577. Roedd yr ail, The British Complement, yn fwy na’r Beibl Saesneg ac yn rhy gostus i’w argraffu, oherwydd ei holl "
        "dablau a ffigurau; eglurai lawer ohono’r cwmpawd ‘paradoxall’ a ddyfeisiodd Dee yn 1557. Roedd y pedwerydd, Famous "
        "and Rich Discoveries, yn waith ymchwil hanesyddol mawr, a ysgrifennwyd, meddai, er anrhydedd a chyfoeth "
        "Prydain.[[cite:lka-fellsmith]]",
        "Yn y llyfr printiedig gofynnodd Dee am ‘Petty Navy Royall’, llynges fechan o drigain o longau tal neu fwy, ond dim "
        "llai mewn unrhyw achos, i warchod y masnachwyr, plymio’r sianelau a’r harbwrau a mapio’r glannau. Byddai miloedd o "
        "ddynion yn troi’n filwyr môr caled, a galwodd am Brif Beilot cyffredinol i Loegr, gan ragfynegi gwaith "
        "Trinity House. Adroddodd am y Brenin Edgar, y Sais, yn hwylio o amgylch yr ynys bob haf gyda’i lynges, a gofynnodd i "
        "bob deiliad yn yr ‘British Empire’ hon roi cyfran fechan o’i renti tuag at y gost.[[cite:lka-fellsmith]]",
        "Mynnai Dee i Brydain fod yn gryf ar y môr, ond mynnai iddi fod yn gyfiawn hefyd: rhaid inni gadw ein dwylo a’n calonnau "
        "rhag gwneud na bwriadu niwed i unrhyw estron ar fôr na thir. Cymerodd Richard Hakluyt y cyfan i’w Principal "
        "Navigations yn 1589, llyfr mawr mordeithiau Lloegr, gan ddiolch yn deilwng i Dee.[[cite:lka-fellsmith]]",
        "## Morwyr ym Mortlake",
        "Daeth y llyfr â morwyr mawr yr oes at ei ddrws. Roedd Dee yn gyfaill i’r Gilbertiaid, i Davis, Hawkins a "
        "Frobisher, a deufis wedi i’r Memorials ymddangos nododd ei ddyddiadur, ym mis Tachwedd 1577, i Syr Humphrey Gilbert "
        "ddod ato i Mortlake. Yn 1580 ysgrifennodd y cyfarwyddiadau a lluniodd siart i Charles Jackson ac Arthur Pett, dau "
        "gapten a oedd yn cychwyn tua’r gogledd-ddwyrain am Cathay, ac ym mis Mehefin 1581 daeth yr Hawkins ifanc, a fu gyda "
        "Syr Francis Drake, ato i Mortlake, gyda Hugh Smith, newydd ddod adref o Gulfor Magellan.[[cite:lka-fellsmith]] Roedd "
        "y tŷ tawel ar lan Tafwys wedi dod yn fan cyfarfod i’r dynion a oedd yn agor y cefnforoedd.",
        "## Y Brenin Arthur a Moroedd y Gogledd",
        "I Dee roedd hanes y Brythoniaid yn fap o’r môr. Yn ei ddyddiadur cofnododd sgwrs pan oedd Hakluyt ifanc yn bresennol: "
        "dywedodd wrth Daniel Rogers, a Hakluyt o’r Middle Temple gerllaw, i’r Brenin Arthur a’r Brenin Maty ill dau oresgyn "
        "Gelindia, a elwid yn ddiweddar yn Friseland. Ysgrifennodd Hakluyt, nad oedd ganddo gopi printiedig, y nodyn ar unwaith "
        "yn ei lawysgrif o Sieffre o Fynwy.[[cite:lka-fellsmith]] Yng ngeiriau Dee ei hun, felly, brenin o Frython a enillodd "
        "diroedd gogleddol yr Iwerydd gyntaf.",
        "Trodd y frenhines ei hun ato. Wedi tair mordaith Frobisher i chwilio am Fwlch y Gogledd-orllewin, anfonodd am Dee "
        "a’i orchymyn i osod allan ei hawl i’r Ynys Las, Newfoundland a Friseland. Galwodd ef y gwaith yn hawl frenhinol ei "
        "Mawrhydi i lawer o wledydd, teyrnasoedd a thaleithiau estron, mewn deuddeg croen memrwn, wedi’u hysgrifennu’n deg at "
        "ddefnydd ei Mawrhydi ac ar ei gorchymyn, a’i ddyddio 1578. Ddydd Llun 3 Hydref 1580, fel y dywed ei ddyddiadur, "
        "rhoddodd ei ddwy rôl am hawl y frenhines iddi hi ei hun yng ngardd Richmond, a’r prynhawn hwnnw galwyd ef i’w "
        "Siambr Gyfrin i ddweud rhagor wrthi.[[cite:lka-fellsmith]]",
        "Safai concwestau Arthur ochr yn ochr â mordeithiau oes Dee ei hun. Yn 1580 rhoddodd Syr Humphrey Gilbert, a oedd yn "
        "cynllunio gwladfa dros y cefnfor, gais ysgrifenedig Dee am freindaliadau darganfod yr holl diroedd i’r gogledd o’r hanner canfed "
        "lledred.[[cite:lka-fellsmith]] Yr un flwyddyn lluniodd Dee rôl fawr i’r frenhines. Ar un ochr mae map o "
        "‘Atlantis’, fel y galwai America, wedi’i lofnodi ‘Joannes Dee’ a’i ddyddio ‘Anno 1580’; ar y llall gosododd hawl y "
        "frenhines i diroedd y gorllewin dan bedwar pen: yr hawl yn fanwl, rheswm yr hawl, hygrededd y rheswm, a gwerth y "
        "hygrededd hwnnw yn ôl grym cyfraith.[[cite:lka-fellsmith]]",
        "!! person-rhodri-mawr",
        "## Hawl y Goron",
        "Ni ollyngodd Dee yr achos byth. Flynyddoedd wedyn, yn warden y coleg ym Manceinion, anfonodd at Syr Edward Dyer "
        "draethawd ar ‘The Queen’s Title Royal and Sea Sovereignty’, hawl frenhinol y frenhines a’i sofraniaeth ar fôr Sianel "
        "San Siôr a’r holl gefnfor gerllaw Lloegr, yr Alban ac Iwerddon. Dyfynnai mor helaeth o’i British Monarchy, a "
        "ysgrifennwyd ryw ugain mlynedd ynghynt, nes iddo anfon copi o’r hen lyfr gydag ef.[[cite:lka-fellsmith]]",
        "## Rhôl Ei Hynafiaid",
        "Rhedai’r un balchder trwy hanes ei deulu ei hun. Lluniodd Dee ach yn olrhain ei linach o’i daid Bedo Ddu o Sir "
        "Faesyfed yn ôl at Rodri Mawr, ac mae rhôl achau o’i dras, yn dangos ei berthynas â theyrnoedd Tuduraidd, yn cael ei "
        "chadw heddiw ymhlith siarteri Cotton yn y Llyfrgell Brydeinig.[[cite:lka-dwb-dee]] I Dee, roedd y frenhines a "
        "wasanaethai a’r ysgolhaig a’i gwasanaethai ill dau yn etifeddion yr hen frenhinoedd Brythonig.",
        "Ysgrifennodd saith deg naw o weithiau i gyd, ac nid yw’r rhan fwyaf ohonynt erioed wedi’u hargraffu.[[cite:lka-dwb-dee]] "
        "Maent yn aros yn y llyfrgelloedd o hyd, papurau mab i deulu o Sir Faesyfed a freuddwydiodd am lyfrgell i’r genedl, "
        "llynges i’r moroedd, a theyrnas Brydeinig a ymestynnai’n ôl at Arthur.",
    ],
)

# ---------------------------------------------------------------- Robert Recorde
ADD["person:robert-recorde"] = dict(
    en=[
        "## A Boy of Tenby",
        "Recorde’s story begins by the walls of a busy Pembrokeshire port. His family seems to have lived in the Maudlins, "
        "an old medieval house for the sick that stood just outside the town walls of Tenby, and his mother, Rose, was a "
        "daughter of Thomas Jones of Machynlleth.[[cite:lka-dwb-recorde]] His grandfather had founded a merchant business in the town, and so the boy "
        "grew up among the weights, measures and money that his books would one day teach the world to reckon.",
        "!! buil-tenby",
        "## A Teacher for Everyone",
        "What made Recorde great was not only what he knew but how he taught it. He wrote every one of his books in English, "
        "in clear and simple words, so that his learning would be open to everyone and not only to the few who could read "
        "Latin or Greek. He planned them as one complete course, to be read in order, and in his pages ideas grow step by "
        "step, with the hard points held back until the reader is ready for them. Where other teachers of his age copied the "
        "old masters without question, Recorde read them carefully, kept their best ideas and set the rest aside.[[cite:lka-mactutor-recorde]]",
        "His own motto, from The Whetstone of Witte, could hang in any classroom today: ‘Exercise is the beste instrument in "
        "learnyng.’ He loved to show why numbers mattered, and he put it in rhyme: why are clerks so much desired in all "
        "great works, why are geometers so highly honoured and astronomers so greatly advanced? ‘Because that by number such "
        "things they find, which else would farre excell mans minde.’[[cite:lka-mactutor-quotes]]",
        "## The Grounde of Artes",
        "The first book of the course was The Grounde of Artes of 1543, ‘teaching the perfect work and practice of "
        "Arithmeticke’, in Recorde’s own words. It taught the new Arabic numerals that we still use, how to reckon with "
        "counters, proportion and the ‘rule of three’. It was printed by Reyner Wolfe and written, like most of his books, as a friendly talk between a master and his "
        "scholar.[[cite:lka-dwb-recorde]] It went quickly into new editions in 1549 and 1550, and in 1552 "
        "Recorde enlarged it to take in fractions and the method called ‘false position’.[[cite:lka-mactutor-recorde]]",
        "His geometry, The Pathwaie to Knowledge of 1551, is the only one of his books not written as a talk between master "
        "and scholar. It gives no formal proofs; instead Recorde explains why each rule is true and gives examples, so that "
        "the learner understands both what he is taught and why. Some have called it a shortened Euclid, the old Greek "
        "geometry made plain, so that an English reader without Latin could follow it from the first "
        "line to the last.[[cite:lka-mactutor-recorde]]",
        "## The Castle of Knowledge and the Moving Earth",
        "The Castle of Knowledge, printed in 1556, carried Recorde’s teaching up to the stars. He wrote it for the navigators "
        "of the company of merchant adventurers that was seeking a sea road to China by the north-east, the company later "
        "known as the Muscovy Company.[[cite:lka-dwb-recorde]] It is a book on the sphere of the heavens, built on Ptolemy, "
        "and Recorde names the authors he had read and corrects the errors he found in them.[[cite:lka-mactutor-recorde]]",
        "In it he was among the first in England to write of Copernicus. ‘Copernicus a man of great learning, of much "
        "experience, and of wonderful diligence in observation’, his scholar is told, ‘hath renewed the opinion of Aristarchus’ "
        "and holds that the earth moves round its own centre and is far from the centre of the world. The question, the "
        "master says, needs deeper learning than an introduction can give, and he will ‘let it pass till some other time’. "
        "Many historians believe that Recorde himself was persuaded.[[cite:lka-mactutor-recorde]]",
        "Recorde read widely for it. He names Ptolemy, Proclus, Sacrobosco and the French mathematician Oronce Fine among his "
        "authorities, and he did not simply follow them: he gave a careful account of their works and put right the errors "
        "he found in the texts.[[cite:lka-mactutor-recorde]] A boy from Tenby was now correcting the great astronomers of "
        "Europe, in English, for English seamen.",
        "## A Friend of the Muscovy Company",
        "The men Recorde wrote for were some of the boldest of their age. The Muscovy Company was an association of "
        "merchant adventurers founded by the explorer Sebastian Cabot in 1555; it was given the sole right to trade between "
        "England and Russia, and one of its aims was to find the North-East Passage. Recorde seems to have advised the "
        "company on navigation.[[cite:lka-mactutor-recorde]] It was planning its first voyage of discovery towards China while "
        "he was writing The Castle of Knowledge for its navigators, and he gave it his last book as well.[[cite:lka-dwb-recorde,lka-mactutor-recorde]]",
        "## The Whetstone of Witte",
        "Recorde’s last book, of 1557, was his algebra, and even its title is a piece of fun. In his day the unknown in an "
        "equation was called the ‘thing’, cosa, and algebra was the ‘cossike’ art. But cos is also the Latin for a "
        "whetstone, the stone that sharpens a blade. So The Whetstone of Witte was a stone to sharpen the wits on. He "
        "dedicated it to the Muscovy Company, and it was the second part of his arithmetic, teaching the drawing of roots, "
        "the solving of equations and the working of surds. In his quadratic equations he made good use of the sum and the "
        "product of the roots, as every student still learns.[[cite:lka-mactutor-recorde]]",
        "It is here that he explains his new sign. ‘To avoide the tediouse repetition of these woordes: is equalle to:’, he "
        "wrote, he would use ‘a paire of parralles, or Gemowe lines of one lengthe’, gemowe meaning twin, ‘bicause noe 2, "
        "thynges, can be moare equalle.’[[cite:lka-mactutor-quotes,lka-miller-rel]] Before him, printed books had written the "
        "word itself, such as aequales or gleich. Recorde drew his two lines longer than we do now, and for sixty years few "
        "followed him; the sign was printed again only in 1618, in an appendix very probably by William Oughtred, and in 1631 "
        "Thomas Harriot and Oughtred brought it into wide use.[[cite:lka-miller-rel]]",
        "In the same book Recorde taught the English reader the signs of plus and minus. They had been printed before in "
        "German books, but they came into general use in England only after his Whetstone. ‘There be other 2 signes in often "
        "use’, he wrote, ‘of which the first is made thus + and betokeneth more: the other is thus made - and betokeneth "
        "lesse.’[[cite:lka-miller-op]] With the equals sign beside them, the three marks that every child in the world now "
        "learns were all set out in English by a man of Tenby.",
        "## The Long Life of a Small Sign",
        "Recorde also worked from the best algebra of his day. The historian Barnabas Hughes has argued that his chief guide "
        "was the Algebrae compendiosa of Johann Scheubel, printed in Paris in 1551; for many years the German Michael Stifel "
        "had been thought his main source.[[cite:lka-mactutor-recorde]] What Recorde added was his own: the clear English "
        "and the sign of two parallel lines.",
        "The sign did not win the world at once. Some writers used two upright strokes, ||, for equality, and the letters "
        "ae or oe, from the Latin aequalis, were widely used until the 1700s.[[cite:lka-mactutor-recorde]] Slowly the "
        "simplest mark won. Today Recorde’s two lines stand in every sum a child writes, on every calculator and in every "
        "line of computer code: a gift from Tenby to the whole world.",
        "## In the Service of the Crown",
        "Recorde’s skill with numbers made him a servant of the Crown in Wales and far beyond. Late in 1548 he was given "
        "charge of the iron works at Pentyrch near Cardiff. In January 1549 he was made comptroller of the mint at Durham "
        "House in the Strand, and soon after of the mint at Bristol, where he rose to be under treasurer.[[cite:lka-dwb-recorde]]",
        "In May 1551 he was made surveyor of the Mines and Monies in Ireland and inspector-general of the mint at Dublin, "
        "with charge of the German miners brought from Augsburg to work the silver mines at Clonmines in County Wexford."
        "[[cite:lka-dwb-recorde]] There he brought in the silver crown of five shillings, the first English coin to bear its "
        "date in Arabic numerals rather than Roman ones.[[cite:lka-mactutor-recorde]] The figures he had taught in The "
        "Grounde of Artes were now struck into the king’s own money.",
        "## Remembered in Tenby",
        "Recorde died in London in 1558, the first man to write books of arithmetic, algebra and geometry for the English "
        "reader.[[cite:lka-dwb-recorde]] The historians of St Andrews say that he virtually founded the English school of "
        "mathematics, and that it was he who first brought algebra into England.[[cite:lka-mactutor-recorde]]",
        "His own town has not forgotten him. In St Mary’s, the great fifteenth-century church of Tenby, whose tower stands on "
        "a base of the thirteenth century, the south chapel of St Thomas holds a memorial to Robert Recorde and the sign "
        "that he gave the world. Beside it in the same chapel are an old curfew bell and the church’s original font.[[cite:lka-nct-tenby]] A few streets from the harbour where he grew up, the two short lines "
        "are carved for every visitor to see, as they are written every day in every school on earth.",
    ],
    cy=[
        "## Bachgen o Ddinbych-y-pysgod",
        "Mae hanes Recorde yn dechrau wrth furiau porthladd prysur yn sir Benfro. Roedd ei deulu, mae’n debyg, yn byw yn y "
        "Maudlins, hen dŷ canoloesol i’r cleifion a safai ychydig y tu allan i furiau tref Dinbych-y-pysgod, ac roedd ei fam, "
        "Rose, yn ferch i Thomas Jones o Fachynlleth.[[cite:lka-dwb-recorde]] Roedd ei daid wedi sefydlu busnes masnach yn y dref, "
        "ac felly tyfodd y bachgen ymhlith y pwysau, y mesurau a’r arian y byddai ei lyfrau un dydd yn dysgu’r byd i’w cyfrif.",
        "!! buil-tenby",
        "## Athro i Bawb",
        "Yr hyn a wnaeth Recorde yn fawr oedd nid yn unig yr hyn a wyddai ond y ffordd y dysgai. Ysgrifennodd bob un o’i lyfrau "
        "yn Saesneg, mewn geiriau clir a syml, er mwyn i’w ddysg fod yn agored i bawb ac nid yn unig i’r ychydig a fedrai "
        "ddarllen Lladin neu Roeg. Cynlluniodd hwy fel un cwrs cyflawn, i’w darllen yn eu trefn, ac yn ei dudalennau mae’r "
        "syniadau’n tyfu gam wrth gam, a’r pwyntiau anodd yn cael eu cadw’n ôl nes bod y darllenydd yn barod. Lle copïai "
        "athrawon eraill ei oes yr hen feistri heb gwestiwn, darllenai Recorde hwy’n ofalus, cadwai eu syniadau gorau a rhoi’r "
        "gweddill o’r neilltu.[[cite:lka-mactutor-recorde]]",
        "Gallai ei arwyddair ei hun, o The Whetstone of Witte, hongian mewn unrhyw ystafell ddosbarth heddiw: ‘Exercise is the "
        "beste instrument in learnyng’, ymarfer yw’r offeryn gorau wrth ddysgu. Carai ddangos pam yr oedd rhifau’n bwysig, a "
        "rhoddodd hynny ar gân: pam y mae cymaint o alw am glercod ym mhob gwaith mawr, pam y mae geometryddion mor uchel eu "
        "parch a seryddwyr mor uchel eu dyrchafiad? Am mai trwy rif y canfyddant bethau a fyddai fel arall y tu hwnt i feddwl "
        "dyn.[[cite:lka-mactutor-quotes]]",
        "## The Grounde of Artes",
        "Llyfr cyntaf y cwrs oedd The Grounde of Artes yn 1543, i ddysgu gwaith ac ymarfer perffaith rhifyddeg, yng ngeiriau "
        "Recorde ei hun. Dysgai’r rhifolion Arabaidd newydd yr ydym yn dal i’w defnyddio, sut i gyfrif â chownteri, cyfrannedd "
        "a’r ‘rheol tri’. Fe’i hargraffwyd gan Reyner Wolfe a’i ysgrifennu, fel y rhan fwyaf o’i lyfrau, yn sgwrs gyfeillgar rhwng meistr a’i "
        "ddisgybl.[[cite:lka-dwb-recorde]] Aeth yn gyflym i argraffiadau newydd yn 1549 a 1550, ac yn 1552 helaethodd Recorde ef i gynnwys "
        "ffracsiynau a y dull a elwid yn ‘false position’.[[cite:lka-mactutor-recorde]]",
        "Ei geometreg, The Pathwaie to Knowledge yn 1551, yw’r unig un o’i lyfrau nad yw’n sgwrs rhwng meistr a disgybl. Nid "
        "yw’n rhoi proflenni ffurfiol; yn hytrach mae Recorde yn egluro pam y mae pob rheol yn wir ac yn rhoi enghreifftiau, "
        "fel bod y dysgwr yn deall beth a ddysgir iddo a pham. Mae rhai wedi’i alw’n Euclid byrrach, yr hen geometreg Roeg "
        "wedi’i gwneud yn eglur, fel y gallai darllenydd Saesneg heb Ladin ei dilyn o’r llinell gyntaf hyd yr "
        "olaf.[[cite:lka-mactutor-recorde]]",
        "## The Castle of Knowledge a’r Ddaear sy’n Symud",
        "Aeth The Castle of Knowledge, a argraffwyd yn 1556, â dysgeidiaeth Recorde i fyny at y sêr. Fe’i hysgrifennodd i "
        "forwyr cwmni’r anturiaethwyr masnach a chwiliai am ffordd fôr i Tsieina trwy’r gogledd-ddwyrain, y cwmni a elwid wedyn "
        "yn Gwmni Muscovy.[[cite:lka-dwb-recorde]] Llyfr ar sffêr y nefoedd ydyw, wedi’i seilio ar Ptolemy, ac mae Recorde yn "
        "enwi’r awduron a ddarllenodd ac yn cywiro’r gwallau a gafodd ynddynt.[[cite:lka-mactutor-recorde]]",
        "Ynddo roedd ymhlith y cyntaf yn Lloegr i ysgrifennu am Copernicus. Dywedir wrth y disgybl fod Copernicus, gŵr o ddysg "
        "fawr, o brofiad helaeth ac o ddiwydrwydd rhyfeddol wrth sylwi, wedi adfer barn Aristarchus, a’i fod yn dal bod y "
        "ddaear yn troi o amgylch ei chanol ei hun ac ymhell o ganol y byd. Mae’r cwestiwn, medd y meistr, yn gofyn dysg "
        "ddyfnach nag a all rhagarweiniad ei rhoi, a bydd yn ei adael tan rywbryd eto. Cred llawer o haneswyr i Recorde ei hun "
        "gael ei argyhoeddi.[[cite:lka-mactutor-recorde]]",
        "Darllenodd Recorde yn eang ar ei gyfer. Mae’n enwi Ptolemy, Proclus, Sacrobosco a’r mathemategydd o Ffrainc Oronce "
        "Fine ymhlith ei awdurdodau, ac nid eu dilyn yn ddall a wnaeth: rhoddodd hanes gofalus o’u gweithiau a chywiro’r "
        "gwallau a gafodd yn y testunau.[[cite:lka-mactutor-recorde]] Roedd bachgen o Ddinbych-y-pysgod bellach yn cywiro "
        "seryddwyr mawr Ewrop, yn Saesneg, i forwyr Lloegr.",
        "## Cyfaill Cwmni Muscovy",
        "Roedd y dynion yr ysgrifennai Recorde ar eu cyfer ymhlith rhai mwyaf beiddgar eu hoes. Cymdeithas o anturiaethwyr "
        "masnach oedd Cwmni Muscovy, a sefydlwyd gan y fforiwr Sebastian Cabot yn 1555; cafodd yr unig hawl i fasnachu rhwng "
        "Lloegr a Rwsia, ac un o’i amcanion oedd dod o hyd i Fwlch y Gogledd-ddwyrain. Mae’n debyg i Recorde gynghori’r cwmni "
        "ar fordwyo.[[cite:lka-mactutor-recorde]] Roedd yn cynllunio ei fordaith ddarganfod gyntaf tua Tsieina tra oedd ef yn "
        "ysgrifennu The Castle of Knowledge i’w forwyr, a rhoddodd iddo ei lyfr olaf hefyd.[[cite:lka-dwb-recorde,lka-mactutor-recorde]]",
        "## The Whetstone of Witte",
        "Llyfr olaf Recorde, yn 1557, oedd ei algebra, ac mae hyd yn oed ei deitl yn hwyl. Yn ei ddydd gelwid y swm anhysbys "
        "mewn hafaliad yn ‘beth’, cosa, ac algebra oedd y gelfyddyd ‘cossike’. Ond cos hefyd yw’r Lladin am hogfaen, y garreg "
        "sy’n hogi llafn. Felly carreg i hogi’r meddwl arni oedd The Whetstone of Witte. Cyflwynodd ef i Gwmni Muscovy, a dyma "
        "ail ran ei rifyddeg, yn dysgu tynnu gwreiddiau, datrys hafaliadau a gweithio syrdiau. Yn ei hafaliadau cwadratig "
        "gwnaeth ddefnydd da o swm a lluoswm y gwreiddiau, fel y dysg pob myfyriwr o hyd.[[cite:lka-mactutor-recorde]]",
        "Yma y mae’n egluro ei arwydd newydd. Er mwyn osgoi ailadrodd diflas y geiriau ‘is equalle to’, ysgrifennodd, byddai’n "
        "defnyddio pâr o linellau cyfochrog, ‘Gemowe lines of one lengthe’, a gemowe yn golygu efell, ‘bicause noe 2, thynges, "
        "can be moare equalle’, am na all dim dau beth fod yn fwy cyfartal.[[cite:lka-mactutor-quotes,lka-miller-rel]] Cyn "
        "hynny, ysgrifennai llyfrau printiedig y gair ei hun, megis aequales neu gleich. Lluniodd Recorde ei ddwy linell yn hwy "
        "nag a wnawn ni heddiw, ac am drigain mlynedd ychydig a’i dilynodd; argraffwyd yr arwydd eto dim ond yn 1618, mewn atodiad "
        "gan William Oughtred yn ôl pob tebyg, ac yn 1631 daeth Thomas Harriot ac Oughtred ag ef i ddefnydd eang.[[cite:lka-miller-rel]]",
        "Yn yr un llyfr dysgodd Recorde arwyddion plws a minws i’r darllenydd Saesneg. Roeddent wedi’u hargraffu o’r blaen "
        "mewn llyfrau Almaeneg, ond daethant yn gyffredin yn Lloegr dim ond ar ôl ei Whetstone. Mae dau arwydd arall yn aml ar "
        "waith, ysgrifennodd: y cyntaf wedi’i wneud fel hyn, +, ac yn golygu mwy, a’r llall fel hyn, -, ac yn golygu "
        "llai.[[cite:lka-miller-op]] Gyda’r arwydd hafal wrth eu hochr, gosodwyd y tri nod y mae pob plentyn yn y byd yn eu "
        "dysgu heddiw allan yn Saesneg gan ŵr o Ddinbych-y-pysgod.",
        "## Bywyd Hir Arwydd Bach",
        "Gweithiodd Recorde hefyd o algebra gorau ei ddydd. Dadleuodd yr hanesydd Barnabas Hughes mai ei brif arweinydd oedd "
        "Algebrae compendiosa Johann Scheubel, a argraffwyd ym Mharis yn 1551; am flynyddoedd lawer tybid mai’r Almaenwr "
        "Michael Stifel oedd ei brif ffynhonnell.[[cite:lka-mactutor-recorde]] Yr hyn a ychwanegodd Recorde oedd ei eiddo ei "
        "hun: y Saesneg clir ac arwydd y ddwy linell gyfochrog.",
        "Nid enillodd yr arwydd y byd ar unwaith. Defnyddiai rhai awduron ddwy linell unionsyth, ||, am gydraddoldeb, a "
        "defnyddiwyd y llythrennau ae neu oe, o’r Lladin aequalis, yn eang hyd y 1700au.[[cite:lka-mactutor-recorde]] Yn araf "
        "enillodd y nod symlaf. Heddiw mae dwy linell Recorde ym mhob swm a ysgrifenna plentyn, ar bob cyfrifiannell ac ym "
        "mhob llinell o god cyfrifiadur: rhodd o Ddinbych-y-pysgod i’r byd i gyd.",
        "## Yng Ngwasanaeth y Goron",
        "Gwnaeth medr Recorde â rhifau ef yn was i’r Goron yng Nghymru a thu hwnt. Yn niwedd 1548 rhoddwyd gofal gwaith haearn "
        "Pentyrch ger Caerdydd iddo. Ym mis Ionawr 1549 fe’i gwnaed yn rheolwr y bathdy yn Durham House yn y Strand, ac yn fuan "
        "wedyn y bathdy ym Mryste, lle daeth yn is-drysorydd.[[cite:lka-dwb-recorde]]",
        "Ym mis Mai 1551 fe’i gwnaed yn arolygwr Mwynfeydd ac Arian Iwerddon ac yn arolygwr cyffredinol y bathdy yn Nulyn, "
        "gyda gofal y mwyngloddwyr Almaenig a ddaethpwyd o Augsburg i weithio’r mwynfeydd arian yn Clonmines yn Swydd Wexford."
        "[[cite:lka-dwb-recorde]] Yno cyflwynodd y goron arian o bum swllt, y darn arian Seisnig cyntaf i ddwyn ei ddyddiad "
        "mewn rhifolion Arabaidd yn lle rhai Rhufeinig.[[cite:lka-mactutor-recorde]] Roedd y ffigurau a ddysgodd yn The Grounde "
        "of Artes bellach wedi’u taro ar arian y brenin ei hun.",
        "## Cofio yn Ninbych-y-pysgod",
        "Bu farw Recorde yn Llundain yn 1558, y cyntaf i ysgrifennu llyfrau rhifyddeg, algebra a geometreg i’r darllenydd "
        "Saesneg.[[cite:lka-dwb-recorde]] Dywed haneswyr St Andrews iddo, i bob pwrpas, sefydlu ysgol fathemateg Lloegr, ac mai "
        "ef a ddaeth ag algebra i Loegr gyntaf.[[cite:lka-mactutor-recorde]]",
        "Nid yw ei dref ei hun wedi’i anghofio. Yn eglwys y Santes Fair, eglwys fawr Dinbych-y-pysgod o’r bymthegfed ganrif, "
        "y mae ei thŵr yn sefyll ar sylfaen o’r drydedd ganrif ar ddeg, mae capel deheuol Sant Tomos yn cadw cofeb i Robert "
        "Recorde a’r arwydd a roddodd i’r byd. Wrth ei hymyl yn yr un capel mae hen gloch hwyrol a bedyddfaen gwreiddiol yr eglwys.[[cite:lka-nct-tenby]] Ychydig strydoedd o’r harbwr lle y tyfodd, mae’r ddwy "
        "linell fer wedi’u cerfio i bob ymwelydd eu gweld, fel y’u hysgrifennir bob dydd ym mhob ysgol ar y ddaear.",
    ],
)

# ---------------------------------------------------------------- The Welsh Tract
ADD["event:The Welsh Tract"] = dict(
    en=[
        "## The Province That Was Nearly New Wales",
        "Before a single Welsh family had sailed, the whole colony very nearly carried the name of Wales. On 4 March 1681 "
        "King Charles II signed at Westminster the charter that gave William Penn his great province in America.[[cite:lka-hazard]] "
        "The next day, the 5th of the first month in the Quaker reckoning, Penn wrote to his friend Robert Turner that ‘this "
        "day my country was confirmed to me under the great seal of England’, and he told him how it had got its name.[[cite:lka-hazard]]",
        "‘I chose New Wales,’ Penn wrote, ‘being, as this, a pretty hilly country, but Penn being Welsh for a head, as "
        "Penmanmoire, in Wales, and Penrith, in Cumberland, and Penn, in Buckinghamshire, the highest land in England, called "
        "this Pennsylvania, which is, the high or head woodlands; for I proposed, when the secretary, a Welshman, refused to "
        "have it called New Wales, Sylvania, and they added Penn to it.’[[cite:lka-hazard]] Penmanmoire is Penmaenmawr, the "
        "headland on the coast of Gwynedd, and pen is still the Cymraeg word for a head and a summit.",
        "Penn had not wanted his own name on the map. He went to the king to have it struck out, but Charles said the name "
        "was given in honour of Penn’s father, and would take it upon himself; ‘nor could twenty guineas move "
        "the under-secretaries to vary the name’. Penn feared that it would look like vanity in him rather than respect in "
        "the king. He ended with a prayer that God would ‘bless and make it the seed of a nation’.[[cite:lka-hazard]]",
        "So Pennsylvania itself carries a Cymraeg word at its head, and the founder’s first choice for it was New Wales. When "
        "the Friends of Meirionnydd, Montgomeryshire and the south came over the sea a year later, they were coming to a land "
        "that its founder had seen as a second Wales from the very start.",
    ],
    cy=[
        "## Y Dalaith a Fu Bron yn Gymru Newydd",
        "Cyn i’r un teulu o Gymru hwylio, bu bron i’r drefedigaeth gyfan gario enw Cymru. Ar 4 Mawrth 1681 llofnododd y Brenin "
        "Siarl II yn Westminster y siarter a roddodd i William Penn ei dalaith fawr yn America.[[cite:lka-hazard]] Drannoeth, "
        "y 5ed o’r mis cyntaf yn ôl cyfrif y Crynwyr, ysgrifennodd Penn at ei gyfaill Robert Turner fod ei wlad wedi’i "
        "chadarnhau iddo y diwrnod hwnnw dan sêl fawr Lloegr, a dywedodd wrtho sut y cafodd ei henw.[[cite:lka-hazard]]",
        "Dewisais New Wales, ysgrifennodd Penn, Cymru Newydd, gan ei bod, fel Cymru, yn wlad go fryniog; ond am fod Penn yn "
        "Gymraeg am ben, fel ‘Penmanmoire’ yng Nghymru, Penrith yn Cumberland a Penn yn swydd Buckingham, y tir uchaf yn Lloegr, "
        "galwyd hi’n Pennsylvania, sef y coedwigoedd uchel neu’r pen-goedwigoedd; oherwydd pan wrthododd yr ysgrifennydd, a oedd "
        "yn Gymro, ei galw’n New Wales, cynigiais Sylvania, ac ychwanegwyd Penn ati.[[cite:lka-hazard]] Penmaen-mawr yw "
        "‘Penmanmoire’, y pentir ar arfordir Gwynedd, a ‘pen’ yw’r gair Cymraeg am ben a chopa o hyd.",
        "Nid oedd Penn wedi dymuno gweld ei enw ei hun ar y map. Aeth at y brenin i’w gael wedi’i ddileu, ond dywedodd Siarl "
        "fod yr enw wedi’i roi er anrhydedd i dad Penn, ac y cymerai’r cyfrifoldeb arno’i hun; ac ni allai ugain "
        "gini symud yr is-ysgrifenyddion i newid yr enw. Ofnai Penn yr edrychai fel gwagedd ynddo ef yn hytrach na pharch yn y "
        "brenin. Gorffennodd â gweddi y byddai Duw yn ei bendithio a’i gwneud yn hedyn cenedl.[[cite:lka-hazard]]",
        "Felly mae Pennsylvania ei hun yn cario gair Cymraeg yn ei phen, a dewis cyntaf y sylfaenydd ar ei chyfer oedd Cymru "
        "Newydd. Pan ddaeth Cyfeillion Meirionnydd, sir Drefaldwyn a’r de dros y môr flwyddyn yn ddiweddarach, roeddent yn dod "
        "i wlad yr oedd ei sylfaenydd wedi’i gweld yn ail Gymru o’r cychwyn cyntaf.",
    ],
)
