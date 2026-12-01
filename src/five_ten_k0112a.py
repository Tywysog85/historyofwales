"""Ten-minute top-ups, batch k0112a (1 December 2026): Gwendoline and Margaret Davies of Llandinam and Gregynog, and
Richard Vaughan, second Earl of Carbery, of Golden Grove. Lines go after the earlier write-ups (five_b20c.py for the
sisters, five_b27b.py for Carbery). Read from Amgueddfa Cymru (the Davies Sisters collection and its First World War
article), Gregynog's own history pages, Jeremy Taylor's funeral sermon for Frances, Countess of Carbery (1650) and his
dedication of Holy Dying (CCEL), the Dictionary of National Biography (1885–1900) and the 1911 Encyclopaedia Britannica
on Wikisource, the 1645 text of Milton's Ludlow masque (MITH, University of Maryland), Parks and Gardens UK and Cadw."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


def _P(key, pairs):
    ADD[key] = dict(en=[a for a, b in pairs], cy=[b for a, b in pairs])


_MW = ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru")
_GREG = ("Gregynog (Gregynog Trust)", "Gregynog (Ymddiriedolaeth Gregynog)")

# ---------------------------------------------------------------- Gwendoline and Margaret Davies
_c("tk0112a-mw-ww1", ("Museum Wales", "Amgueddfa Cymru"), "The Davies Sisters during the First World War", _MW,
   ("After Germany invaded Belgium on 4 August 1914 the family arranged for Belgian artists to come to Wales; Major "
    "Burdon-Evans, their agent, and Thomas Jones went to Belgium and gathered 91 refugees, among them George Minne, "
    "Valerius de Saedeleer and Gustave van de Woestyne and their families, who stayed in Wales for the rest of the war, "
    "largely supported by the family; the sisters volunteered through the London Committee of the French Red Cross, "
    "which sent women to run canteens at stations, hospitals and transit camps; Gwendoline was posted in July 1916 to a "
    "transit camp near Troyes, Margaret joined the canteen in June 1917 and kept journals; they were moved by the "
    "‘stoicism’ of the French soldiers; Gwendoline visited Verdun on 9–10 March 1917; purchases: February 1916, £2,350 on "
    "ten oils and a drawing by Augustus John; April 1917, a Daumier and a Carrière at Bernheim-Jeune in Paris; December "
    "1917, Renoir, Manet and Monet; February 1918, Cézanne’s The François Zola Dam (£2,500) and Provençal Landscape "
    "(£1,250), bought in Paris under ‘intermittent German bombardment’ while the canteen was closed for repairs, among the "
    "first Cézannes in a British collection; in January 1918 Margaret translated Vollard’s account of Cézanne’s life; the "
    "sisters hoped to help ex-soldiers through crafts and music, which led to the idea of Gregynog as an arts centre.",
    "Wedi i’r Almaen oresgyn Gwlad Belg ar 4 Awst 1914 trefnodd y teulu i artistiaid o Wlad Belg ddod i Gymru; aeth yr "
    "Uwchgapten Burdon-Evans, eu hasiant, a Thomas Jones i Wlad Belg a chasglu 91 o ffoaduriaid, yn eu plith George Minne, "
    "Valerius de Saedeleer a Gustave van de Woestyne a’u teuluoedd, a arhosodd yng Nghymru weddill y rhyfel, gyda’r teulu’n "
    "eu cynnal i raddau helaeth; gwirfoddolodd y chwiorydd drwy Bwyllgor Llundain y Groes Goch Ffrengig, a anfonai "
    "fenywod i redeg ffreuturau mewn gorsafoedd, ysbytai a gwersylloedd tramwy; anfonwyd Gwendoline ym mis Gorffennaf 1916 "
    "i wersyll tramwy ger Troyes, ymunodd Margaret â’r ffreutur ym mis Mehefin 1917 a chadw dyddlyfrau; cawsant eu cyffwrdd "
    "gan ddewrder tawel y milwyr Ffrengig; ymwelodd Gwendoline â Verdun ar 9–10 Mawrth 1917; prynu: Chwefror 1916, £2,350 ar "
    "ddeg llun olew a darlun gan Augustus John; Ebrill 1917, Daumier a Carrière yn oriel Bernheim-Jeune ym Mharis; Rhagfyr "
    "1917, Renoir, Manet a Monet; Chwefror 1918, The François Zola Dam (£2,500) a Provençal Landscape (£1,250) gan Cézanne, "
    "a brynwyd ym Mharis dan beledu Almaenig ysbeidiol tra oedd y ffreutur ar gau i’w drwsio, ymhlith y Cézannes cyntaf "
    "mewn casgliad Prydeinig; ym mis Ionawr 1918 cyfieithodd Margaret hanes Vollard am fywyd Cézanne; gobeithiai’r "
    "chwiorydd helpu cyn-filwyr drwy grefftau a cherddoriaeth, ac o hynny y daeth y syniad o Gregynog yn ganolfan "
    "gelfyddydau."),
   "https://museum.wales/blog/1305/The-Davies-Sisters-during-the-First-World-War/")
_c("tk0112a-mw-coll", ("Museum Wales", "Amgueddfa Cymru"), "The Davies Sisters collection", _MW,
   ("260 works bequeathed to the National Museum of Wales in 1951 and 1963, ‘completely transforming its art collection "
    "in character, quality and range’; the sisters began buying in 1908, advised by Hugh Blaker and John Witcombe; by 1924 "
    "they had formed the largest and most important collection of French Impressionist and Post-Impressionist works in "
    "the country; highlights include Renoir’s La Parisienne, Monet’s Rouen Cathedral, three Venetian views and three "
    "waterlilies, Rodin’s The Kiss, Manet, Pissarro, three Cézannes, Van Gogh’s Rain at Auvers, Millet, Daumier and "
    "Carrière; also two paintings from the workshop of Botticelli, El Greco’s The Disrobing of Christ, Richard Wilson’s "
    "View in Windsor Great Park, five oils by Turner and many works by Augustus John; their first recorded purchase was a "
    "watercolour in 1906; in 1919 they paid £1,520 for a Turner watercolour of Würzburg; works by Blake and Welsh views "
    "by Moses Griffith.",
    "260 o weithiau a gymynroddwyd i Amgueddfa Genedlaethol Cymru yn 1951 a 1963, gan weddnewid ei chasgliad celf yn "
    "llwyr o ran cymeriad, ansawdd ac ehangder; dechreuodd y chwiorydd brynu yn 1908, gyda chyngor Hugh Blaker a John "
    "Witcombe; erbyn 1924 roedd ganddynt y casgliad mwyaf a phwysicaf yn y wlad o weithiau Argraffiadol ac Ôl-Argraffiadol "
    "Ffrengig; yn eu plith La Parisienne gan Renoir, Eglwys Gadeiriol Rouen, tair golygfa o Fenis a thri llun lilïau dŵr "
    "gan Monet, The Kiss gan Rodin, Manet, Pissarro, tri Cézanne, Rain at Auvers gan Van Gogh, Millet, Daumier a Carrière; "
    "hefyd dau lun o weithdy Botticelli, The Disrobing of Christ gan El Greco, View in Windsor Great Park gan Richard "
    "Wilson, pum llun olew gan Turner a llawer o waith Augustus John; eu pryniant cyntaf a gofnodwyd oedd dyfrlliw yn 1906; "
    "yn 1919 talwyd £1,520 am ddyfrlliw Turner o Würzburg; gwaith gan Blake a golygfeydd Cymreig gan Moses Griffith."),
   "https://museum.wales/collections/art/davies-sisters/")
_c("tk0112a-greg-sisters", ("Gregynog", "Gregynog"), "The Davies sisters", _GREG,
   ("The fortune passed on Edward Davies’s early death to David, Gwendoline and Margaret, known as Gwen and Daisy; the "
    "three gave large sums to the University of Wales, founding the first Chair of International Politics at "
    "Aberystwyth, and funded hospitals and sanatoria for sufferers from tuberculosis; Hugh Blaker was the brother of the "
    "sisters’ governess; at the front they ran a canteen for French troops; they lost two cousins who were also close "
    "friends, one at Gallipoli and one in Palestine; with their friend Dora Herbert-Jones they resolved to help Welsh "
    "soldiers home from the trenches through art and music; Gwendoline: ‘Gregynog must be beautiful, but the beauty of "
    "simplicity and usefulness’; Dutch children stayed at Gregynog in 1945–46.",
    "Ar farwolaeth gynnar Edward Davies aeth y ffortiwn i David, Gwendoline a Margaret, a elwid yn Gwen a Daisy; rhoddodd "
    "y tri symiau mawr i Brifysgol Cymru, gan sefydlu’r Gadair gyntaf mewn Gwleidyddiaeth Ryngwladol yn Aberystwyth, a "
    "thalu am ysbytai a sanatoria i ddioddefwyr y diciâu; brawd i athrawes gartref y chwiorydd oedd Hugh Blaker; ar y "
    "ffrynt rhedent ffreutur i filwyr Ffrainc; collasant ddau gefnder a oedd hefyd yn gyfeillion agos, un yn Gallipoli ac "
    "un ym Mhalesteina; gyda’u cyfaill Dora Herbert-Jones penderfynasant helpu milwyr Cymru a ddôi adref o’r ffosydd drwy "
    "gelfyddyd a cherddoriaeth; Gwendoline: ‘Gregynog must be beautiful, but the beauty of simplicity and usefulness’; "
    "arhosodd plant o’r Iseldiroedd yng Ngregynog yn 1945–46."),
   "https://gregynog.org/about/the-davies-sisters/")
_c("tk0112a-greg-heritage", ("Gregynog", "Gregynog"), "Gregynog’s cultural heritage during the Davies era", _GREG,
   ("The Gregynog Choir was formed mainly from estate employees and their families; Walford Davies was Professor of "
    "Music at Aberystwyth and Director of the Welsh Council of Music, which the sisters largely funded; the Festival of "
    "Music and Poetry was conducted by Walford Davies or Sir Adrian Boult; visitors included Elgar, Vaughan Williams, "
    "Holst, George Bernard Shaw and Charlotte Shaw, and Joyce Grenfell; the Press published 42 limited-edition books "
    "‘still regarded as some of the best of their kind of the period’; its first Controller was the wood engraver Robert "
    "Maynard, and later engravers included Blair Hughes-Stanton, Gertrude Hermes and Agnes Miller Parker, with George "
    "Fisher as binder; conferences of the League of Nations Union, the Welsh National Council’s Advisory Education "
    "Committee, International Voluntary Service, Girls’ Clubs in Wales, and a Conference on Social Reconstruction for the "
    "Distressed Areas of South Wales and Monmouthshire; Stanley Baldwin visited; Thomas Jones CH was the sisters’ closest "
    "friend, founder of Coleg Harlech, and helped launch the Committee for the Encouragement of Music and the Arts.",
    "Ffurfiwyd Côr Gregynog yn bennaf o weithwyr yr ystad a’u teuluoedd; roedd Walford Davies yn Athro Cerddoriaeth yn "
    "Aberystwyth ac yn Gyfarwyddwr Cyngor Cerdd Cymru, a ariannwyd i raddau helaeth gan y chwiorydd; arweinid yr Ŵyl Gerdd "
    "a Barddoniaeth gan Walford Davies neu Syr Adrian Boult; ymhlith yr ymwelwyr roedd Elgar, Vaughan Williams, Holst, "
    "George Bernard Shaw a Charlotte Shaw, a Joyce Grenfell; cyhoeddodd y Wasg 42 o lyfrau argraffiad cyfyngedig a ystyrir "
    "o hyd ymhlith goreuon eu math yn y cyfnod; ei Rheolwr cyntaf oedd yr ysgythrwr pren Robert Maynard, ac ymhlith yr "
    "ysgythrwyr diweddarach roedd Blair Hughes-Stanton, Gertrude Hermes ac Agnes Miller Parker, gyda George Fisher yn "
    "rhwymwr; cynadleddau Undeb Cynghrair y Cenhedloedd, Pwyllgor Ymgynghorol Addysg Cyngor Cenedlaethol Cymru, "
    "Gwasanaeth Gwirfoddol Rhyngwladol, Clybiau Merched Cymru, a Chynhadledd ar Ailadeiladu Cymdeithasol i Ardaloedd "
    "Dirwasgedig De Cymru a Mynwy; ymwelodd Stanley Baldwin; Thomas Jones CH oedd cyfaill agosaf y chwiorydd, sylfaenydd "
    "Coleg Harlech, a helpodd i sefydlu’r Pwyllgor er Hybu Cerddoriaeth a’r Celfyddydau."),
   "https://gregynog.org/?p=16357")
_c("tk0112a-greg-art", ("Gregynog", "Gregynog"), "Art at Gregynog", _GREG,
   ("Hugh Blaker (1873–1936), brother of their governess Jane Blaker, steered them to French nineteenth-century "
    "Realist, Impressionist and Post-Impressionist art; Gwendoline bought James Pryde’s Rag Alley in 1914 and 22 works by "
    "Augustus John between 1916 and 1919; Margaret bought two Brangwyns in 1912; the hall was furnished with Old Masters, "
    "Impressionists, Welsh oak, Persian carpets and studio ceramics; the Press worked from workshops round the stables "
    "courtyard; Holst composed For Gregynog in July 1933; Margaret bought Gilman (1934), Sickert (1935), Vanessa Bell "
    "(1937), Christopher Wood (1938) and Ivon Hitchens (1950), and in May 1962 Spencer Gore’s Mornington Crescent for £630; "
    "Welsh-connected artists in her collection included Cedric Morris, Kyffin Williams, John Elwyn, Esther Grainger, Josef "
    "Herman, Ray Howard Jones and Ceri Richards; in 1939 the collections went to the National Library of Wales for safe "
    "keeping; from March 1940 Gregynog was a hospital and convalescent home with Gwendoline as ‘Commandant in Charge’; "
    "Margaret later sold 25 paintings to buy works by Sisley, Bonnard and Utrillo; her French paintings went on long loan "
    "to the Museum in December 1960 and October 1961; the 1963 inventory listed 396 works at Gregynog, 97 of them by "
    "Margaret herself, hung in the music room; the Museum chose works of national importance and modern British works for "
    "a touring Loan Collection; the Museum received 95 modern British and 107 French works.",
    "Cyfeiriodd Hugh Blaker (1873–1936), brawd i’w hathrawes gartref Jane Blaker, hwy at gelfyddyd Realaidd, Argraffiadol "
    "ac Ôl-Argraffiadol Ffrengig y bedwaredd ganrif ar bymtheg; prynodd Gwendoline Rag Alley gan James Pryde yn 1914 a 22 o "
    "weithiau Augustus John rhwng 1916 a 1919; prynodd Margaret ddau Brangwyn yn 1912; dodrefnwyd y plas â Hen Feistri, "
    "Argraffiadwyr, derw Cymreig, carpedi Persia a chrochenwaith stiwdio; gweithiai’r Wasg o weithdai o gwmpas buarth y "
    "stablau; cyfansoddodd Holst For Gregynog ym mis Gorffennaf 1933; prynodd Margaret Gilman (1934), Sickert (1935), "
    "Vanessa Bell (1937), Christopher Wood (1938) ac Ivon Hitchens (1950), ac ym mis Mai 1962 Mornington Crescent gan "
    "Spencer Gore am £630; ymhlith yr artistiaid â chysylltiad Cymreig yn ei chasgliad roedd Cedric Morris, Kyffin "
    "Williams, John Elwyn, Esther Grainger, Josef Herman, Ray Howard Jones a Ceri Richards; yn 1939 aeth y casgliadau i "
    "Lyfrgell Genedlaethol Cymru i’w cadw’n ddiogel; o fis Mawrth 1940 roedd Gregynog yn ysbyty ac yn gartref "
    "ymadfer, a Gwendoline yn ‘Commandant in Charge’; yn ddiweddarach gwerthodd Margaret 25 o luniau i brynu gwaith gan "
    "Sisley, Bonnard ac Utrillo; aeth ei lluniau Ffrengig ar fenthyg hir i’r Amgueddfa ym mis Rhagfyr 1960 a mis Hydref "
    "1961; rhestrodd rhestr eiddo 1963 396 o weithiau yng Ngregynog, 97 ohonynt gan Margaret ei hun, yn hongian yn yr "
    "ystafell gerdd; dewisodd yr Amgueddfa weithiau o bwys cenedlaethol a gweithiau Prydeinig modern i Gasgliad Benthyg "
    "teithiol; derbyniodd yr Amgueddfa 95 o weithiau Prydeinig modern a 107 o weithiau Ffrengig."),
   "https://gregynog.org/?p=17237")

_P("person:gwendoline-margaret-davies", [
    ("## The First Pictures and the Governess’s Brother",
     "## Y Lluniau Cyntaf a Brawd yr Athrawes"),
    ("The collection that would one day change Wales began with a single watercolour, the sisters’ first recorded "
     "purchase, in 1906. Their guide in those early years came from inside the household. Hugh Blaker, who was born in "
     "1873, was the brother of Jane Blaker, the girls’ governess, and it was he who steered them towards the French "
     "painters of the nineteenth century: the Realists first, and then the Impressionists and those who came after them."
     "[[cite:tk0112a-mw-coll,tk0112a-greg-art]]",
     "Dechreuodd y casgliad a fyddai un dydd yn newid Cymru ag un dyfrlliw, pryniant cyntaf y chwiorydd a gofnodwyd, yn "
     "1906. Daeth eu tywysydd yn y blynyddoedd cynnar hynny o’r tu mewn i’r teulu. Roedd Hugh Blaker, a aned yn 1873, yn "
     "frawd i Jane Blaker, athrawes gartref y merched, ac ef a’u cyfeiriodd at arlunwyr Ffrengig y bedwaredd ganrif ar "
     "bymtheg: y Realwyr yn gyntaf, ac yna’r Argraffiadwyr a’r rhai a ddaeth ar eu holau."
     "[[cite:tk0112a-mw-coll,tk0112a-greg-art]]"),
    ("They did not buy only from France. Margaret bought two works by Frank Brangwyn in 1912, and Gwendoline bought "
     "James Pryde’s Rag Alley in 1914. A second adviser, John Witcombe, joined Blaker, and the dealers they trusted helped "
     "them to choose. Year by year the sisters learned to trust their own eyes as well, and Margaret, a painter herself, "
     "looked at pictures as someone who knew how they were made.[[cite:tk0112a-greg-art,tk0112a-mw-coll]]",
     "Nid o Ffrainc yn unig y prynent. Prynodd Margaret ddau waith gan Frank Brangwyn yn 1912, a phrynodd Gwendoline Rag "
     "Alley gan James Pryde yn 1914. Ymunodd ail gynghorydd, John Witcombe, â Blaker, a helpodd y delwyr yr ymddiriedent "
     "ynddynt hwy i ddewis. Flwyddyn ar ôl blwyddyn dysgodd y chwiorydd ymddiried yn eu llygaid eu hunain hefyd, ac edrychai "
     "Margaret, a oedd yn arlunydd ei hun, ar luniau fel un a wyddai sut y’u gwnaed.[[cite:tk0112a-greg-art,tk0112a-mw-coll]]"),
    ("Their giving had begun before the war, too. With their brother David the sisters gave large sums to the University "
     "of Wales, founding at Aberystwyth the first Chair of International Politics, and they "
     "paid for hospitals and sanatoria for people suffering from tuberculosis, the disease that then haunted so many "
     "homes in Wales.[[cite:tk0112a-greg-sisters]]",
     "Roedd eu rhoi wedi dechrau cyn y rhyfel hefyd. Gyda’u brawd David rhoddodd y chwiorydd symiau mawr i Brifysgol "
     "Cymru, gan sefydlu yn Aberystwyth y Gadair gyntaf mewn Gwleidyddiaeth Ryngwladol, a thalu am ysbytai a "
     "sanatoria i bobl a ddioddefai o’r diciâu, yr afiechyd a flinai gynifer o gartrefi Cymru bryd hynny."
     "[[cite:tk0112a-greg-sisters]]"),
    ("## Guests From Belgium",
     "## Gwesteion o Wlad Belg"),
    ("When Germany invaded Belgium on 4 August 1914, the family moved at once. Their agent, Major Burdon-Evans, and "
     "Thomas Jones went out to Belgium and gathered ninety-one refugees to bring to Wales. Among them were the sculptor "
     "George Minne and the painters Valerius de Saedeleer and Gustave van de Woestyne, with their families, and all three "
     "stayed in Wales for the rest of the war, kept largely by the Davies family.[[cite:tk0112a-mw-ww1]]",
     "Pan oresgynnodd yr Almaen Wlad Belg ar 4 Awst 1914, symudodd y teulu ar unwaith. Aeth eu hasiant, yr Uwchgapten "
     "Burdon-Evans, a Thomas Jones allan i Wlad Belg a chasglu un ar ddeg a phedwar ugain o ffoaduriaid i’w dwyn i Gymru. "
     "Yn eu plith roedd y cerflunydd George Minne a’r arlunwyr Valerius de Saedeleer a Gustave van de Woestyne, gyda’u "
     "teuluoedd, ac arhosodd y tri yng Nghymru weddill y rhyfel, a’r teulu Davies yn eu cynnal i raddau helaeth."
     "[[cite:tk0112a-mw-ww1]]"),
    ("So in the first months of the war a small company of Belgian artists found shelter in mid and west Wales, and the "
     "sisters came to know at first hand painters and sculptors whose homeland was under occupation. It was the first of "
     "many times that the family would turn its fortune to the help of people caught in the storm of war."
     "[[cite:tk0112a-mw-ww1]]",
     "Felly ym misoedd cyntaf y rhyfel cafodd cwmni bach o artistiaid o Wlad Belg loches yng nghanolbarth a gorllewin "
     "Cymru, a daeth y chwiorydd i adnabod yn uniongyrchol arlunwyr a cherflunwyr yr oedd eu mamwlad dan law’r gelyn. Dyna’r "
     "gyntaf o lawer gwaith y byddai’r teulu’n troi ei ffortiwn i helpu pobl a ddaliwyd yn nrycin y rhyfel."
     "[[cite:tk0112a-mw-ww1]]"),
    ("## The Canteen Near Troyes",
     "## Y Ffreutur Ger Troyes"),
    ("The sisters did not stay at home. They volunteered through the London Committee of the French Red Cross, which "
     "sent women to France to run canteens at railway stations, hospitals and transit camps. In July 1916 Gwendoline was "
     "posted to a transit camp near Troyes, in Champagne, and in June 1917 Margaret joined her at the canteen there. "
     "Margaret kept journals of those months, and they tell how deeply the two were moved by the stoicism of the French "
     "soldiers and by the suffering of the refugees.[[cite:tk0112a-mw-ww1]]",
     "Nid arhosodd y chwiorydd gartref. Gwirfoddolasant drwy Bwyllgor Llundain y Groes Goch Ffrengig, a anfonai fenywod i "
     "Ffrainc i redeg ffreuturau mewn gorsafoedd rheilffordd, ysbytai a gwersylloedd tramwy. Ym mis Gorffennaf 1916 "
     "anfonwyd Gwendoline i wersyll tramwy ger Troyes, yn Champagne, ac ym mis Mehefin 1917 ymunodd Margaret â hi yn y "
     "ffreutur yno. Cadwodd Margaret ddyddlyfrau o’r misoedd hynny, ac maent yn dangos mor ddwfn y cyffyrddwyd y ddwy gan "
     "ddewrder tawel y milwyr Ffrengig a chan ddioddefaint y ffoaduriaid.[[cite:tk0112a-mw-ww1]]"),
    ("On 9 and 10 March 1917 Gwendoline went to Verdun, the city whose long defence had become the heart of France’s "
     "war, and she kept a postcard of its broken streets. The war came home to them as well, for they lost two cousins "
     "who were also close friends, one at Gallipoli and one in Palestine.[[cite:tk0112a-mw-ww1,tk0112a-greg-sisters]]",
     "Ar 9 a 10 Mawrth 1917 aeth Gwendoline i Verdun, y ddinas yr oedd ei hamddiffyn hir wedi dod yn galon i ryfel "
     "Ffrainc, a chadwodd gerdyn post o’i strydoedd drylliedig. Daeth y rhyfel adref atynt hwythau, oherwydd collasant ddau "
     "gefnder a oedd hefyd yn gyfeillion agos, un yn Gallipoli ac un ym Mhalesteina."
     "[[cite:tk0112a-mw-ww1,tk0112a-greg-sisters]]"),
    ("With their friend Dora Herbert Jones the sisters "
     "resolved that when peace came they would help the soldiers of Wales home from the trenches, "
     "widening their lives through art and music.[[cite:tk0112a-greg-sisters]]",
     "Gyda’u cyfaill Dora Herbert Jones penderfynodd y chwiorydd, pan ddôi heddwch, y byddent yn helpu milwyr Cymru a ddôi adref o’r ffosydd, gan "
     "ehangu eu bywydau drwy gelfyddyd a cherddoriaeth.[[cite:tk0112a-greg-sisters]]"),
    ("## Buying Under the Guns",
     "## Prynu Dan y Gynnau"),
    ("Their collecting did not stop for the war; it grew bolder. In February 1916 Gwendoline spent £2,350 on ten oil "
     "paintings and a drawing by Augustus John, and between 1916 and 1919 she bought twenty-two of his works in all. In "
     "April 1917 she bought a Daumier and a Carrière at the Bernheim-Jeune gallery in Paris, and in December of that year "
     "paintings by Renoir, Manet and Monet.[[cite:tk0112a-mw-ww1,tk0112a-greg-art]]",
     "Ni pheidiodd eu casglu oherwydd y rhyfel; aeth yn fwy beiddgar. Ym mis Chwefror 1916 gwariodd Gwendoline £2,350 ar "
     "ddeg llun olew a darlun gan Augustus John, a rhwng 1916 a 1919 prynodd ddau ar hugain o’i weithiau i gyd. Ym mis "
     "Ebrill 1917 prynodd Daumier a Carrière yn oriel Bernheim-Jeune ym Mharis, ac ym mis Rhagfyr y flwyddyn honno luniau "
     "gan Renoir, Manet a Monet.[[cite:tk0112a-mw-ww1,tk0112a-greg-art]]"),
    ("Her most important purchases came in February 1918. The canteen at Troyes had closed for repairs, and Gwendoline "
     "was in Paris on Red Cross business while the city lay under intermittent German bombardment. There she bought two "
     "paintings by Cézanne: The François Zola Dam, painted about 1879, for £2,500, and Provençal Landscape, of about "
     "1887–8, which probably shows the painter’s family property near Aix-en-Provence, for £1,250. They were among the "
     "first works by Cézanne to enter a British collection.[[cite:tk0112a-mw-ww1]]",
     "Daeth ei phryniannau pwysicaf ym mis Chwefror 1918. Roedd y ffreutur yn Troyes ar gau i’w drwsio, ac roedd "
     "Gwendoline ym Mharis ar waith y Groes Goch tra oedd y ddinas dan beledu ysbeidiol gan yr Almaenwyr. Yno prynodd ddau "
     "lun gan Cézanne: The François Zola Dam, a beintiwyd tua 1879, am £2,500, a Provençal Landscape, o tua 1887–8, sy’n "
     "dangos eiddo teulu’r arlunydd ger Aix-en-Provence fwy na thebyg, am £1,250. Roeddent ymhlith y gweithiau cyntaf gan "
     "Cézanne i ddod i gasgliad Prydeinig.[[cite:tk0112a-mw-ww1]]"),
    ("Margaret, meanwhile, was reading her way into the painter’s world: in January 1918 she translated from the French "
     "Ambroise Vollard’s account of Cézanne’s life. In 1919 the sisters paid £1,520 for a Turner watercolour of "
     "Würzburg, and by 1924 they had gathered the largest and most important collection of French Impressionist and "
     "Post-Impressionist art in the country.[[cite:tk0112a-mw-ww1,tk0112a-mw-coll]]",
     "Yn y cyfamser roedd Margaret yn darllen ei ffordd i fyd yr arlunydd: ym mis Ionawr 1918 cyfieithodd o’r Ffrangeg "
     "hanes Ambroise Vollard am fywyd Cézanne. Yn 1919 talodd y chwiorydd £1,520 am ddyfrlliw gan Turner o Würzburg, ac "
     "erbyn 1924 roeddent wedi casglu’r casgliad mwyaf a phwysicaf yn y wlad o gelfyddyd Argraffiadol ac Ôl-Argraffiadol "
     "Ffrengig.[[cite:tk0112a-mw-ww1,tk0112a-mw-coll]]"),
    ("## The Beauty of Simplicity and Usefulness",
     "## Prydferthwch Symlrwydd a Defnyddioldeb"),
    ("The hopes born at Troyes shaped Gregynog. The sisters meant it to be a place where men home from the war could "
     "learn crafts and hear music, and Gwendoline set out its spirit in one line: ‘Gregynog must be beautiful, but the "
     "beauty of simplicity and usefulness.’ The hall was made modern and furnished with a rare mixture of Old Masters "
     "and Impressionists, Welsh oak, Persian carpets and studio pottery.[[cite:tk0112a-greg-sisters,tk0112a-greg-art]]",
     "Lluniodd y gobeithion a aned yn Troyes Gregynog. Bwriad y chwiorydd oedd iddo fod yn lle y gallai dynion a ddaeth "
     "adref o’r rhyfel ddysgu crefftau a chlywed cerddoriaeth, a mynegodd Gwendoline ei ysbryd mewn un frawddeg: "
     "‘Gregynog must be beautiful, but the beauty of simplicity and usefulness.’ Moderneiddiwyd y plas a’i ddodrefnu â "
     "chymysgedd prin o Hen Feistri ac Argraffiadwyr, derw Cymreig, carpedi Persia a chrochenwaith stiwdio."
     "[[cite:tk0112a-greg-sisters,tk0112a-greg-art]]"),
    ("Visitors met the pictures as part of daily life. Renoir’s Blue Lady hung in the front hall, and Monet’s Water "
     "Lilies and a group of Cézannes hung in the Music Room. The choir that sang beneath them was drawn mainly from the "
     "people who worked on the estate and their families, so that farm workers and gardeners of Tregynon sang in a room "
     "hung with the treasures of modern French art.[[cite:tk0112a-greg-heritage,tk0112a-greg-sisters]]",
     "Cyfarfyddai ymwelwyr â’r lluniau yn rhan o fywyd bob dydd. Hongiai’r Foneddiges Las gan Renoir yn y cyntedd, a "
     "Lilïau Dŵr Monet a grŵp o luniau Cézanne yn yr Ystafell Gerdd. Daeth y côr a ganai danynt yn bennaf o blith y bobl a "
     "weithiai ar yr ystad a’u teuluoedd, fel bod gweision fferm a garddwyr Tregynon yn canu mewn ystafell yn "
     "llawn trysorau celfyddyd fodern Ffrainc.[[cite:tk0112a-greg-heritage,tk0112a-greg-sisters]]"),
    ("The festivals were conducted by Walford Davies or by Sir Adrian Boult, and the guests at Gregynog included George "
     "Bernard Shaw and his wife Charlotte and the young Joyce Grenfell. Gustav Holst wrote a piece called For Gregynog "
     "there in July 1933.[[cite:tk0112a-greg-heritage,tk0112a-greg-art]]",
     "Arweinid y gwyliau gan Walford Davies neu gan Syr Adrian Boult, ac ymhlith y gwesteion yng Ngregynog roedd George "
     "Bernard Shaw a’i wraig Charlotte a’r Joyce Grenfell ifanc. Ysgrifennodd Gustav Holst ddarn o’r enw For Gregynog yno ym "
     "mis Gorffennaf 1933.[[cite:tk0112a-greg-heritage,tk0112a-greg-art]]"),
    ("## Engravers, Binders and Conferences",
     "## Ysgythrwyr, Rhwymwyr a Chynadleddau"),
    ("The Press worked from workshops round the stable courtyard. Its first Controller was the wood engraver Robert "
     "Maynard, and after him came engravers of the first rank, Blair Hughes-Stanton, Gertrude Hermes and Agnes Miller "
     "Parker, while George Fisher bound the books. Their forty-two titles are still counted among the finest books of "
     "their kind in their time.[[cite:tk0112a-greg-art,tk0112a-greg-heritage]]",
     "Gweithiai’r Wasg o weithdai o gwmpas buarth y stablau. Ei Rheolwr cyntaf oedd yr ysgythrwr pren Robert Maynard, ac ar "
     "ei ôl daeth ysgythrwyr o’r radd flaenaf, Blair Hughes-Stanton, Gertrude Hermes ac Agnes Miller Parker, tra rhwymai "
     "George Fisher y llyfrau. Cyfrifir eu dau a deugain o deitlau o hyd ymhlith llyfrau gorau eu math yn eu cyfnod."
     "[[cite:tk0112a-greg-art,tk0112a-greg-heritage]]"),
    ("The house also became a place where the future of Wales was talked over. In the 1920s and 1930s, when Welsh "
     "affairs were still handled in London and Wales had no capital city, Gregynog gave the nation a meeting ground. The "
     "League of Nations Union met there, the cause dearest to their brother David, together with the Advisory Education "
     "Committee of the Welsh National Council, International Voluntary Service and the Girls’ Clubs of Wales.[[cite:tk0112a-greg-heritage]]",
     "Daeth y tŷ hefyd yn lle i drafod dyfodol Cymru. Yn y 1920au a’r 1930au, pan oedd materion Cymru’n dal i gael eu trin "
     "yn Llundain a Chymru heb brifddinas, rhoddodd Gregynog fan cyfarfod i’r genedl. Cyfarfu Undeb Cynghrair y Cenhedloedd "
     "yno, yr achos anwylaf gan eu brawd David, ynghyd â Phwyllgor Ymgynghorol Addysg Cyngor Cenedlaethol Cymru, Gwasanaeth "
     "Gwirfoddol Rhyngwladol a Chlybiau Merched Cymru.[[cite:tk0112a-greg-heritage]]"),
    ("In the hard years of the Depression a Conference on Social Reconstruction for the Distressed Areas of South Wales "
     "and Monmouthshire gathered there too, and the Prime Minister, Stanley Baldwin, came to Gregynog. Behind much of this "
     "stood Thomas Jones, the sisters’ closest friend, who founded Coleg Harlech and later helped to launch the Committee "
     "for the Encouragement of Music and the Arts, from which the Arts Council of Great Britain grew.[[cite:tk0112a-greg-heritage]]",
     "Ym mlynyddoedd caled y Dirwasgiad ymgasglodd Cynhadledd ar Ailadeiladu Cymdeithasol i Ardaloedd Dirwasgedig De "
     "Cymru a Mynwy yno hefyd, a daeth y Prif Weinidog, Stanley Baldwin, i Gregynog. Y tu ôl i lawer o hyn safai Thomas "
     "Jones, cyfaill agosaf y chwiorydd, a sefydlodd Goleg Harlech ac a helpodd yn ddiweddarach i sefydlu’r Pwyllgor er Hybu "
     "Cerddoriaeth a’r Celfyddydau, a dyfodd yn Gyngor Celfyddydau Prydain Fawr.[[cite:tk0112a-greg-heritage]]"),
    ("## Gregynog in the Second War",
     "## Gregynog yn yr Ail Ryfel"),
    ("When war came again in 1939 the sisters sent their most valuable pictures to the National Library of Wales at "
     "Aberystwyth for safe keeping. From March 1940 Gregynog itself became a hospital and convalescent home, and "
     "Gwendoline, who had served the wounded of France a generation before, took charge of it as its Commandant."
     "[[cite:tk0112a-greg-art]]",
     "Pan ddaeth rhyfel eto yn 1939 anfonodd y chwiorydd eu lluniau gwerthfawrocaf i Lyfrgell Genedlaethol Cymru yn "
     "Aberystwyth i’w cadw’n ddiogel. O fis Mawrth 1940 daeth Gregynog ei hun yn ysbyty ac yn gartref ymadfer, a "
     "Gwendoline, a fu’n gwasanaethu clwyfedigion Ffrainc genhedlaeth ynghynt, a ofalai amdano fel ei Bennaeth."
     "[[cite:tk0112a-greg-art]]"),
    ("When the fighting ended the house opened its doors once more, this time to children from the Netherlands, who "
     "stayed at Gregynog in 1945 and 1946. The sisters were in "
     "their sixties by then, and still giving.[[cite:tk0112a-greg-sisters]]",
     "Pan ddaeth yr ymladd i ben agorodd y tŷ ei ddrysau unwaith eto, y tro hwn i blant o’r Iseldiroedd, a arhosodd yng "
     "Ngregynog yn 1945 a 1946. Roedd y chwiorydd yn eu chwedegau erbyn hynny, ac yn dal i roi."
     "[[cite:tk0112a-greg-sisters]]"),
    ("## Miss Daisy’s Modern Pictures",
     "## Lluniau Modern Miss Daisy"),
    ("Margaret’s own taste carried the collection into the twentieth century. She bought Harold Gilman in 1934, Walter "
     "Sickert in 1935, Vanessa Bell in 1937, Christopher Wood in 1938 and Ivon Hitchens in 1950, and in May 1962, the "
     "year before her death, she paid £630 for Spencer Gore’s Mornington Crescent.[[cite:tk0112a-greg-art]]",
     "Cariodd chwaeth Margaret ei hun y casgliad i’r ugeinfed ganrif. Prynodd Harold Gilman yn 1934, Walter Sickert yn "
     "1935, Vanessa Bell yn 1937, Christopher Wood yn 1938 ac Ivon Hitchens yn 1950, ac ym mis Mai 1962, y flwyddyn cyn ei "
     "marw, talodd £630 am Mornington Crescent gan Spencer Gore.[[cite:tk0112a-greg-art]]"),
    ("Above all she bought the painters of Wales and those who had made Wales their home: Cedric Morris, Kyffin "
     "Williams, John Elwyn, Esther Grainger, Josef Herman, Ray Howard Jones and Ceri Richards. To widen the French "
     "collection she sold twenty-five paintings and bought works by Sisley, Bonnard and Utrillo with the money, and in "
     "December 1960 and October 1961 she sent her French pictures to the National Museum on long loan, so that the "
     "public could see them in her lifetime.[[cite:tk0112a-greg-art]]",
     "Yn anad dim prynodd arlunwyr Cymru a’r rhai a wnaeth Gymru’n gartref iddynt: Cedric Morris, Kyffin Williams, John "
     "Elwyn, Esther Grainger, Josef Herman, Ray Howard Jones a Ceri Richards. I ehangu’r casgliad Ffrengig gwerthodd bump ar "
     "hugain o luniau a phrynu gwaith gan Sisley, Bonnard ac Utrillo â’r arian, ac ym mis Rhagfyr 1960 a mis Hydref 1961 "
     "anfonodd ei lluniau Ffrengig i’r Amgueddfa Genedlaethol ar fenthyg hir, fel y gallai’r cyhoedd eu gweld yn ystod ei "
     "hoes.[[cite:tk0112a-greg-art]]"),
    ("When the pictures at Gregynog were listed after her death in 1963 there were 396 of them, and ninety-seven were "
     "Margaret’s own paintings, hanging in the Music Room where the festivals had been held. The Museum chose the works "
     "of national importance, and the modern British pictures went to form a Loan Collection that toured Wales, just as "
     "she had planned.[[cite:tk0112a-greg-art,f20c-dwb-margaret]]",
     "Pan restrwyd y lluniau yng Ngregynog wedi ei marw yn 1963 roedd 396 ohonynt, a naw deg a saith ohonynt yn waith "
     "Margaret ei hun, yn hongian yn yr Ystafell Gerdd lle cynhaliwyd y gwyliau. Dewisodd yr Amgueddfa’r gweithiau o bwys "
     "cenedlaethol, ac aeth y lluniau Prydeinig modern i ffurfio Casgliad Benthyg a deithiodd drwy Gymru, yn union fel y "
     "bwriadodd hi.[[cite:tk0112a-greg-art,f20c-dwb-margaret]]"),
    ("!! buil-national-museum", "!! buil-national-museum"),
    ("## Two Hundred and Sixty Works for Wales",
     "## Dau Gant a Thrigain o Weithiau i Gymru"),
    ("Together the two bequests, of 1951 and 1963, brought 260 works to the National Museum, and in the Museum’s own "
     "words they completely transformed its art collection in character, quality and range. Besides the Blue Lady and "
     "Rain at Auvers they include Monet’s Rouen Cathedral, three of his views of Venice and three Waterlilies, Rodin’s "
     "The Kiss, works by Manet and Pissarro, three Cézannes, and many by Millet, Daumier and Carrière.[[cite:tk0112a-mw-coll]]",
     "Gyda’i gilydd daeth y ddwy gymynrodd, yn 1951 a 1963, â 260 o weithiau i’r Amgueddfa Genedlaethol, ac yng ngeiriau’r "
     "Amgueddfa ei hun gweddnewidiasant ei chasgliad celf yn llwyr o ran cymeriad, ansawdd ac ehangder. Ar wahân i’r "
     "Foneddiges Las a Rain at Auvers maent yn cynnwys Eglwys Gadeiriol Rouen gan Monet, tair o’i olygfeydd o Fenis a thri "
     "llun Lilïau Dŵr, The Kiss gan Rodin, gweithiau gan Manet a Pissarro, tri Cézanne, a llawer gan Millet, Daumier a "
     "Carrière.[[cite:tk0112a-mw-coll]]"),
    ("The gift reached back far beyond France: two paintings from the workshop of Botticelli, El Greco’s The Disrobing of "
     "Christ, five oil paintings by Turner, and Richard Wilson’s View in Windsor Great Park by the great painter of "
     "Penegoes. Among the works on paper are a drawing by Blake and views of Wales by Moses Griffith.[[cite:tk0112a-mw-coll]]",
     "Cyrhaeddai’r rhodd ymhell y tu hwnt i Ffrainc: dau lun o weithdy Botticelli, The Disrobing of Christ gan El Greco, "
     "pum llun olew gan Turner, a View in Windsor Great Park gan Richard Wilson, arlunydd mawr Penegoes. Ymhlith y "
     "gweithiau ar bapur mae darlun gan Blake a golygfeydd o Gymru gan Moses Griffith.[[cite:tk0112a-mw-coll]]"),
    ("So the work that began with one watercolour in 1906, and was carried on through war, canteen and hospital, ended "
     "in the galleries of Cathays Park, where anyone in Wales may walk in free and stand before the Blue Lady. The "
     "granddaughters of the Top Sawyer gave their nation not only pictures but the habit of expecting the best, and "
     "Wales has been richer for it ever since.[[cite:tk0112a-mw-coll,tk0112a-greg-sisters]]",
     "Felly daeth y gwaith a ddechreuodd ag un dyfrlliw yn 1906, ac a barhaodd drwy ryfel, ffreutur ac ysbyty, i ben yn "
     "orielau Parc Cathays, lle gall unrhyw un yng Nghymru gerdded i mewn yn rhad ac am ddim a sefyll o flaen y Foneddiges "
     "Las. Rhoddodd wyresau’r Top Sawyer i’w cenedl nid yn unig luniau ond yr arfer o ddisgwyl y gorau, ac mae Cymru wedi "
     "bod yn gyfoethocach o’r herwydd byth oddi ar hynny.[[cite:tk0112a-mw-coll,tk0112a-greg-sisters]]"),
])

# ---------------------------------------------------------------- Richard Vaughan, second Earl of Carbery
_c("tk0112a-taylor-sermon", ("Taylor, 1650", "Taylor, 1650"),
   "A Funeral Sermon, Preached at the Obsequies of the Right Honble and most virtuous Lady, the Lady Frances, Countess of Carbery",
   ("Jeremy Taylor (London: R. Royston, 1650); EarlyPrint text A63941 via Distant Reader",
    "Jeremy Taylor (Llundain: R. Royston, 1650); testun EarlyPrint A63941 drwy Distant Reader"),
   ("She ‘deceased October the 9th. 1650. at her House Golden-Grove in Carmarthen-shire’; the dedication to ‘Richard Lord "
    "Vaughan, Earl of Carbery, Baron of Emlim and Molinger, Knight of the honourable Order of the Bath’ calls her ‘a woman "
    "fit to converse with Angels, and Apostles, with Saints and Martyrs’; the text is 2 Samuel 14:14; she ‘was married "
    "young’; she would say that her lord ‘called her to her devotions, he encouraged her good inclinations, he directed "
    "her piety, he invited her with good books’; a great reader of Scripture and of sermons, she had planned a large book "
    "of religion; as a mother ‘kind and severe, careful and prudent, very tender, and not at all fond’; ‘of a most noble "
    "and charitable soul’, so free in giving ‘that she would not stay to hear herself thanked’; ‘in her house a comfort "
    "to her dearest Lord, a Guide to her Children, a Rule to her Servants, an example to all’.",
    "Bu farw ‘October the 9th. 1650. at her House Golden-Grove in Carmarthen-shire’; mae’r cyflwyniad i ‘Richard Lord "
    "Vaughan, Earl of Carbery, Baron of Emlim and Molinger, Knight of the honourable Order of the Bath’ yn ei galw’n wraig "
    "gymwys i ymddiddan ag angylion, apostolion, saint a merthyron; y testun yw 2 Samuel 14:14; priodwyd hi’n ifanc; "
    "dywedai fod ei harglwydd yn ei galw at ei defosiynau, yn annog ei thueddiadau da, yn cyfeirio ei duwioldeb ac yn ei "
    "gwahodd â llyfrau da; darllenai’r Ysgrythur a phregethau’n helaeth, a bwriadai lunio llyfr mawr o grefydd; fel mam "
    "roedd yn garedig ac yn llym, yn ofalus a doeth, yn dyner iawn ond heb ei difetha hwy; o enaid bonheddig ac elusengar "
    "iawn, mor hael fel na arhosai i glywed diolch; yn ei thŷ yn gysur i’w harglwydd, yn arweinydd i’w phlant, yn rheol i’w "
    "gweision ac yn esiampl i bawb."),
   "https://distantreader.org/stacks/earlyprint/txt/A63941.txt")
_c("tk0112a-taylor-hd", ("Taylor, Holy Dying", "Taylor, Holy Dying"),
   "The Rule and Exercises of Holy Dying: the dedication to Richard, Earl of Carbery",
   ("Jeremy Taylor (1651); Christian Classics Ethereal Library", "Jeremy Taylor (1651); Christian Classics Ethereal Library"),
   ("‘It is your dear Lady’s anniversary, and she deserved the biggest honour, and the longest memory’; ‘she knew how to "
    "live rarely well, and she desired to know how to die; and God taught her by an experiment’; ‘This book was intended "
    "first to minister to her piety’; ‘my being quiet I owe to your interest, much of my support to your bounty, and many "
    "other collateral comforts I derive from your favour and nobleness’.",
    "‘It is your dear Lady’s anniversary, and she deserved the biggest honour, and the longest memory’; gwyddai sut i fyw’n "
    "rhagorol, a dymunai wybod sut i farw, a dysgodd Duw hi drwy brofiad; bwriadwyd y llyfr hwn yn gyntaf i wasanaethu ei "
    "duwioldeb hi; ‘my being quiet I owe to your interest, much of my support to your bounty, and many other collateral "
    "comforts I derive from your favour and nobleness’."),
   "https://ccel.org/ccel/taylor/holy_dying.ii.html")
_c("tk0112a-taylor-life", ("Life of Bishop Taylor", "Bywyd yr Esgob Taylor"),
   "A Sketch of the Life and Times of Bishop Taylor (prefixed to Holy Living)",
   ("Christian Classics Ethereal Library", "Christian Classics Ethereal Library"),
   ("Taylor was taken prisoner when the Royalists were defeated at Cardigan (the sketch prints ‘February 1744’); with Nicholson and Wyatt he "
    "began a school at ‘Lanhangel, in Wales’, which ‘produced some profit, and even obtained some distinction’; he "
    "‘found a new patron in Vaughan, Earl of Carbery’, and ‘under the roof and in the immediate neighbourhood of this "
    "great family, Taylor delivered his yearly course of sermons’; in these years he wrote the Liberty of Prophesying, "
    "with no library but his memory and his Bible, the Apology for set Forms of Liturgy and the Life of Christ; Holy "
    "Living was written for the first Lady Carbery and dedicated to her husband; in 1654 his catechism was republished "
    "as the Golden Grove ‘in compliment to the Earl of Carbery’; in 1654 he was briefly held in Chepstow Castle; Lord "
    "Vaughan’s later wife was Alice, eleventh daughter of John Egerton, first Earl of Bridgwater, ‘the Lady in Comus’.",
    "Daliwyd Taylor yn garcharor pan drechwyd gwŷr y brenin yn Aberteifi (mae’r braslun yn argraffu ‘February 1744’); gyda Nicholson a Wyatt "
    "dechreuodd ysgol yn ‘Lanhangel, in Wales’, a ddaeth ag elw a pheth enw iddo; cafodd noddwr newydd yn Vaughan, Iarll "
    "Carbery, a than do’r teulu mawr hwn ac yn ei gymdogaeth agos traddodai ei gwrs blynyddol o bregethau; yn y "
    "blynyddoedd hyn ysgrifennodd y Liberty of Prophesying, heb lyfrgell ond ei gof a’i Feibl, yr Apology for set Forms of "
    "Liturgy a Bywyd Crist; ysgrifennwyd Holy Living i’r Arglwyddes Carbery gyntaf a’i gyflwyno i’w gŵr; yn 1654 "
    "ailgyhoeddwyd ei gatecism fel y Golden Grove er anrhydedd i Iarll Carbery; yn 1654 fe’i daliwyd am gyfnod byr yng "
    "Nghastell Cas-gwent; gwraig ddiweddarach yr Arglwydd Vaughan oedd Alice, unfed ferch ar ddeg John Egerton, Iarll "
    "cyntaf Bridgwater, ‘the Lady in Comus’."),
   "https://ccel.org/ccel/taylor/holy_living/holy_living.ii.html")
_c("tk0112a-dnb-vaughan", ("DNB, 1899", "DNB, 1899"), "Vaughan, Richard (1600?–1686)",
   ("Daniel Lleufer Thomas, Dictionary of National Biography, 1885–1900, vol. 58; Wikisource",
    "Daniel Lleufer Thomas, Dictionary of National Biography, 1885–1900, cyf. 58; Wikisource"),
   ("Created at Oxford on 25 October 1643 an English peer as Baron Vaughan of Emlyn in Carmarthenshire; lieutenant-general "
    "of the king’s forces in the three western counties and governor of Milford; for many years gave hospitable shelter "
    "to Jeremy Taylor at Golden Grove, where Taylor wrote Holy Living, Holy Dying and the manual of devotions called "
    "Golden Grove (1655); after the Restoration lord president of the court of the Marches at Ludlow and, by virtue of "
    "that office, lord lieutenant of all the counties of Wales, until 1672; he made Samuel Butler his secretary and "
    "steward of Ludlow Castle, where Butler probably wrote the first part of Hudibras; married thirdly, in July 1652, Lady "
    "Alice Egerton, who had played the Lady in the Ludlow masque; died 3 December 1686.",
    "Fe’i crewyd yn Rhydychen ar 25 Hydref 1643 yn arglwydd yn Lloegr, yn Farwn Vaughan o Emlyn yn sir Gaerfyrddin; "
    "is-gadfridog lluoedd y brenin yn y tair sir orllewinol a llywodraethwr Aberdaugleddau; am flynyddoedd lawer rhoddodd "
    "loches groesawgar i Jeremy Taylor yn y Gelli Aur, lle ysgrifennodd Taylor Holy Living, Holy Dying a’r llawlyfr "
    "defosiwn Golden Grove (1655); wedi’r Adferiad yn arglwydd lywydd llys y Gororau yn Llwydlo ac, yn rhinwedd y swydd "
    "honno, yn arglwydd raglaw holl siroedd Cymru, hyd 1672; gwnaeth Samuel Butler yn ysgrifennydd iddo ac yn stiward "
    "Castell Llwydlo, lle ysgrifennodd Butler ran gyntaf Hudibras fwy na thebyg; priododd yn drydydd, ym mis Gorffennaf "
    "1652, yr Arglwyddes Alice Egerton, a fu’n chwarae’r Foneddiges ym masg Llwydlo; bu farw 3 Rhagfyr 1686."),
   "https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/Vaughan,_Richard_(1600%3F-1686)")
_c("tk0112a-eb-butler", ("EB, 1911", "EB, 1911"), "Butler, Samuel (poet)",
   ("Encyclopaedia Britannica, 11th edition (1911); Wikisource", "Encyclopaedia Britannica, 11eg argraffiad (1911); Wikisource"),
   ("At the Restoration Butler ‘was appointed secretary to Richard Vaughan, 2nd earl of Carbery, lord president of the "
    "principality of Wales’, who made him steward of Ludlow Castle, ‘an office which he held from January 1661 to "
    "January 1662’; the first genuine edition of Hudibras, the First Part, appeared early in 1663; the second part was "
    "printed in 1664 and the third in 1678.",
    "Wedi’r Adferiad penodwyd Butler yn ysgrifennydd i Richard Vaughan, ail iarll Carbery, arglwydd lywydd tywysogaeth "
    "Cymru, a’i gwnaeth yn stiward Castell Llwydlo, swydd a ddaliodd o Ionawr 1661 hyd Ionawr 1662; ymddangosodd yr "
    "argraffiad dilys cyntaf o Hudibras, y Rhan Gyntaf, yn gynnar yn 1663; argraffwyd yr ail ran yn 1664 a’r drydedd yn "
    "1678."),
   "https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Butler,_Samuel_(poet)")
_c("tk0112a-comus", ("Milton, 1645", "Milton, 1645"), "A Mask of the same Author Presented at Ludlow-Castle, 1634 (1645 text)",
   ("John Milton, Poems (1645); Comus: a digital edition, Maryland Institute for Technology in the Humanities",
    "John Milton, Poems (1645); Comus: argraffiad digidol, Maryland Institute for Technology in the Humanities"),
   ("‘At Ludlow-Castle, 1634’; the chief persons who presented it were the Lord Bracly, Mr Thomas Egerton his brother, "
    "and the Lady Alice Egerton; the persons of the masque are the attendant Spirit, Comus with his crew, the Lady, the "
    "First and Second Brothers, and Sabrina the Nymph.",
    "‘At Ludlow-Castle, 1634’; y prif rai a’i cyflwynodd oedd yr Arglwydd Bracly, Mr Thomas Egerton ei frawd, a’r "
    "Arglwyddes Alice Egerton; cymeriadau’r masg yw’r Ysbryd gwarcheidiol, Comus a’i griw, y Foneddiges, y Brawd Cyntaf a’r "
    "Ail Frawd, a Sabrina’r Nymff."),
   "https://archive.mith.umd.edu/comus/1645.htm")
_c("tk0112a-pg-golden", ("Parks & Gardens UK", "Parks & Gardens UK"), "Golden Grove, Dryslwyn",
   ("Parks and Gardens UK, drawing on the Cadw Register of Parks and Gardens of Special Historic Interest in Wales, PGW(Dy)10(CAM), Grade II*",
    "Parks and Gardens UK, yn seiliedig ar Gofrestr Cadw o Barciau a Gerddi o Ddiddordeb Hanesyddol Arbennig yng Nghymru, PGW(Dy)10(CAM), Gradd II*"),
   ("The lake and the canal probably date to the mid-17th century; good formal terraces; a walled garden associated with "
    "an earlier house; a 1773 perspective view by M. Williams, ‘A perspective view of Golden Grove in Carmarthenshire, the "
    "seat of Richard Vaughan Esq.’; the present Tudor Gothic house by Jeffry Wyatville, 1825–31; an outstanding "
    "arboretum of the Victorian house; many ancient trees; much of the grounds open as Gelli Aur Country Park.",
    "Mae’r llyn a’r gamlas yn perthyn i ganol yr 17eg ganrif fwy na thebyg; terasau ffurfiol da; gardd furiog yn perthyn i "
    "dŷ cynharach; golygfa bersbectif gan M. Williams yn 1773, ‘A perspective view of Golden Grove in Carmarthenshire, the "
    "seat of Richard Vaughan Esq.’; y tŷ Gothig Tuduraidd presennol gan Jeffry Wyatville, 1825–31; coedardd ragorol y tŷ "
    "Fictoraidd; llawer o hen goed; llawer o’r tiroedd ar agor fel Parc Gwledig Gelli Aur."),
   "https://www.parksandgardens.org/places/golden-grove-dryslwyn")
_c("tk0112a-cadw-mansion", ("Cadw listed building record", "Cofnod adeilad rhestredig Cadw"),
   "Golden Grove Mansion, Llanfihangel Aberbythych (Grade II*)",
   ("Cadw, listed building record (as published by British Listed Buildings)",
    "Cadw, cofnod adeilad rhestredig (fel y’i cyhoeddwyd gan British Listed Buildings)"),
   ("The old mansion, which had been the seat of the Vaughan family, stood near the site of the present-day Garden "
    "Cottage; only its garden wall, separately listed, now survives.",
    "Safai’r hen blasty, a fu’n gartref i’r teulu Vaughan, yn ymyl safle Garden Cottage heddiw; dim ond mur ei ardd, sydd "
    "wedi’i restru ar wahân, sydd wedi goroesi."),
   "https://britishlistedbuildings.co.uk/300010926-golden-grove-mansion-llanfihangel-aberbythych")

_P("person:richard-vaughan-carbery", [
    ("## Baron Vaughan of Emlyn",
     "## Barwn Vaughan o Emlyn"),
    ("The king knew what he owed to the lord of Golden Grove. As well as making him lieutenant-general of his forces in "
     "the three western counties and governor of Milford, Charles I gave Carbery a peerage of England. On 25 October 1643, "
     "at the king’s wartime court in Oxford, he was created Baron Vaughan of Emlyn, taking his new title from Emlyn in "
     "the Teifi valley, on the northern edge of Carmarthenshire.[[cite:tk0112a-dnb-vaughan]]",
     "Gwyddai’r brenin beth oedd ei ddyled i arglwydd y Gelli Aur. Yn ogystal â’i wneud yn is-gadfridog ei luoedd yn y tair "
     "sir orllewinol ac yn llywodraethwr Aberdaugleddau, rhoddodd Siarl I i Carbery bendefigaeth yn Lloegr. Ar 25 Hydref "
     "1643, yn llys y brenin adeg y rhyfel yn Rhydychen, fe’i crewyd yn Farwn Vaughan o Emlyn, gan gymryd ei deitl newydd o "
     "Emlyn yn nyffryn Teifi, ar ffin ogleddol sir Gaerfyrddin.[[cite:tk0112a-dnb-vaughan]]"),
    ("So by the middle of the war he carried three titles from three kingdoms: an earldom of Ireland, inherited from his "
     "father, a barony of England, and a Welsh home from which they all drew their strength. Jeremy Taylor, writing to "
     "him a few years later, gave him the full style: ‘Richard Lord Vaughan, Earl of Carbery, Baron of Emlim and "
     "Molinger, Knight of the honourable Order of the Bath’.[[cite:tk0112a-taylor-sermon,tk0112a-dnb-vaughan]]",
     "Felly erbyn canol y rhyfel roedd ganddo deitlau o dair teyrnas: iarllaeth yn Iwerddon, a etifeddodd gan ei dad, "
     "barwniaeth yn Lloegr, a chartref yng Nghymru y tynnai’r cyfan eu nerth ohono. Rhoddodd Jeremy Taylor, wrth ysgrifennu "
     "ato rai blynyddoedd yn ddiweddarach, ei deitl llawn iddo: ‘Richard Lord Vaughan, Earl of Carbery, Baron of Emlim and "
     "Molinger, Knight of the honourable Order of the Bath’.[[cite:tk0112a-taylor-sermon,tk0112a-dnb-vaughan]]"),
    ("## Lady Frances",
     "## Yr Arglwyddes Frances"),
    ("At the centre of the household that sheltered Taylor stood Carbery’s second wife, Frances, the mother of his "
     "children. She had been married young, and Taylor, who knew the family well, said that her devotion to her husband "
     "shaped her whole life. She would often tell her friends, he wrote, that her lord ‘called her to her devotions, he "
     "encouraged her good inclinations, he directed her piety, he invited her with good books’.[[cite:tk0112a-taylor-sermon]]",
     "Yng nghanol y teulu a roddodd loches i Taylor safai ail wraig Carbery, Frances, mam ei blant. Fe’i priodwyd yn "
     "ifanc, a dywedodd Taylor, a adwaenai’r teulu’n dda, i’w chariad at ei gŵr lunio ei holl fywyd. Byddai’n aml yn dweud "
     "wrth ei chyfeillion, meddai, fod ei harglwydd yn ei galw at ei defosiynau, yn annog ei thueddiadau da, yn cyfeirio ei "
     "duwioldeb ac yn ei gwahodd â llyfrau da.[[cite:tk0112a-taylor-sermon]]"),
    ("She was a great reader of Scripture and of sermons, and had planned to gather a large book of religious writings "
     "for her own use. As a mother, Taylor wrote, she was ‘kind and severe, careful and prudent, very tender, and not at "
     "all fond’, and she was ‘of a most noble and charitable soul’, so generous that she would not wait to hear herself "
     "thanked. ‘She was in her house a comfort to her dearest Lord, a Guide to her Children, a Rule to her Servants, an "
     "example to all.’[[cite:tk0112a-taylor-sermon]]",
     "Darllenai’r Ysgrythur a phregethau’n helaeth, a bwriadai gasglu llyfr mawr o ysgrifeniadau crefyddol at ei defnydd ei "
     "hun. Fel mam, ysgrifennodd Taylor, roedd hi’n garedig ac yn llym, yn ofalus ac yn ddoeth, yn dyner iawn ond heb eu "
     "maldodi, ac roedd hi o enaid bonheddig ac elusengar iawn, mor hael fel na arhosai i glywed diolch iddi. ‘She was in "
     "her house a comfort to her dearest Lord, a Guide to her Children, a Rule to her Servants, an example to all.’"
     "[[cite:tk0112a-taylor-sermon]]"),
    ("Taylor saw in her a deep care for the good name of the house she had married into. She was so great a lover of "
     "the family, he wrote, that she longed to be ‘a channel of great blessings to it unto future ages’. She wanted the "
     "estate to be clear and free of any doubtful claim, and she would take nothing from the Church ‘but religion and a "
     "blessing’, so that her children would inherit only ‘health, and a fair example and a blessing’.[[cite:tk0112a-taylor-sermon]]",
     "Gwelai Taylor ynddi ofal dwfn am enw da’r teulu y priododd i mewn iddo. Roedd hi’n caru’r teulu gymaint, ysgrifennodd, "
     "nes dyheu am fod yn sianel o fendithion mawr iddo hyd oesoedd i ddod. Mynnai fod yr ystad yn glir ac yn rhydd o bob "
     "hawl amheus, ac ni chymerai ddim gan yr Eglwys ond crefydd a bendith, fel na fyddai ei phlant yn etifeddu dim ond "
     "iechyd, esiampl deg a bendith.[[cite:tk0112a-taylor-sermon]]"),
    ("Frances died at Golden Grove on 9 October 1650, still young. Taylor preached at her funeral on the text ‘For we "
     "must needs die, and are as water spilled on the ground’, and printed the sermon that same year with a letter to the "
     "grieving earl, offering him her picture ‘drawn in little and in water-colours, sullied indeed with tears’, and "
     "calling her ‘a woman fit to converse with Angels, and Apostles, with Saints and Martyrs’.[[cite:tk0112a-taylor-sermon]]",
     "Bu farw Frances yn y Gelli Aur ar 9 Hydref 1650, yn ifanc o hyd. Pregethodd Taylor yn ei hangladd ar y testun o ail lyfr Samuel am "
     "ddŵr wedi’i dywallt ar y ddaear, ac argraffodd y bregeth yr un flwyddyn gyda "
     "llythyr at yr iarll galarus, yn cynnig iddo ei llun wedi’i dynnu ‘in little and in water-colours, sullied indeed with "
     "tears’, a’i galw’n wraig gymwys i ymddiddan ag angylion ac apostolion, â saint a merthyron."
     "[[cite:tk0112a-taylor-sermon]]"),
    ("## A Book for Her Anniversary",
     "## Llyfr ar Gyfer ei Phen-blwydd Marw"),
    ("Holy Dying grew out of that loss. Taylor had first meant the book ‘to minister to her piety’, and when he sent it "
     "out in 1651 with a dedication to Carbery he wrote: ‘it is your dear Lady’s anniversary, and she deserved the "
     "biggest honour, and the longest memory’. She had known ‘how to live rarely well’, he said, and had desired to know "
     "how to die.[[cite:tk0112a-taylor-hd]]",
     "O’r golled honno y tyfodd Holy Dying. Bwriadodd Taylor y llyfr yn gyntaf i wasanaethu ei duwioldeb hi, a phan "
     "anfonodd ef allan yn 1651 gyda chyflwyniad i Carbery ysgrifennodd: ‘it is your dear Lady’s anniversary, and she "
     "deserved the biggest honour, and the longest memory’. Roedd hi wedi gwybod sut i fyw’n rhagorol, meddai, ac wedi "
     "dymuno gwybod sut i farw.[[cite:tk0112a-taylor-hd]]"),
    ("In the same letter Taylor set down plainly what the earl had done for him. ‘My being quiet I owe to your interest,’ "
     "he wrote, ‘much of my support to your bounty, and many other collateral comforts I derive from your favour and "
     "nobleness.’ Few patrons of the age were thanked in words so warm, and few earned them so well.[[cite:tk0112a-taylor-hd]]",
     "Yn yr un llythyr nododd Taylor yn blaen yr hyn a wnaeth yr iarll drosto. ‘My being quiet I owe to your interest,’ "
     "ysgrifennodd, ‘much of my support to your bounty, and many other collateral comforts I derive from your favour and "
     "nobleness.’ Ychydig o noddwyr yr oes a gafodd ddiolch mewn geiriau mor gynnes, ac ychydig a’u haeddodd cystal."
     "[[cite:tk0112a-taylor-hd]]"),
    ("## The Chaplain’s Year at Golden Grove",
     "## Blwyddyn y Caplan yn y Gelli Aur"),
    ("Taylor had come into Wales as a prisoner, taken when the king’s men were beaten at Cardigan. With "
     "two friends, Nicholson and Wyatt, he then opened a school at a place the old account calls Lanhangel, which brought "
     "him a living and some name. The parish of Golden Grove itself is Llanfihangel Aberbythych.[[cite:tk0112a-taylor-life,tk0112a-cadw-mansion]]",
     "Daethai Taylor i Gymru’n garcharor, wedi’i ddal pan drechwyd gwŷr y brenin yn Aberteifi. Gyda "
     "dau gyfaill, Nicholson a Wyatt, agorodd ysgol wedyn mewn lle a elwir yn yr hen hanes yn Lanhangel, a ddaeth â "
     "bywoliaeth a pheth enw iddo. Llanfihangel Aberbythych yw plwyf y Gelli Aur ei hun."
     "[[cite:tk0112a-taylor-life,tk0112a-cadw-mansion]]"),
    ("Then he found, in the words of his Victorian biographer, ‘a new patron in Vaughan, Earl of Carbery’, and ‘under the "
     "roof and in the immediate neighbourhood of this great family, Taylor delivered his yearly course of sermons’. Under "
     "that roof too he wrote The Liberty of Prophesying, with no library but his memory and his Bible, as well as his "
     "Apology for Set Forms of Liturgy and his life of Christ, The Great Exemplar.[[cite:tk0112a-taylor-life]]",
     "Yna cafodd, yng ngeiriau ei gofiannydd Fictoraidd, noddwr newydd yn Vaughan, Iarll Carbery, a than do’r teulu mawr "
     "hwn ac yn ei gymdogaeth agos y traddododd Taylor ei gwrs blynyddol o bregethau. Dan y to hwnnw hefyd yr ysgrifennodd "
     "The Liberty of Prophesying, heb lyfrgell ond ei gof a’i Feibl, yn ogystal â’i Apology for Set Forms of Liturgy a’i fywyd "
     "Crist, The Great Exemplar.[[cite:tk0112a-taylor-life]]"),
    ("The Liberty of Prophesying is one of the first great pleas in English for tolerance between Christians, and it was "
     "written in the peace of the Tywi valley. So the earl’s protection gave the world not only books of prayer but a "
     "book that argued that people of good will should be left free to worship as their conscience led them.[[cite:tk0112a-taylor-life,tk0112a-dnb-vaughan]]",
     "Mae The Liberty of Prophesying yn un o’r dadleuon mawr cyntaf yn Saesneg dros oddefgarwch rhwng Cristnogion, ac fe’i "
     "hysgrifennwyd yn nhawelwch dyffryn Tywi. Felly rhoddodd nawdd yr iarll i’r byd nid yn unig lyfrau gweddi ond llyfr a "
     "ddadleuai y dylid gadael pobl o ewyllys da yn rhydd i addoli fel yr arweiniai eu cydwybod hwy."
     "[[cite:tk0112a-taylor-life,tk0112a-dnb-vaughan]]"),
    ("## The Lady of the Ludlow Masque",
     "## Boneddiges Masg Llwydlo"),
    ("In July 1652 Carbery married for the third time. His bride, Lady Alice Egerton, was the eleventh daughter of John "
     "Egerton, first Earl of Bridgwater, and she brought with her a famous memory. In 1634, as a girl, "
     "she had played the Lady in John Milton’s masque, the work later called Comus, performed at Ludlow Castle in the "
     "household of her father.[[cite:tk0112a-dnb-vaughan,tk0112a-taylor-life]]",
     "Ym mis Gorffennaf 1652 priododd Carbery am y trydydd tro. Ei briodferch, yr Arglwyddes Alice Egerton, oedd unfed ferch "
     "ar ddeg John Egerton, Iarll cyntaf Bridgwater, a daeth ag atgof enwog gyda hi. Yn 1634, yn ferch ifanc, "
     "roedd wedi chwarae’r Foneddiges ym masg John Milton, y gwaith a elwid wedyn yn Comus, a berfformiwyd yng Nghastell "
     "Llwydlo ar aelwyd ei thad.[[cite:tk0112a-dnb-vaughan,tk0112a-taylor-life]]"),
    ("When Milton printed the masque in 1645 he headed it ‘Presented at Ludlow-Castle, 1634’, and named its chief "
     "performers: the Lord Brackley, his brother Mr Thomas Egerton, and the Lady Alice Egerton. Among its persons is "
     "Sabrina, the nymph of the Severn, the river that rises on Pumlumon.[[cite:tk0112a-comus]]",
     "Pan argraffodd Milton y masg yn 1645 rhoddodd y pennawd ‘Presented at Ludlow-Castle, 1634’ iddo, ac enwi ei brif "
     "berfformwyr: yr Arglwydd Brackley, ei frawd Mr Thomas Egerton, a’r Arglwyddes Alice Egerton. Ymhlith ei gymeriadau mae "
     "Sabrina, nymff Hafren, yr afon sy’n codi ar Bumlumon.[[cite:tk0112a-comus]]"),
    ("So when Carbery went to Ludlow as lord president after 1660, he went to the very castle where his wife had "
     "sung as a girl, and through that one marriage the household of Golden Grove was linked with two of the finest "
     "English writers of the age, Taylor in prose and Milton in verse.[[cite:tk0112a-dnb-vaughan,tk0112a-comus]]",
     "Felly pan aeth Carbery i Lwydlo’n arglwydd lywydd wedi 1660, aeth i’r union gastell lle "
     "canodd ei wraig yn ferch, a thrwy’r un briodas honno cysylltwyd teulu’r Gelli Aur â dau o awduron Saesneg gorau’r "
     "oes, Taylor mewn rhyddiaith a Milton mewn barddoniaeth.[[cite:tk0112a-dnb-vaughan,tk0112a-comus]]"),
    ("## Lord Lieutenant of All Wales",
     "## Arglwydd Raglaw Cymru Gyfan"),
    ("The presidency at Ludlow carried a second great office with it. By virtue of it, Carbery was lord lieutenant of "
     "every county in Wales, responsible for the militia and for the peace of the whole country, from Anglesey to Gwent. "
     "For twelve years, from 1660 to 1672, a Carmarthenshire man stood at the head of the government of Wales.[[cite:tk0112a-dnb-vaughan]]",
     "Daeth ail swydd fawr gyda’r llywyddiaeth yn Llwydlo. Yn ei rhinwedd roedd Carbery yn arglwydd raglaw pob sir yng "
     "Nghymru, yn gyfrifol am y milisia ac am heddwch y wlad gyfan, o Fôn i Went. Am ddeuddeng mlynedd, o 1660 hyd 1672, "
     "safai gŵr o sir Gaerfyrddin ar ben llywodraeth Cymru.[[cite:tk0112a-dnb-vaughan]]"),
    ("He chose his officers with an eye for talent. Samuel Butler was made his secretary and, from January 1661 to "
     "January 1662, steward of Ludlow Castle. There Butler probably wrote the first part of Hudibras, which came out early "
     "in 1663 and became the most famous comic poem of its age.[[cite:tk0112a-eb-butler,tk0112a-dnb-vaughan]]",
     "Dewisai ei swyddogion â llygad am ddawn. Gwnaed Samuel Butler yn ysgrifennydd iddo ac, o Ionawr 1661 hyd Ionawr 1662, "
     "yn stiward Castell Llwydlo. Yno, fwy na thebyg, yr ysgrifennodd Butler ran gyntaf Hudibras, a ymddangosodd yn gynnar "
     "yn 1663 ac a ddaeth y gerdd ddigrif enwocaf yn ei hoes.[[cite:tk0112a-eb-butler,tk0112a-dnb-vaughan]]"),
    ("!! cast-dryslwyn", "!! cast-dryslwyn"),
    ("## The Gardens of Gelli Aur",
     "## Gerddi’r Gelli Aur"),
    ("Carbery’s house at Golden Grove has gone, but his age has left its mark on the ground. The old mansion of the "
     "Vaughans stood near the place where Garden Cottage stands today, and only the wall of its garden survives. The lake "
     "and the long canal in the grounds probably date from the middle of the seventeenth century, the years when "
     "Carbery was lord of the estate and Taylor was his guest.[[cite:tk0112a-cadw-mansion,tk0112a-pg-golden]]",
     "Mae tŷ Carbery yn y Gelli Aur wedi diflannu, ond gadawodd ei oes ei hôl ar y tir. Safai hen blasty’r teulu Vaughan yn "
     "ymyl y fan lle saif Garden Cottage heddiw, a dim ond mur ei ardd sydd wedi goroesi. Mae’r llyn a’r gamlas hir yn y "
     "tiroedd yn perthyn i ganol yr ail ganrif ar bymtheg fwy na thebyg, y blynyddoedd pan oedd Carbery yn arglwydd yr ystad "
     "a Taylor yn westai iddo.[[cite:tk0112a-cadw-mansion,tk0112a-pg-golden]]"),
    ("The park, with its formal terraces and its ancient trees, is registered by Cadw at Grade II* as a landscape of "
     "special historic interest. A view drawn in 1773 shows ‘Golden Grove in Carmarthenshire, the seat of Richard Vaughan "
     "Esq.’, and much of the land is open to everyone today as Gelli Aur Country Park, "
     "looking out across the Tywi towards the castle of Dryslwyn.[[cite:tk0112a-pg-golden]]",
     "Mae’r parc, gyda’i derasau ffurfiol a’i hen goed, wedi’i gofrestru gan Cadw ar Radd II* yn dirwedd o ddiddordeb "
     "hanesyddol arbennig. Dengys golygfa a dynnwyd yn 1773 ‘Golden Grove in Carmarthenshire, the seat of Richard Vaughan "
     "Esq.’, ac mae llawer o’r tir ar agor i bawb heddiw fel Parc Gwledig Gelli Aur, yn edrych "
     "dros Dywi tua chastell Dryslwyn.[[cite:tk0112a-pg-golden]]"),
    ("## The Earl Remembered",
     "## Cofio’r Iarll"),
    ("Richard Vaughan died on 3 December 1686, about eighty years old. He had raised the king’s standard in the west, "
     "kept a great writer safe through the hardest years of his life, and governed Wales for twelve years from Ludlow. "
     "Taylor’s Golden Grove, named in compliment to him, carried the name of his house into homes across Britain, and "
     "through Ellis Wynne’s Cymraeg version of Holy Living the books he sheltered spoke to the Cymry in their own "
     "tongue.[[cite:tk0112a-dnb-vaughan,tk0112a-taylor-life,f27b-dwb-vaughan]]",
     "Bu farw Richard Vaughan ar 3 Rhagfyr 1686, tua phedwar ugain oed. Roedd wedi codi baner y brenin yn y gorllewin, wedi "
     "cadw awdur mawr yn ddiogel drwy flynyddoedd caletaf ei fywyd, ac wedi llywodraethu Cymru am ddeuddeng mlynedd o "
     "Lwydlo. Cariodd Golden Grove Taylor, a enwyd er anrhydedd iddo, enw ei dŷ i gartrefi ledled Prydain, a thrwy fersiwn "
     "Cymraeg Ellis Wynne o Holy Living llefarodd y llyfrau a noddodd wrth y Cymry yn eu hiaith eu hunain."
     "[[cite:tk0112a-dnb-vaughan,tk0112a-taylor-life,f27b-dwb-vaughan]]"),
    ("The hope Frances had held for the family was answered in her son. John Vaughan, the third earl, went out as "
     "governor of Jamaica in 1674 and was president of the Royal Society from 1686 to 1689, the learned society of "
     "Isaac Newton, so that the learning which had found a home at Golden Grove "
     "passed on to the next generation.[[cite:f27b-dwb-vaughan]]",
     "Atebwyd y gobaith a fu gan Frances am y teulu yn ei mab. Aeth John Vaughan, y trydydd iarll, allan yn llywodraethwr "
     "Jamaica yn 1674 a bu’n llywydd y Gymdeithas Frenhinol o 1686 hyd 1689, cymdeithas ddysgedig Isaac "
     "Newton, fel bod y dysg a gafodd gartref yn y Gelli Aur yn mynd ymlaen i’r genhedlaeth nesaf."
     "[[cite:f27b-dwb-vaughan]]"),
])
