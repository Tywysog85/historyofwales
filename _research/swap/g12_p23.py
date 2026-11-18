import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g12_ed import edits
F="/home/user/historyofwales/src/event_more_revival.py"
t=open(F,encoding="utf-8").read()
i=t.index('ADD["Iron at Merthyr"] = dict(');j=t.index("\n])",i)
lines=t[i:j].split("\n")
def L(start):
    m=[l for l in lines if l.strip().startswith('"'+start)]
    assert len(m)==1,(start,len(m)); return m[0]
def q(s): return '    "'+s+'",'
G="g12-ggat-dowlais"; P="g12-pcw-dowlais1912"
edits("Iron at Merthyr",[
('"## Nine partners"','"## The partnership of 1759"'),
('"## Naw partner"','"## Partneriaeth 1759"'),
(L("The nine partners were"), q(f"Dowlais Ironworks was founded in 1759 by a partnership headed by Isaac Wilkinson, an ironmaster from Bersham.[[cite:{G}]] In 1798 Dowlais became the first works in Merthyr Tydfil to put in steam blowing engines in place of bellows driven by waterwheels.[[cite:{G}]]")),
(L("Y naw partner oedd"), q(f"Sefydlwyd Gwaith Haearn Dowlais yn 1759 gan bartneriaeth dan arweiniad Isaac Wilkinson, meistr haearn o Bersham.[[cite:{G}]] Yn 1798 Dowlais oedd y gwaith cyntaf ym Merthyr Tudful i osod peiriannau chwythu ager yn lle meginau a yrrid gan olwynion dŵr.[[cite:{G}]]")),
(L("The furnace stood on the hillside"), q(f"In the nineteenth century Dowlais grew into the largest ironworks in the world.[[cite:{G}]] Its site is now an industrial park, where the Blast Engine House still stands and the bases of the blast furnaces lie beneath the ground.[[cite:{G}]]")),
(L("Safai’r ffwrnais ar y llethr"), q(f"Yn y bedwaredd ganrif ar bymtheg tyfodd Dowlais yn waith haearn mwyaf y byd.[[cite:{G}]] Mae ei safle bellach yn barc diwydiannol, lle saif Tŷ’r Peiriant Chwythu o hyd a lle gorwedd sylfeini’r ffwrneisi chwyth dan y ddaear.[[cite:{G}]]")),
("In 1863 a new kind of account drawn up at Dowlais, the comparison balance sheet, was the beginning of the cash-flow statement used by businesses today.[[cite:k7-dowlais-wiki]]",
 f"Rails for the Stockton and Darlington Railway were made at Dowlais in 1821, and the Big Mill of 1830 and the Little Mill of 1840 were built to roll rails for the railway age.[[cite:{G}]]"),
("Yn 1863 math newydd o gyfrif a luniwyd yn Nowlais, y fantolen gymharu, oedd dechrau’r datganiad llif arian a ddefnyddir gan fusnesau heddiw.[[cite:k7-dowlais-wiki]]",
 f"Gwnaed rheiliau Rheilffordd Stockton a Darlington yn Nowlais yn 1821, a chodwyd y Felin Fawr yn 1830 a’r Felin Fach yn 1840 i rolio rheiliau i oes y rheilffordd.[[cite:{G}]]"),
(L("In 1899 the works passed"), q(f"Under William Menelaus, general manager from 1856, Dowlais turned to steel from 1865, and in 1891 the Dowlais Company built a new steelworks at East Moors in Cardiff; in 1905, under Guest, Keen and Nettlefolds, Dowlais was given a new blast furnace plant with two American ‘Yankee’ furnaces and a new mill.[[cite:{G}]] When King George V and Queen Mary came on 27 June 1912, they entered on foot through a ‘Coal Arch’ built by the craftsmen of the works, and left by the Goat Mill gate, dressed as a triumphal arch of steel rails and sleepers.[[cite:{P}]]")),
(L("Yn 1899 aeth y gwaith i Arthur Keen"), q(f"Dan William Menelaus, rheolwr cyffredinol o 1856, troes Dowlais at ddur o 1865, ac yn 1891 cododd Cwmni Dowlais waith dur newydd yn East Moors yng Nghaerdydd; yn 1905, dan Guest, Keen and Nettlefolds, cafodd Dowlais waith ffwrneisi chwyth newydd gyda dwy ffwrnais ‘Yankee’ Americanaidd a melin newydd.[[cite:{G}]] Pan ddaeth y Brenin Siôr V a’r Frenhines Mary ar 27 Mehefin 1912, daethant i mewn ar droed drwy ‘Fwa Glo’ a godwyd gan grefftwyr y gwaith, a gadael drwy borth y Goat Mill, a wisgwyd yn fwa buddugoliaeth o reiliau a thrawstiau dur.[[cite:{P}]]")),
])
