import json,sys,urllib.parse,subprocess
q=sys.argv[1]
u="https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query="+urllib.parse.quote(q)+"&hits_per_page=40"
d=json.loads(subprocess.run(["curl","-s",u],capture_output=True,text=True).stdout)
for h in (((d.get("response") or {}).get("body") or {}).get("hits") or {}).get("hits") or []:
    f=h.get('fields',{})
    y=f.get('year')
    print(f.get('identifier'),'|',str(f.get('title'))[:80],'|',y)
    print('    ',' // '.join(h.get('highlight',{}).get('text',[]))[:400].replace('\n',' '))
