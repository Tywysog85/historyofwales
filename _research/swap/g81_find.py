import sys, re, glob
# usage: g81_find.py word [word...]  -> keys whose note (en) contains all words (case-insens)
words=[w.lower() for w in sys.argv[1:]]
for f in sorted(glob.glob('/home/user/historyofwales/src/proper_*.py')):
    t=open(f,encoding='utf-8').read()
    for m in re.finditer(r'CITES\["([^"]+)"\]\s*=\s*(.*?)(?=\nCITES\[|\Z)', t, re.S):
        body=m.group(2).lower()
        if all(w in body for w in words):
            # snippet around first word
            i=body.find(words[0]); print(m.group(1), '|', re.sub(r'\s+',' ',m.group(2)[max(0,i-150):i+250]))
