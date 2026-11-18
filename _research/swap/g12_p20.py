import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g12_ed import edits
F="/home/user/historyofwales/src/event_more_revival.py"
t=open(F,encoding="utf-8").read()
i=t.index('ADD["The Methodist revival"] = dict(');j=t.index("\n])",i)
lines=t[i:j].split("\n")
def L(start):
    m=[l for l in lines if l.strip().startswith('"'+start)]
    assert len(m)==1,(start,len(m)); return m[0]
def q(s): return '    "'+s+'",'
edits("The Methodist revival",[
(L("In December 1738 George"), q("On 20 December 1738 George Whitefield wrote to Harris, ‘I love you … and wish you may be the spiritual father of thousands’.[[cite:g12-tyerman]] They met at Cardiff in March 1739, and Whitefield encouraged him to go on preaching though he was not ordained.[[cite:g12-tyerman,g12-powys-harris]] Harris preached to great crowds across Wales and into England, and as a skilled organiser he helped the societies to gather into Quarterly Associations.[[cite:g12-powys-harris]]")),
(L("Ym mis Rhagfyr 1738"), q("Ar 20 Rhagfyr 1738 ysgrifennodd George Whitefield at Harris, ‘I love you … and wish you may be the spiritual father of thousands’, rwy’n dy garu … a gobeithiaf y byddi’n dad ysbrydol i filoedd.[[cite:g12-tyerman]] Cyfarfuant yng Nghaerdydd ym mis Mawrth 1739, ac anogodd Whitefield ef i ddal ati i bregethu er nad oedd wedi’i ordeinio.[[cite:g12-tyerman,g12-powys-harris]] Pregethodd Harris i dorfeydd mawr ar draws Cymru ac i mewn i Loegr, ac fel trefnydd medrus helpodd y seiadau i ymgasglu’n Gymdeithasfaoedd Chwarterol.[[cite:g12-powys-harris]]")),
])
