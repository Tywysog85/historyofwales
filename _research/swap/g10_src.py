import sys,re,os
R="/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad/research/"
f,frag=sys.argv[1],sys.argv[2]
n=int(sys.argv[3]) if len(sys.argv)>3 else 6000
t=open(R+f+".txt",encoding="utf-8").read()
for p in re.split(r"^=== SOURCE: ",t,flags=re.M)[1:]:
    if frag in p.split("\n")[0]:
        print(p[:n]); print("-----")
