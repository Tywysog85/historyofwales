import re,html,sys,importlib
sys.path.insert(0,'/home/user/historyofwales/src')
def clean(s):
    s=re.sub(r'<span class="cite.*$','',s,flags=re.S)
    s=re.sub(r'<button.*$','',s,flags=re.S)
    s=re.sub(r'<sup.*?</sup>','',s,flags=re.S)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',s))).strip()
def sents(s):
    return [x.strip() for x in re.split(r'(?<=[.?!])\s+(?=[A-Z‘])',s) if x.strip()]
tot=0
for m in ['person_long_kings','person_long_medieval','person_long_medieval_b']:
    mod=importlib.import_module(m)
    for k,v in mod.LONG.items():
        t=open(f'/home/user/historyofwales/_site/en/people/{k}.html',encoding='utf-8').read()
        i=t.find('<div class="prose l-en"'); j=t.find('<div class="prose l-cy"',i); 
        body=t[i:j if j>0 else len(t)]
        ps=[clean(p) for p in re.findall(r'<p>(.*?)</p>',body,re.S)]
        new=re.sub(r'\s+',' ',' '.join(re.sub(r'\[\[cite:[^\]]*\]\]','',x) for x in v['en']))
        gone=[]
        for p in ps:
            for s in sents(p):
                if len(s)>25 and s not in new: gone.append(s)
        tot+=len(gone)
        print(f'### {m.replace("person_long_","")} / {k} ({len(gone)})')
        for x in gone: print(' -',x)
print('TOTAL',tot)
