"""usage: g12_need.py '<label>' url [url...]  -> adds to needs/g12.json"""
import json,os,sys
F="/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad/needs/g12.json"
d=json.load(open(F)) if os.path.exists(F) else {}
d[sys.argv[1]]=sys.argv[2:]
json.dump(d,open(F,"w"),ensure_ascii=False,indent=1)
print(len(d),"entries")
