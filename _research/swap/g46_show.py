import sys
sys.path.insert(0,"/home/user/historyofwales/src")
import os; os.chdir("/home/user/historyofwales")
import cites
for k in sys.argv[1:]:
    s=cites.S.get(k)
    if not s: print(k,"MISSING"); continue
    print("==",k, s.get("t"), "|", s.get("by",("",""))[0], "|", s.get("url"))
    print("   ", s.get("note",("",""))[0])
