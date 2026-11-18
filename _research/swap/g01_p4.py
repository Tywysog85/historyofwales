import re
F = "/home/user/historyofwales/src/person_long_britons.py"
L = open(F, encoding="utf-8").read().split("\n")
def line(n): return L[n-1]
PAIRS = []
def rep(n, new):
    PAIRS.append((line(n), new))
I = "        "
rep(128, I + '"Beli Mawr, Beli the Great, son of Manogan, stands at the head of the old Welsh tales of the Island of Britain: father of Lludd, Caswallon, Nynnio and Llefelys, and through his daughter Penarddun grandfather of Nisien and Efnysien of the Second Branch.[[cite:g01-guest-lludd,g01-parker-branwen]]",')
rep(131, I + '"|| Daughter | Penarddun, mother of Nisien and Efnysien",')
rep(132, I + '"|| How we know | The tale of Lludd and Llefelys, the Mabinogi, the Triads and Geoffrey’s History",')
rep(134, I + '"The tale of Lludd and Llefelys begins when Lludd inherits the kingship of Britain from his father Beli. In the tale his sons are Lludd, who rebuilt London; Caswallon; Nynnio; and Llefelys, who became king of France. The Triads add Arianrhod, the daughter of Dôn in the Fourth Branch of the Mabinogi, calling her daughter of Beli and mother of two sons who rode with Caswallon in pursuit of the men of Caesar.[[cite:g01-guest-lludd,g01-triads-hergest]]",')
rep(135, I + '"## In the Second Branch",')
rep(136, I + '"In the Second Branch of the Mabinogi, Beli’s daughter Penarddun is the mother of the twins Nisien and Efnysien, the peacemaker and the quarreller, and his son Caswallon takes the crown of London while Bendigeidfran is away in Ireland.[[cite:g01-parker-branwen]]",')
rep(138, I + '"In Geoffrey of Monmouth’s History of the Kings of Britain he is Hely, who ruled the kingdom for forty years and was the father of Lud, Cassibelaunus and Nennius. The Welsh tale calls him Beli the Great, son of Manogan, and the Second Branch, Beli son of Mynogan.[[cite:geoffrey-evans,g01-guest-lludd,g01-parker-branwen]]",')
rep(140, I + '"In the Second Branch, Bendigeidfran wears the crown of London as king over the whole island. The scholar Will Parker suggests that this crown of London may stand for the rule over all Britain held by the sons of Beli Mawr.[[cite:g01-parker-branwen]]",')
rep(143, I + '"Saif Beli Mawr, Beli fab Manogan, ar ben hen chwedlau Cymraeg Ynys Prydain: tad Lludd, Caswallon, Nynnio a Llefelys, a thrwy ei ferch Penarddun taid Nisien ac Efnysien yr Ail Gainc.[[cite:g01-guest-lludd,g01-parker-branwen]]",')
rep(146, I + '"|| Merch | Penarddun, mam Nisien ac Efnysien",')
rep(147, I + '"|| Sut y gwyddom | Chwedl Lludd a Llefelys, y Mabinogi, y Trioedd a Historia Sieffre",')
rep(149, I + '"Mae chwedl Lludd a Llefelys yn dechrau pan etifedda Lludd frenhiniaeth Prydain gan ei dad Beli. Yn y chwedl ei feibion yw Lludd, a ailadeiladodd Lundain; Caswallon; Nynnio; a Llefelys, a ddaeth yn frenin Ffrainc. Mae’r Trioedd yn ychwanegu Arianrhod, merch Dôn yn y Bedwaredd Gainc, gan ei galw’n ferch Beli ac yn fam i ddau fab a farchogodd gyda Chaswallon i ymlid gwŷr Cesar.[[cite:g01-guest-lludd,g01-triads-hergest]]",')
rep(150, I + '"## Yn yr Ail Gainc",')
rep(151, I + '"Yn Ail Gainc y Mabinogi, merch Beli, Penarddun, yw mam yr efeilliaid Nisien ac Efnysien, y tangnefeddwr a’r cwerylwr, ac mae ei fab Caswallon yn cipio coron Llundain tra bo Bendigeidfran yn Iwerddon.[[cite:g01-parker-branwen]]",')
rep(153, I + '"Yn Historia Regum Britanniae Sieffre o Fynwy ef yw Hely, a deyrnasodd am ddeugain mlynedd ac a oedd yn dad i Lud, Cassibelaunus a Nennius. Beli Mawr fab Manogan yw ef yn y chwedl Gymraeg, a Beli fab Mynogan yn yr Ail Gainc.[[cite:geoffrey-evans,g01-guest-lludd,g01-parker-branwen]]",')
rep(155, I + '"Yn yr Ail Gainc, mae Bendigeidfran yn gwisgo coron Llundain yn frenin dros yr holl ynys. Mae’r ysgolhaig Will Parker yn awgrymu y gall coron Llundain sefyll am y deyrnas dros Brydain gyfan a ddaliai meibion Beli Mawr.[[cite:g01-parker-branwen]]",')
