import sys
t=open("/home/user/historyofwales/src/event_more_kings.py",encoding="utf-8").read()
e=sys.argv[1]
i=t.index('ADD["%s"] = dict('%e); j=t.index("\n])",i)
blk=t[i:j]
k=blk.index("], cy=[")
print(blk[k:])
