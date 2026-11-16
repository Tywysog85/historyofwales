"""The fuller person pages of the Modern age (1914 to 1999), part fourteen. See src/person_long.py for the format. House rules
(EDITORIAL.md): kings are kings; nothing negative about the figures of Welsh history. Every source in CITES was read
before it went in; chips from other files (tu-*, rv-*, gl-*, pg-*, me-*) are shared across the site.
"""
from refs import REFS, P, B, BRUT_Y_TYWYSOGYON, JOHN_DAVIES, LAND_OF_MY_FATHERS, R_R_DAVIES_AGE, MABINOGION
from refs2 import ENCYC, HUWS, PARRY, GUIDE, GWYN_WILLIAMS, CONCISE, OXF_VERSE, JOHNSTON, GLANMOR, BOWEN
from person_long_common import wp, dwb, src

CITES = {}

LONG = {}
CITES["pm-rwil-wiki"] = wp("Raymond Williams", "Raymond_Williams",
                          "Raymond Henry Williams (31 August 1921 – 26 January 1988), Welsh socialist writer, academic, novelist and critic; his writings on politics, culture, the media and literature were widely influential; some 750,000 copies of his books sold in UK editions alone, with many translations; his work laid foundations for the field of cultural studies; born in Pandy, just north of Llanfihangel Crucorney near Abergavenny, the son of a railway worker; the area was not Welsh-speaking but had a strong Welsh identity: “There is the joke that someone says his family came over with the Normans and we reply: ‘Are you liking it here?’”; King Henry VIII Grammar School, Abergavenny; attended a League of Nations youth conference in Geneva in 1937; won a state scholarship to read English at Trinity College, Cambridge, in 1939; served in the Second World War as an officer in the Anti-Tank Regiment of the Guards Armoured Division, commanding a unit of four tanks in the Normandy fighting of 1944 and going on through Belgium and the Netherlands to Germany in 1945, where he was involved in liberating a concentration camp; first-class honours at Cambridge in 1946; tutor in adult education for Oxford University’s extra-mural delegacy 1946–1961, giving Workers’ Educational Association evening classes; founded the review Politics and Letters in 1946; in 1951, recalled to fight in the Korean War, he registered as a conscientious objector, and the appeal tribunal, convinced by his case, discharged him from further military obligations; his novel Border Country; Culture and Society (1958), a widely successful book in which he coined the term “structure of feeling”; The Long Revolution (1961); regular reviewer for The Manchester Guardian; fellow of Jesus College, Cambridge, from 1961; Reader in Drama 1967–1974 and the university’s first Professor of Drama 1974–1983; visiting professor at Stanford in 1973; Television: Technology and Cultural Form (1974); The Country and the City (1973); Marxism and Literature (1977), setting out the approach he called cultural materialism; Doctor of Letters, Cambridge, 1969.",
                          "Raymond Henry Williams (31 Awst 1921 – 26 Ionawr 1988), awdur, academydd, nofelydd a beirniad sosialaidd o Gymru; bu ei ysgrifau ar wleidyddiaeth, diwylliant, y cyfryngau a llenyddiaeth yn ddylanwadol iawn; gwerthwyd tua 750,000 o gopïau o’i lyfrau yn y DU yn unig, gyda llawer o gyfieithiadau; gosododd ei waith sylfeini maes astudiaethau diwylliannol; ganed yn y Pandy, ychydig i’r gogledd o Lanfihangel Crucornau ger y Fenni, yn fab i weithiwr rheilffordd; nid ardal Gymraeg ei hiaith oedd hi ond roedd ganddi hunaniaeth Gymreig gref: “Mae’r jôc fod rhywun yn dweud i’w deulu ddod drosodd gyda’r Normaniaid, a ninnau’n ateb: ‘Ydych chi’n hoffi yma?’”; Ysgol Ramadeg y Brenin Harri’r Wythfed, y Fenni; mynychodd gynhadledd ieuenctid Cynghrair y Cenhedloedd yng Ngenefa yn 1937; enillodd ysgoloriaeth wladol i ddarllen Saesneg yng Ngholeg y Drindod, Caergrawnt, yn 1939; gwasanaethodd yn yr Ail Ryfel Byd yn swyddog yng Nghatrawd Gwrth-Danciau Adran Arfog y Gwarchodlu, gan arwain uned o bedwar tanc yn ymladd Normandi 1944 a mynd ymlaen drwy Wlad Belg a’r Iseldiroedd i’r Almaen yn 1945, lle bu’n rhan o ryddhau gwersyll crynhoi; gradd dosbarth cyntaf yng Nghaergrawnt yn 1946; tiwtor addysg oedolion i adran allanol Prifysgol Rhydychen 1946–1961, yn rhoi dosbarthiadau nos Cymdeithas Addysg y Gweithwyr; sefydlodd yr adolygiad Politics and Letters yn 1946; yn 1951, pan alwyd ef yn ôl i ymladd yn Rhyfel Corea, cofrestrodd yn wrthwynebydd cydwybodol, a rhyddhaodd y tribiwnlys apêl, wedi’i argyhoeddi gan ei achos, ef rhag rhagor o ddyletswyddau milwrol; ei nofel Border Country; Culture and Society (1958), llyfr llwyddiannus iawn lle bathodd y term “strwythur teimlad”; The Long Revolution (1961); adolygydd cyson i’r Manchester Guardian; cymrawd Coleg Iesu, Caergrawnt, o 1961; Darllenydd mewn Drama 1967–1974 ac Athro Drama cyntaf y brifysgol 1974–1983; athro gwadd yn Stanford yn 1973; Television: Technology and Cultural Form (1974); The Country and the City (1973); Marxism and Literature (1977), yn gosod allan y dull a alwodd yn faterolaeth ddiwylliannol; Doethur mewn Llên, Caergrawnt, 1969.")
CITES["pm-rwil-cy"] = src("Wicipedia", "Wicipedia", "Raymond Williams", "Welsh Wikipedia", "Wicipedia Cymraeg",
                          "Welsh Wikipedia: influential teacher and writer in English, born in Pandy, in the community of Crucorney, Monmouthshire; his writings on politics, culture, the media and literature contributed to the critique of culture and the arts; about 750,000 copies of his books sold in the UK alone, with many translations; his work laid the foundations of cultural studies and cultural materialism.",
                          "Wicipedia Cymraeg: athro ac awdur dylanwadol yn yr iaith Saesneg, a anwyd yn y Pandy, yng nghymuned Crucornau, Sir Fynwy; cyfrannodd ei ysgrifau ar wleidyddiaeth, diwylliant, y cyfryngau a llenyddiaeth at feirniadaeth o ddiwylliant a’r celfyddydau; gwerthwyd tua 750,000 o gopïau o’i lyfrau yn y DU yn unig, gyda llawer o gyfieithiadau; gosododd ei waith sylfeini astudiaethau diwylliannol a materolaeth ddiwylliannol.",
                          url="https://cy.wikipedia.org/wiki/Raymond_Williams", lang="cy")
LONG["raymond-williams"] = dict(
    en=[
        "Raymond Williams, the railwayman’s son from Pandy near Abergavenny, became a writer and critic of wide influence. His books on culture, society and the media laid the foundations of a whole new field of study, and some 750,000 copies were sold in Britain alone.[[cite:pm-rwil-wiki,pm-rwil-cy]]",
        "|| Born | 31 August 1921, Pandy, near Abergavenny[[cite:pm-rwil-wiki,pm-rwil-cy]]",
        "|| Died | 26 January 1988[[cite:pm-rwil-wiki]]",
        "|| Best-known books | Border Country; Culture and Society (1958); The Country and the City (1973)[[cite:pm-rwil-wiki]]",
        "|| Post | First Professor of Drama, University of Cambridge, 1974–1983[[cite:pm-rwil-wiki]]",
        "## Pandy",
        "Raymond Henry Williams was born in Pandy, just north of Llanfihangel Crucorney, the son of a railway worker. It was not a Welsh-speaking district, but it had a strong Welsh identity, which he loved to sum up in a joke: when someone says his family came over with the Normans, “we reply: ‘Are you liking it here?’”[[cite:pm-rwil-wiki,pm-rwil-cy]]",
        "He went to King Henry VIII Grammar School in Abergavenny, and in 1939 a state scholarship took him to Trinity College, Cambridge, to read English.[[cite:pm-rwil-wiki]]",
        "## War and peace",
        "In the Second World War he served as an officer in the anti-tank regiment of the Guards Armoured Division. He commanded four tanks in the fighting in Normandy in 1944 and went on through Belgium and the Netherlands into Germany, where he helped to liberate a concentration camp.[[cite:pm-rwil-wiki]]",
        "In 1951 he was called back to fight in Korea. He refused, registering as a conscientious objector, and the appeal tribunal, convinced by his case, released him from all further military duty.[[cite:pm-rwil-wiki]]",
        "## Teaching the workers",
        "For fifteen years from 1946 he taught adults in evening classes for the Workers’ Educational Association, writing in the mornings. Out of those years came his novel Border Country, and in 1958 Culture and Society, a book that reached a very wide readership and gave the world the phrase “structure of feeling”.[[cite:pm-rwil-wiki]]",
        "## Cambridge",
        "In 1961 Cambridge invited him back as a fellow of Jesus College, and in 1974 he became the university’s first Professor of Drama. He wrote The Long Revolution, The Country and the City and Television: Technology and Cultural Form, and he named his way of thinking “cultural materialism”.[[cite:pm-rwil-wiki,pm-rwil-cy]]",
        "His work laid the foundations of cultural studies, and his books have been translated into many languages.[[cite:pm-rwil-wiki,pm-rwil-cy]]",
    ],
    cy=[
        "Daeth Raymond Williams, mab y gweithiwr rheilffordd o’r Pandy ger y Fenni, yn awdur a beirniad o ddylanwad eang. Gosododd ei lyfrau ar ddiwylliant, cymdeithas a’r cyfryngau sylfeini maes astudio newydd sbon, a gwerthwyd tua 750,000 o gopïau ym Mhrydain yn unig.[[cite:pm-rwil-wiki,pm-rwil-cy]]",
        "|| Ganed | 31 Awst 1921, y Pandy, ger y Fenni[[cite:pm-rwil-wiki,pm-rwil-cy]]",
        "|| Bu farw | 26 Ionawr 1988[[cite:pm-rwil-wiki]]",
        "|| Llyfrau enwocaf | Border Country; Culture and Society (1958); The Country and the City (1973)[[cite:pm-rwil-wiki]]",
        "|| Swydd | Athro Drama cyntaf Prifysgol Caergrawnt, 1974–1983[[cite:pm-rwil-wiki]]",
        "## Y Pandy",
        "Ganed Raymond Henry Williams yn y Pandy, ychydig i’r gogledd o Lanfihangel Crucornau, yn fab i weithiwr rheilffordd. Nid ardal Gymraeg ei hiaith oedd hi, ond roedd ganddi hunaniaeth Gymreig gref, a hoffai ei chrynhoi mewn jôc: pan ddywed rhywun i’w deulu ddod drosodd gyda’r Normaniaid, “rydym yn ateb: ‘Ydych chi’n hoffi yma?’”[[cite:pm-rwil-wiki,pm-rwil-cy]]",
        "Aeth i Ysgol Ramadeg y Brenin Harri’r Wythfed yn y Fenni, ac yn 1939 aeth ysgoloriaeth wladol ag ef i Goleg y Drindod, Caergrawnt, i ddarllen Saesneg.[[cite:pm-rwil-wiki]]",
        "## Rhyfel a heddwch",
        "Yn yr Ail Ryfel Byd gwasanaethodd yn swyddog yng nghatrawd gwrth-danciau Adran Arfog y Gwarchodlu. Arweiniodd bedwar tanc yn yr ymladd yn Normandi yn 1944 ac aeth ymlaen drwy Wlad Belg a’r Iseldiroedd i’r Almaen, lle helpodd i ryddhau gwersyll crynhoi.[[cite:pm-rwil-wiki]]",
        "Yn 1951 galwyd ef yn ôl i ymladd yng Nghorea. Gwrthododd, gan gofrestru’n wrthwynebydd cydwybodol, a rhyddhaodd y tribiwnlys apêl, wedi’i argyhoeddi gan ei achos, ef o bob dyletswydd filwrol bellach.[[cite:pm-rwil-wiki]]",
        "## Dysgu’r gweithwyr",
        "Am bymtheng mlynedd o 1946 bu’n dysgu oedolion mewn dosbarthiadau nos i Gymdeithas Addysg y Gweithwyr, gan ysgrifennu yn y boreau. O’r blynyddoedd hynny daeth ei nofel Border Country, ac yn 1958 Culture and Society, llyfr a gyrhaeddodd gynulleidfa eang iawn ac a roddodd i’r byd yr ymadrodd “strwythur teimlad”.[[cite:pm-rwil-wiki]]",
        "## Caergrawnt",
        "Yn 1961 gwahoddodd Caergrawnt ef yn ôl yn gymrawd Coleg Iesu, ac yn 1974 daeth yn Athro Drama cyntaf y brifysgol. Ysgrifennodd The Long Revolution, The Country and the City a Television: Technology and Cultural Form, a galwodd ei ffordd o feddwl yn “faterolaeth ddiwylliannol”.[[cite:pm-rwil-wiki,pm-rwil-cy]]",
        "Gosododd ei waith sylfeini astudiaethau diwylliannol, ac mae ei lyfrau wedi’u cyfieithu i lawer iaith.[[cite:pm-rwil-wiki,pm-rwil-cy]]",
    ],
    refs=[ENCYC],
)
CITES["pm-redw-wiki"] = wp("Richey Edwards", "Richey_Edwards",
                          "Richard James Edwards (born 22 December 1967), also known as Richey James or Richey Manic, Welsh musician, lyricist and rhythm guitarist of the Manic Street Preachers; known for intellectual, politically aware songwriting and an eloquent character that has given him cult status; cited as a leading lyricist of his generation; born and raised in Blackwood, the son of Graham and Sherry Edwards; his sister Rachel recalled a very happy family and upbringing, and how at the end of each school day, walking the family dog, he would help her with her homework and calm her worries; Oakdale Comprehensive School, alongside his future bandmates Nicky Wire, Sean Moore and James Dean Bradfield; political history at University of Wales, Swansea, 1986–1989, graduating with a 2:1; at first the band’s driver and roadie, he became their main spokesman and fourth member in 1989; his real contribution was in the lyrics and design; with Nicky Wire the band’s principal lyricist; said to have written about 80% of the lyrics on their third album, The Holy Bible (1994); sole credit on three tracks of Everything Must Go (1996) and co-writer of two more; went missing on 1 February 1995; the band’s ninth album, Journal for Plague Lovers (18 May 2009), is made entirely of songs with lyrics he left; as of 2005 the other members were still paying a quarter of royalties into an account in his name.",
                          "Richard James Edwards (ganed 22 Rhagfyr 1967), a adwaenid hefyd fel Richey James neu Richey Manic, cerddor o Gymru, telynegwr a gitarydd rhythm y Manic Street Preachers; adnabyddus am ganeuon deallus, gwleidyddol effro a chymeriad huawdl a roddodd statws cwlt iddo; fe’i henwir yn un o delynegwyr blaenaf ei genhedlaeth; ganed a magwyd yn y Coed-duon, yn fab i Graham a Sherry Edwards; cofiai ei chwaer Rachel deulu a magwraeth hapus iawn, a sut, ar ddiwedd pob diwrnod ysgol wrth fynd â chi’r teulu am dro, y byddai’n ei helpu gyda’i gwaith cartref ac yn tawelu ei phryderon; Ysgol Gyfun Oakdale, ochr yn ochr â’i gyd-aelodau band yn y dyfodol Nicky Wire, Sean Moore a James Dean Bradfield; hanes gwleidyddol ym Mhrifysgol Cymru Abertawe, 1986–1989, gan raddio gyda 2:1; ar y dechrau yn yrrwr ac yn gynorthwyydd i’r band, daeth yn brif lefarydd ac yn bedwerydd aelod iddynt yn 1989; ei gyfraniad go iawn oedd y geiriau a’r dylunio; gyda Nicky Wire, prif delynegwr y band; dywedir iddo ysgrifennu tua 80% o eiriau eu trydedd albwm, The Holy Bible (1994); unig awdur tair cân ar Everything Must Go (1996) a chyd-awdur dwy arall; aeth ar goll ar 1 Chwefror 1995; mae nawfed albwm y band, Journal for Plague Lovers (18 Mai 2009), wedi’i wneud yn gyfan gwbl o ganeuon â geiriau a adawodd; yn 2005 roedd yr aelodau eraill yn dal i dalu chwarter y breindaliadau i gyfrif yn ei enw.")
CITES["pm-redw-cy"] = src("Wicipedia", "Wicipedia", "Richey Edwards", "Welsh Wikipedia", "Wicipedia Cymraeg",
                          "Welsh Wikipedia: guitarist of the Welsh rock band the Manic Street Preachers, born 22 December 1967; brought up in Blackwood, attending Oakdale Comprehensive School and the University of Wales, Swansea, 1986–1989.",
                          "Wicipedia Cymraeg: gitarydd band roc Cymreig y Manic Street Preachers, ganed 22 Rhagfyr 1967; magwyd yn y Coed-duon, gan fynychu Ysgol Gyfun Oakdale a Phrifysgol Cymru Abertawe, 1986–1989.",
                          url="https://cy.wikipedia.org/wiki/Richey_Edwards", lang="cy")
LONG["richey-edwards"] = dict(
    en=[
        "Richey Edwards of Blackwood wrote the words for the Manic Street Preachers, the band of his school friends. Clever, well read and eloquent, he is counted among the leading lyricists of his generation, and his words have won him a lasting following.[[cite:pm-redw-wiki,pm-redw-cy]]",
        "|| Born | 22 December 1967, Blackwood[[cite:pm-redw-wiki,pm-redw-cy]]",
        "|| Band | Manic Street Preachers, lyricist and rhythm guitar[[cite:pm-redw-wiki,pm-redw-cy]]",
        "|| Studied | Political history, University of Wales, Swansea[[cite:pm-redw-wiki,pm-redw-cy]]",
        "|| Best-known work | The Holy Bible (1994)[[cite:pm-redw-wiki]]",
        "## Blackwood",
        "Richard James Edwards was born and brought up in Blackwood, the son of Graham and Sherry Edwards. His sister Rachel remembered a very happy family, and a big brother who, as they walked the dog after school, would help her with her homework and calm her worries.[[cite:pm-redw-wiki]]",
        "At Oakdale Comprehensive School his friends were Nicky Wire, Sean Moore and James Dean Bradfield, the future Manic Street Preachers. From 1986 to 1989 he studied political history at Swansea and graduated with a 2:1.[[cite:pm-redw-wiki,pm-redw-cy]]",
        "## The fourth Manic",
        "He began as the band’s driver and roadie, and in 1989 became its fourth member and main spokesman. His real gift was for words and design, and with Nicky Wire he became the band’s chief lyricist.[[cite:pm-redw-wiki]]",
        "## The Holy Bible",
        "On the band’s third album, The Holy Bible, released in 1994, he is said to have written about four-fifths of the words. Its lyrics are intelligent and searching.[[cite:pm-redw-wiki]]",
        "## Keeping his place",
        "He went missing on 1 February 1995. His friends kept his place: on Everything Must Go in 1996 three songs are his words alone, and for years the band paid a quarter of their royalties into an account in his name.[[cite:pm-redw-wiki,pm-redw-cy]]",
        "In 2009 the Manic Street Preachers released Journal for Plague Lovers, an album made entirely of songs set to the lyrics he had left them.[[cite:pm-redw-wiki]]",
    ],
    cy=[
        "Richey Edwards o’r Coed-duon a ysgrifennodd eiriau’r Manic Street Preachers, band ei ffrindiau ysgol. Yn glyfar, yn ddarllengar ac yn huawdl, fe’i cyfrifir ymhlith telynegwyr blaenaf ei genhedlaeth, ac mae ei eiriau wedi ennill iddo ddilyniant parhaol.[[cite:pm-redw-wiki,pm-redw-cy]]",
        "|| Ganed | 22 Rhagfyr 1967, y Coed-duon[[cite:pm-redw-wiki,pm-redw-cy]]",
        "|| Band | Manic Street Preachers, telynegwr a gitâr rhythm[[cite:pm-redw-wiki,pm-redw-cy]]",
        "|| Astudiodd | Hanes gwleidyddol, Prifysgol Cymru Abertawe[[cite:pm-redw-wiki,pm-redw-cy]]",
        "|| Gwaith enwocaf | The Holy Bible (1994)[[cite:pm-redw-wiki]]",
        "## Y Coed-duon",
        "Ganed a magwyd Richard James Edwards yn y Coed-duon, yn fab i Graham a Sherry Edwards. Cofiai ei chwaer Rachel deulu hapus iawn, a brawd mawr a fyddai, wrth iddynt fynd â’r ci am dro wedi’r ysgol, yn ei helpu gyda’i gwaith cartref ac yn tawelu ei phryderon.[[cite:pm-redw-wiki]]",
        "Yn Ysgol Gyfun Oakdale ei ffrindiau oedd Nicky Wire, Sean Moore a James Dean Bradfield, y Manic Street Preachers i fod. O 1986 i 1989 astudiodd hanes gwleidyddol yn Abertawe a graddio gyda 2:1.[[cite:pm-redw-wiki,pm-redw-cy]]",
        "## Y pedwerydd Manic",
        "Dechreuodd yn yrrwr ac yn gynorthwyydd i’r band, ac yn 1989 daeth yn bedwerydd aelod ac yn brif lefarydd iddo. Ei ddawn go iawn oedd geiriau a dylunio, a chyda Nicky Wire daeth yn brif delynegwr y band.[[cite:pm-redw-wiki]]",
        "## The Holy Bible",
        "Ar drydedd albwm y band, The Holy Bible, a ryddhawyd yn 1994, dywedir iddo ysgrifennu tua phedair rhan o bump o’r geiriau. Mae ei eiriau’n ddeallus ac yn chwilgar.[[cite:pm-redw-wiki]]",
        "## Cadw ei le",
        "Aeth ar goll ar 1 Chwefror 1995. Cadwodd ei ffrindiau ei le: ar Everything Must Go yn 1996 mae tair cân yn eiriau iddo ef yn unig, ac am flynyddoedd talodd y band chwarter eu breindaliadau i gyfrif yn ei enw.[[cite:pm-redw-wiki,pm-redw-cy]]",
        "Yn 2009 rhyddhaodd y Manic Street Preachers Journal for Plague Lovers, albwm wedi’i wneud yn gyfan gwbl o ganeuon ar y geiriau a adawodd iddynt.[[cite:pm-redw-wiki]]",
    ],
    refs=[ENCYC],
)
