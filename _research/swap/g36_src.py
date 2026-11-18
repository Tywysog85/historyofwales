import sys,re
f,pat=sys.argv[1],sys.argv[2]
t=open(f,encoding="utf-8",errors="replace").read()
parts=re.split(r"(?m)^(?==== SOURCE: )",t)
for p in parts:
    if pat in p.split("\n",1)[0]:
        print(p[:int(sys.argv[3]) if len(sys.argv)>3 else 20000])
