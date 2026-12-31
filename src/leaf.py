import json,subprocess,sys
item,leaf,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]
m=json.loads(subprocess.run(["curl","-s",f"https://archive.org/metadata/{item}"],capture_output=True,text=True).stdout)
srv,d=m['server'],m['dir']
z=[f['name'] for f in m['files'] if f['name'].endswith('_jp2.zip')][0]
u=f"https://{srv}/BookReader/BookReaderImages.php?zip={d}/{z}&file={z[:-4]}/{z[:-8]}_{leaf:04d}.jp2&id={item}&scale=2"
subprocess.run(["curl","-sL",u,"-o",out])
