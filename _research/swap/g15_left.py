import re,sys,json,subprocess
code=r'''
import sys,re,json
sys.path.insert(0,"src")
import build, cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
names=["The Swansea Blitz", "Welsh in the courts", "The first Welsh-medium state school", "The Llangollen International Eisteddfod", "The NHS", "Cwmbrân", "The Abbey Works", "Wales beat the All Blacks again", "Under Milk Wood", "Cardiff named capital", "The first Welsh-medium secondary school", "The march to Liverpool", "The Tryweryn Act", "Wales at the World Cup", "The Empire Games in Cardiff", "The red dragon made official", "Tynged yr Iaith", "Protest at Trefechan Bridge", "MAC strikes at Tryweryn", "The Welsh Office", "Tryweryn", "It’s Not Unusual", "The Free Wales Army at Llyn Celyn", "Aberfan", "Gwynfor Evans elected"]
lines=open("src/event_more_modern.py",encoding="utf-8").read().splitlines()
cur=None; tot=0; per={}; bad=[]
for l in lines:
    m=re.match(r'^ADD\["(.*?)"\]',l)
    if m: cur=m.group(1) if m.group(1) in names else None
    if l.startswith("CITES["): continue
    if cur is None: continue
    for mm in re.finditer(r"\[\[cite:([^\]]*)\]\]",l):
        ks=[k.strip() for k in mm.group(1).split(",")]
        for k in ks:
            if k not in cites.S: bad.append((cur,k))
        if any(k in W for k in ks): tot+=1; per[cur]=per.get(cur,0)+1
print(json.dumps([tot,per,bad]))
'''
r=subprocess.run([sys.executable,"-c",code],cwd="/home/user/historyofwales",capture_output=True,text=True)
if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
tot,per,bad=json.loads(r.stdout.strip().splitlines()[-1])
print("total",tot); 
for k,v in per.items(): print(v,k)
print("BAD",bad)
