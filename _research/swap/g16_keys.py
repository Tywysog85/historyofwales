import re,json,subprocess,sys
F="/home/user/historyofwales/src/event_more_modern.py"
E=["Welsh Language Act", "The Aberfan Tribunal reports", "Bomb at the Temple of Peace", "Investiture at Caernarfon", "The Abergele Martyrs", "The Free Wales Army trial ends", "Dinorwig quarry closes", "John Jenkins sentenced", "The golden era begins", "The slate museum opens at Llanberis", "That try", "Counties with Welsh names", "Radio Cymru", "Devolution rejected", "Gwynfor and S4C", "S4C goes on air", "The miners’ strike", "The castles become World Heritage", "Welsh for every child", "Bryn Terfel in Cardiff", "Welsh Language Act 1993", "A world record", "The miners buy Tower"]
L=open(F,encoding="utf-8").read().split("\n")
for e in E:
    h='ADD['+json.dumps(e,ensure_ascii=False)+'] = dict(en=['
    i=[k for k,l in enumerate(L) if l.startswith(h)][0]
    k=i; keys={}
    while L[k].strip()!="])":
        for m in re.finditer(r"\[\[cite:([^\]]*)\]\]",L[k]):
            for x in m.group(1).split(","): keys[x]=keys.get(x,0)+1
        k+=1
    print(e, keys)
