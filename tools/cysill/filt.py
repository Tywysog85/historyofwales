import re,sys
EN=set("the and of to was in is a that for with his he as on by from were at it this which an be had their are they who not but have its has king also first into after".split())
CY=set("y yr a ac yn o i ei eu ar am mae oedd gan wedi ond fel ef hi nhw roedd bod hyn hwn hon ym yng gyda dros at pan rhwng ôl cyn mewn sydd yw oes un cyntaf brenin cymru gymru gymraeg i’r o’r a’r yw’r mai fod".split())
def score(l):
    w=re.findall(r"[a-zâêîôûŵŷäëïöüáéíóú’']+",l.lower())
    e=sum(x in EN for x in w); c=sum(x in CY for x in w)
    return w,e,c
def _main():
  keep=[]
  for line in open(sys.argv[1]):
      f,l=line.rstrip('\n').split('\t',1)
      w,e,c=score(l)
      if len(w)<3: continue          # names/labels: skip tiny bits
      if c>=2 and c>e*1.5: keep.append((f,l))
  print(len(keep),sum(len(l) for f,l in keep),file=sys.stderr)
  for f,l in keep: print(f+'\t'+l)

if __name__=="__main__": _main()
