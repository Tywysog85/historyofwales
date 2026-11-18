import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g12_ed import edits
F="/home/user/historyofwales/src/event_more_revival.py"
def lines(entry):
    t=open(F,encoding="utf-8").read()
    i=t.index('ADD["%s"] = dict('%entry);j=t.index("\n])",i)
    return t[i:j].split("\n")
def mk(entry):
    ls=lines(entry)
    def L(start):
        m=[l for l in ls if l.strip().startswith('"'+start)]
        assert len(m)==1,(start,len(m)); return m[0]
    return L
def q(s): return '    "'+s+'",'
