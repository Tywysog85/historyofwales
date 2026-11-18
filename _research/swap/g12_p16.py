import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g12_ed import edits
F="/home/user/historyofwales/src/event_more_revival.py"
t=open(F,encoding="utf-8").read()
i=t.index('ADD["Barti Ddu"] = dict(');j=t.index("\n])",i)
lines=t[i:j].split("\n")
def L(start):
    m=[l for l in lines if l.strip().startswith('"'+start)]
    assert len(m)==1,(start,len(m)); return m[0]
def q(s): return '    "'+s+'",'
D="pt-barti-dwb"; W="g12-wo-barti"
ops=[
(L("Casnewydd Bach lies"), q(f"He was born in 1682 in the little village of Casnewydd Bach, near Fishguard, the son of a poor farmer, and like many of his countrymen who lived near the coast he went to sea young.[[cite:{W},{D}]]")),
(L("Mae Casnewydd Bach"), q(f"Fe’i ganed yn 1682 ym mhentref bach Casnewydd Bach, ger Abergwaun, yn fab i ffermwr tlawd, ac fel llawer o’i gydwladwyr a drigai ger yr arfordir aeth i’r môr yn ifanc.[[cite:{W},{D}]]")),
(L("He was second mate"), q(f"He was second mate of the Princess when she was taken by the Welsh pirate Howel Davis, and he was made to serve under him.[[cite:{D}]] Roberts had a name as a fine navigator, and the pirates were keen to have him.[[cite:{W}]] When Davis was killed, Roberts, who in six weeks had shown great courage and resourcefulness, was chosen captain; he accepted, saying that since he had dipped his hands in muddy water, it was better to be a commander than a common man.[[cite:{D}]] The historian Terry Breverton calls him ‘certainly the bravest pirate that ever lived’.[[cite:{W}]]")),
(L("Roedd yn ail fêt"), q(f"Roedd yn ail fêt ar y Princess pan gipiwyd hi gan y môr-leidr o Gymro Hywel Davies, a gorfu iddo wasanaethu dano.[[cite:{D}]] Roedd gan Roberts enw fel llywiwr gwych, ac roedd y môr-ladron yn awyddus i’w gael.[[cite:{W}]] Pan laddwyd Davies, dewiswyd Roberts, a oedd mewn chwe wythnos wedi dangos dewrder a dyfeisgarwch mawr, yn gapten; derbyniodd, gan ddweud, gan ei fod wedi trochi ei ddwylo mewn dŵr budr, mai gwell oedd bod yn gapten nag yn ddyn cyffredin.[[cite:{D}]] Geilw’r hanesydd Terry Breverton ef yn ‘certainly the bravest pirate that ever lived’, yn sicr y môr-leidr dewraf a fu erioed.[[cite:{W}]]")),
(L("Off Brazil"), q(f"He sailed into a fleet of 42 Portuguese ships, found out which was the richest, then boarded her and sailed her away.[[cite:{D}]] He always wore a great diamond cross that had belonged to the King of Portugal.[[cite:{W}]]")),
(L("Oddi ar Brasil"), q(f"Hwyliodd i ganol llynges o 42 o longau Portiwgal, cafodd wybod pa un oedd y gyfoethocaf, yna aeth ar ei bwrdd a hwylio i ffwrdd â hi.[[cite:{D}]] Gwisgai bob amser groes ddiemwnt fawr a fu’n eiddo i Frenin Portiwgal.[[cite:{W}]]")),
('"## Trepassey",\n    "On 21 June', '"## Newfoundland",\n    "On 21 June'),
('"## Trepassey",\n    "Ar 21 Mehefin', '"## Newfoundland",\n    "Ar 21 Mehefin'),
]
edits("Barti Ddu",ops)
t=open(F,encoding="utf-8").read()
i=t.index('ADD["Barti Ddu"] = dict(');j=t.index("\n])",i)
lines=t[i:j].split("\n")
ops=[
(L("On 21 June 1720"), q(f"In 1720 he sailed into a harbour in Newfoundland, and the crews of the twenty-two ships that lay there all abandoned them and fled.[[cite:{D},{W}]]")),
(L("Ar 21 Mehefin 1720"), q(f"Yn 1720 hwyliodd i mewn i harbwr yn Newfoundland, a ffodd criwiau’r dwy long ar hugain a oedd yno gan eu gadael.[[cite:{D},{W}]]")),
(L("Among the captains"), q(f"Among the captains of his kind, Roberts stood out for his calculated daring, and he was comparatively temperate and humane.[[cite:{D}]] He is said to have drunk only tea, and he allowed no gambling on board.[[cite:{W}]] He always dressed in red, with scarlet breeches, a red waistcoat and a scarlet plume.[[cite:{W}]] In his own day he was known as the Great Pyrate.[[cite:{W}]]")),
(L("Ymhlith capteiniaid"), q(f"Ymhlith capteiniaid o’i fath, roedd Roberts yn sefyll allan am ei feiddgarwch pwyllog, ac roedd yn gymharol gymedrol a thrugarog.[[cite:{D}]] Dywedir mai te yn unig a yfai, ac ni chaniatâi gamblo ar fwrdd ei long.[[cite:{W}]] Gwisgai goch bob amser, llodrau ysgarlad, gwasgod goch a phluen ysgarlad.[[cite:{W}]] Yn ei ddydd ei hun fe’i gelwid y Great Pyrate, y Môr-leidr Mawr.[[cite:{W}]]")),
(L("One of his finest prizes"), q(f"One of his finest prizes was a frigate-built ship of the Royal African Company, which he renamed the Royal Fortune.[[cite:{D}]] Captain Chaloner Ogle of the Royal Navy at last brought her to battle off Cape Lopez.[[cite:{D}]] Roberts fell in the fight, on 10 February 1722, and his body, in all its finery, was put overboard as he had asked.[[cite:{D}]]")),
(L("Un o’i ysbail gorau"), q(f"Un o’i ysbail gorau oedd llong o adeiladwaith ffrigad a berthynai i’r Royal African Company, a’i hailenwi’n Royal Fortune.[[cite:{D}]] O’r diwedd llwyddodd y Capten Chaloner Ogle o’r Llynges Frenhinol i’w gorfodi i frwydro gerllaw Cape Lopez.[[cite:{D}]] Syrthiodd Roberts yn yr ymladd, ar 10 Chwefror 1722, a rhoddwyd ei gorff, yn ei holl wychder, dros ochr y llong fel y gofynnodd.[[cite:{D}]]")),
(L("He has inspired many writers"), q(f"He has inspired many writers since, among them Terry Breverton, whose Black Bart Roberts, the Greatest Pirate of Them All tells his story, and in his home village he is remembered by a stone memorial.[[cite:{W}]]")),
(L("Mae wedi ysbrydoli"), q(f"Mae wedi ysbrydoli llawer o awduron ers hynny, yn eu plith Terry Breverton, sy’n adrodd ei hanes yn Black Bart Roberts, the Greatest Pirate of Them All, ac yn ei bentref genedigol fe’i cofir gan gofeb garreg.[[cite:{W}]]")),
]
edits("Barti Ddu",ops)
