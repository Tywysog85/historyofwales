import os,collections
def files(r):
    s=set()
    for dp,dn,fn in os.walk(r):
        for f in fn:
            if f.endswith('.html'): s.add(os.path.relpath(os.path.join(dp,f),r).replace(os.sep,'/'))
    return s
n=set(l.split('	')[0] for l in open('new.tsv',encoding='utf-8')); o=files('old/_site/cy'); new=sorted(n-o)
print(len(new)); print(collections.Counter(x.split('/')[0] for x in new))
open('newpages.txt','w').write('\n'.join(new))
NS=set(new)
rows=[l.rstrip('\n').split('\t') for l in open('picked.tsv',encoding='utf-8')]
c=collections.Counter(); ch=collections.Counter()
for f,s in rows:
    k='newpage' if f in NS else ('core' if f.startswith(('index','timeline','oesoedd','era-')) or f=='menu/footer' else 'changed')
    c[k]+=1; ch[k]+=len(s)
print(c,ch)
cc=collections.Counter(); cl=collections.Counter()
for f,s in rows:
    if f in NS: cc[f.split('/')[0]]+=1; cl[f.split('/')[0]]+=len(s)
print(cc, cl)
