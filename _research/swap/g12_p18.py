import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g12_ed import edits
F="/home/user/historyofwales/src/event_more_revival.py"
t=open(F,encoding="utf-8").read()
i=t.index('ADD["The Mirror of the First Ages"] = dict(');j=t.index("\n])",i)
lines=t[i:j].split("\n")
def L(start):
    m=[l for l in lines if l.strip().startswith('"'+start)]
    assert len(m)==1,(start,len(m)); return m[0]
def q(s): return '    "'+s+'",'
edits("The Mirror of the First Ages",[
(L("The Drych tells the story"), q("The Drych tells the early history of Wales, woven together from old literature and legend; first published in 1716 and enlarged in 1740, it went on to shape how the Welsh of the nineteenth century told the story of their literature and their nation.[[cite:g12-cymm-drych]] Evans leans on ‘the learned Pezron’, and traces the Welsh back to Gomer, eldest son of Japheth, and the Britons on to Brutus of Troy.[[cite:g12-drych-1740]] ‘And who was speaking Welsh then, do you suppose,’ the Drych asks, ‘but Gomer, eldest son of Japheth son of Noah … Here for you is the blood and the lineage of the old Welsh.’[[cite:g12-drych-1740]]")),
(L("Mae’r Drych yn adrodd"), q("Mae’r Drych yn adrodd hanes cynnar Cymru, wedi’i weu ynghyd o hen lenyddiaeth a chwedl; fe’i cyhoeddwyd gyntaf yn 1716 a’i ehangu yn 1740, ac aeth ymlaen i lunio’r modd yr adroddai Cymry’r bedwaredd ganrif ar bymtheg hanes eu llenyddiaeth a’u cenedl.[[cite:g12-cymm-drych]] Mae Evans yn pwyso ar ‘Pezron ddysgedig’, ac yn olrhain y Cymry yn ôl at Gomer, mab hynaf Jaffeth, a’r Brytaniaid ymlaen at Brutus o Gaerdroea.[[cite:g12-drych-1740]] ‘A phwy oedd yn siarad Cymraeg y dybiwch chwi y pryd hwnnw,’ gofynna’r Drych, ‘ond Gomer mab hynaf Japhet, ap Noah … Dyma i chwi Waedolaeth ac Ach yr hen Cymry.’[[cite:g12-drych-1740]]")),
])
