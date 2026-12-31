import json,sys,subprocess,urllib.parse
item,q=sys.argv[1],sys.argv[2]
m=json.loads(subprocess.run(["curl","-s",f"https://archive.org/metadata/{item}"],capture_output=True,text=True).stdout)
srv,d=m['server'],m['dir']
doc=sys.argv[3] if len(sys.argv)>3 else item
u=f"https://{srv}/fulltext/inside.php?item_id={item}&doc={doc}&path={d}&q="+urllib.parse.quote(q)
r=json.loads(subprocess.run(["curl","-sL",u],capture_output=True,text=True).stdout)
for x in r.get('matches',[]):
    p=x['par'][0]
    print('leaf',p.get('page'),'|',x['text'][:200].replace('\n',' '))
