import sys,re
for f in sys.argv[1:]:
    t=open(f,encoding='utf-8').read()
    parts=re.split(r'^(=== SOURCE: .*)$',t,flags=re.M)
    print('#####',f)
    for i in range(1,len(parts),2):
        body=parts[i+1]
        tl=re.search(r'^TITLE: (.*)$',body,re.M)
        print(parts[i][:200],'|',len(body),'|',tl.group(1)[:120] if tl else '')
    if 'OTHER LINKS' in t:
        print(t[t.index('=== OTHER LINKS'):][:1500])
