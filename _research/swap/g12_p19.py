import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g12_ed import edits
F="/home/user/historyofwales/src/event_more_revival.py"
t=open(F,encoding="utf-8").read()
i=t.index('ADD["Printing comes to Wales"] = dict(');j=t.index("\n])",i)
lines=t[i:j].split("\n")
def L(start):
    m=[l for l in lines if l.strip().startswith('"'+start)]
    assert len(m)==1,(start,len(m)); return m[0]
def q(s): return '    "'+s+'",'
edits("Printing comes to Wales",[
(L("Adpar was once"), q("Adpar was once more important than it is today. It was an ancient borough, governed by a portreeve, a recorder and two bailiffs, and one of the boroughs of Cardiganshire that together returned a member to parliament.[[cite:g12-lewis-atpar]] Its name was already written down as Atpar in 1699, in the Parochialia.[[cite:g12-hpn-atpar]] It stands on the northern bank of the Teifi, in the parish of Llandyfrïog, and a stone bridge joins it to Newcastle Emlyn, the two places forming one town.[[cite:g12-lewis-atpar]]")),
(L("Roedd Atpar unwaith"), q("Roedd Atpar unwaith yn bwysicach nag ydyw heddiw. Bu’n hen fwrdeistref, dan lywodraeth porthfaer, cofiadur a dau feili, ac yn un o fwrdeistrefi sir Aberteifi a anfonai aelod ynghyd i’r senedd.[[cite:g12-lewis-atpar]] Roedd ei henw eisoes wedi’i gofnodi fel Atpar yn 1699, yn y Parochialia.[[cite:g12-hpn-atpar]] Saif ar lan ogleddol Teifi, ym mhlwyf Llandyfrïog, ac mae pont garreg yn ei chysylltu â Chastellnewydd Emlyn, y ddau le yn ffurfio un dref.[[cite:g12-lewis-atpar]]")),
])
