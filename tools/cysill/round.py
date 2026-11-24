import sys,collections
rows=[l.rstrip('\n').split('\t') for l in open('picked.tsv',encoding='utf-8')]
NS=set(open('newpages.txt').read().split())
want=sys.argv[1].split(',')
def cat(f):
    if f.startswith(('index','timeline','oesoedd','era-')) or f=='menu/footer': return 'core'
    if f in NS: return 'new-'+f.split('/')[0]
    return 'changed-'+f.split('/')[0]
sel=[(f,s) for f,s in rows if cat(f) in want]
done=set()
import os
if os.path.exists('done.txt'): done=set(open('done.txt',encoding='utf-8').read().split('\n'))
sel=[(f,s) for f,s in sel if s not in done]
N=1000; start=int(sys.argv[2])
for i in range(0,len(sel),N):
    nn=start+i//N
    open(f'rhan-{nn:02d}.txt','w',encoding='utf-8-sig',newline='').write('\r\n'.join(s for f,s in sel[i:i+N])+'\r\n')
    open(f'src-{nn:02d}.tsv','w',encoding='utf-8').write(''.join(f'{f}\t{s}\n' for f,s in sel[i:i+N]))
print(len(sel), collections.Counter(cat(f) for f,s in sel))
