#!/bin/bash
S=/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad
cd /home/user/historyofwales
python3 $S/check.py src/event_more_modern.py src/proper_g14.py > $S/g14_chk.out 2>&1
grep -iv "wikipedia source\|:[0-9]* [a-z0-9-]*-wiki\(,[a-z0-9-]*\)*$\|wiki$" $S/g14_chk.out | head -20
python3 - <<'PY'
import re,json
t=open('/home/user/historyofwales/src/event_more_modern.py',encoding='utf-8').read()
names=["Freddie Welsh, world champion", "Keep the Home Fires Burning", "A Welsh prime minister", "Mametz Wood", "The black chair", "The guns fall silent", "The Church in Wales", "The Urdd is founded", "The message of peace and goodwill", "Radio comes to Wales", "The women’s peace petition", "Plaid Cymru founded", "The General Strike", "Cardiff City win the Cup", "The Depression", "Llangrannog", "Gresford", "18 Poems", "Fire at Penyberth", "The language petition", "The evacuees arrive", "The clearing of Epynt", "The letters come to Epynt"]
tot=0
for n in names:
    i=t.index('ADD['+json.dumps(n,ensure_ascii=False)+']'); j=t.index('\n])',i)
    c=sum(1 for m in re.finditer(r'\[\[cite:([^\]]*)\]\]',t[i:j]) if '-wiki' in m.group(1))
    tot+=c
    if c: print(c, n)
print('TOTAL wiki markers', tot)
PY
