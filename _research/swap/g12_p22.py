import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g12_ed import edits
F="/home/user/historyofwales/src/event_more_revival.py"
t=open(F,encoding="utf-8").read()
i=t.index('ADD["The family at Trefeca"] = dict(');j=t.index("\n])",i)
lines=t[i:j].split("\n")
def L(start):
    m=[l for l in lines if l.strip().startswith('"'+start)]
    assert len(m)==1,(start,len(m)); return m[0]
def q(s): return '    "'+s+'",'
C="g12-cadw-trefeca"; I="g12-cadw-trefecaisaf"; D="pv-harris-dwb"
edits("The family at Trefeca",[
('"## Worship three times a day"','"## A model of Christian life"'),
('"## Addoli dair gwaith y dydd"','"## Patrwm o fywyd Cristnogol"'),
(L("Trefeca, sometimes spelt"), q(f"Harris’s home was the farm of Trefeca Fawr, near Talgarth, and at Trefeca Fach he set up his ‘teulu’, his Family, as a model of Christian life and co-operation.[[cite:{C}]] He had been inspired by the Moravians, and after parting from Daniel Rowland in 1750 he came home to Trefeca.[[cite:{C}]] Buildings for the Family were put up on a large scale at Trefeca, and trades and crafts were planned to support the community.[[cite:{D}]] At one time 120 people lived there, following up to 60 crafts and trades, and from 1758 the Family had its own printing press, which worked until 1806.[[cite:{C}]]")),
(L("Mae Trefeca, a sillefir"), q(f"Fferm Trefeca Fawr, ger Talgarth, oedd cartref Harris, ac yn Nhrefeca Fach sefydlodd ei ‘deulu’, y Teulu, yn batrwm o fywyd a chydweithio Cristnogol.[[cite:{C}]] Roedd wedi’i ysbrydoli gan y Morafiaid, ac wedi ymwahanu â Daniel Rowland yn 1750 daeth adref i Drefeca.[[cite:{C}]] Codwyd adeiladau helaeth i’r Teulu yn Nhrefeca, a chynlluniwyd crefftau a galwedigaethau i gynnal y gymuned.[[cite:{D}]] Ar un adeg roedd 120 o bobl yn byw yno, yn dilyn hyd at 60 o grefftau a galwedigaethau, ac o 1758 roedd gan y Teulu ei wasg argraffu ei hun, a fu ar waith hyd 1806.[[cite:{C}]]")),
(L("Harris’s family house was enlarged"), q(f"In 1752 Madam Sidney Griffith of Cefnamlwch gave £900 to enlarge Harris’s house and to build a chapel, an infirmary, a bathhouse, a dovecote and a fishpond, and the work went ahead at once in the new ‘Modern Gothick’ style, the main building rising between 1752 and 1759; Alwyn Lloyd held that Harris was his own architect.[[cite:{C}]] Today it is listed Grade II* for its remarkable Gothick work and its place in the early history of Nonconformity.[[cite:{C}]]")),
(L("Helaethwyd tŷ teulu Harris"), q(f"Yn 1752 rhoddodd Madam Sidney Griffith o Gefnamlwch £900 i helaethu tŷ Harris ac i godi capel, clafdy, baddondy, colomendy a phwll pysgod, ac aeth y gwaith rhagddo ar unwaith yn y ‘Modern Gothick style’ newydd, gyda’r prif adeilad yn codi rhwng 1752 ac 1759; barnai Alwyn Lloyd mai Harris oedd ei bensaer ei hun.[[cite:{C}]] Heddiw mae wedi’i restru’n Radd II* am ei waith Gothig rhyfeddol a’i le yn hanes cynnar Anghydffurfiaeth.[[cite:{C}]]")),
(L("In 1768 Selina, Countess"), q(f"In 1768 Selina, Countess of Huntingdon, opened a college at Trefeca to train preachers, in Trefeca Isaf, a house of 1576 that she had leased in 1764, and George Whitefield preached at its opening.[[cite:{I}]] John Wesley came to Trefeca in 1756, 1763 and 1769.[[cite:{C}]] When the lease ran out the college moved to Cheshunt, and the old building became a farmhouse again; it is listed Grade II* for the importance of the Countess’s college to the history of Nonconformity in Wales.[[cite:{I}]]")),
(L("Yn 1768 agorodd Selina"), q(f"Yn 1768 agorodd Selina, Iarlles Huntingdon, goleg yn Nhrefeca i hyfforddi pregethwyr, yn Nhrefeca Isaf, tŷ o 1576 a gymerodd ar brydles yn 1764, a phregethodd George Whitefield yn yr agoriad.[[cite:{I}]] Daeth John Wesley i Drefeca yn 1756, 1763 ac 1769.[[cite:{C}]] Pan ddaeth y brydles i ben symudodd y coleg i Cheshunt, a throdd yr hen adeilad yn ffermdy eto; mae wedi’i restru’n Radd II* am bwysigrwydd coleg yr Iarlles i hanes Anghydffurfiaeth yng Nghymru.[[cite:{I}]]")),
(L("The college of 1842 was opened"), q(f"In 1838 the Calvinistic Methodists bought Harris’s house for a theological college, which began its work in 1842 and built the present chapel, and divinity was taught there until 1906.[[cite:{C}]]")),
(L("Cymdeithasfa’r De o’r Methodistiaid"), q(f"Yn 1838 prynodd y Methodistiaid Calfinaidd dŷ Harris ar gyfer coleg diwinyddol, a ddechreuodd ar ei waith yn 1842 ac a gododd y capel presennol, a dysgwyd diwinyddiaeth yno hyd 1906.[[cite:{C}]]")),
("Today the Howell Harris Museum at Coleg Trefeca tells the story of his life and of the Family he gathered, and it can be visited by appointment.[[cite:k7-trefeca-wiki]]",
 f"Today Coleg Trefeca is the lay training centre of the Presbyterian Church of Wales, and its museum keeps the clock from the Family’s clock tower of 1754.[[cite:{C}]]"),
("Heddiw mae Amgueddfa Howell Harris yng Ngholeg Trefeca yn adrodd hanes ei fywyd a’r Teulu a gasglodd, a gellir ymweld â hi drwy apwyntiad.[[cite:k7-trefeca-wiki]]",
 f"Heddiw mae Coleg Trefeca yn ganolfan hyfforddi lleygwyr Eglwys Bresbyteraidd Cymru, ac mae ei hamgueddfa yn cadw cloc tŵr cloc y Teulu o 1754.[[cite:{C}]]"),
])
