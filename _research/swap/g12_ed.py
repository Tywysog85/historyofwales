"""exact replacements inside one ADD entry of event_more_revival.py: edits(entry, [(old,new[,count]),...])"""
F="/home/user/historyofwales/src/event_more_revival.py"
def edits(entry, ops):
    t=open(F,encoding="utf-8").read()
    i=t.index('ADD["%s"] = dict('%entry); j=t.index("\n])",i)
    blk=t[i:j]
    for op in ops:
        old,new=op[0],op[1]; n=op[2] if len(op)>2 else 1
        c=blk.count(old)
        assert c==n, (entry, old[:80], c, n)
        blk=blk.replace(old,new)
    t=t[:i]+blk+t[j:]
    open(F,"w",encoding="utf-8").write(t)
    print("ok",entry,len(ops))
