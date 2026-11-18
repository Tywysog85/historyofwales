import json,re,sys,os,collections
S="/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad"
D=json.load(open(S+"/g12_diff.json"))
sys.path.insert(0,"/home/user/historyofwales/src"); sys.path.insert(0,"/home/user/historyofwales")
os.chdir("/home/user/historyofwales")
import build, cites
W=set(k for k,s in cites.S.items() if cites.is_wikipedia(s))
t=open("src/event_more_revival.py",encoding="utf-8").read()
ents=[(m.start(),m.group(1)) for m in re.finditer(r'^ADD\["(.*?)"\]',t,re.M)]
wait={}
for i,(p,name) in enumerate(ents):
    end=ents[i+1][0] if i+1<len(ents) else len(t)
    n=0; ks=collections.Counter()
    for m in re.finditer(r"\[\[cite:([^\]]*)\]\]",t[p:end]):
        kk=[k.strip() for k in m.group(1).split(",") if k.strip() in W]
        if kk: n+=1; ks.update(kk)
    if n: wait[name]=(n,sorted(ks))
NEEDS={
"The Visions of the Sleeping Bard":"sleeping bard gutenberg retry (Gutenberg gave 503 in round 1)",
"Cyfarthfa":"cyfarthfa ironworks coflein and heritage; the castle need came back with the wrong Cadw record (Ynysfach Engine House)",
"The great copper lode at Parys":"parys copper ladies and mountain today",
"Richard Price and liberty":"richard price legacy",
"Penrhyn quarry opens at Caebraichycafn":"slate sizes duchesses countesses; penrhyn strike cooperative quarries pantdreiniog",
"Hafod":"hafod cadw register and estate history; hafod thetis banks sculpture",
"The first Gorsedd":"gorsedd first woman archdruid and 2019 name (one sentence: Christine James, and the 2019 name Gorsedd Cymru)",
"The Glamorganshire Canal opens":"glamorganshire canal coflein retry; glamorganshire canal remains and weighing machine (every Coflein record timed out in round 1)",
"John Evans reaches the Mandan":"john evans remembered ceiriog gareth miles gruff rhys (one paragraph: Ceiriog, Y Madogwys, American Interior)",
}
rw=[x for x in D if x['kind']=='reworded']; to=[x for x in D if x['kind']=='taken out']; sw=[x for x in D if x['kind']=='source swapped']
heads=[l.strip()[5:] for l in open(S+"/g12_heads.txt")]
L=[]
A=L.append
A(f"""# g12 report: src/event_more_revival.py (24 entries)

The new chips are in `src/proper_g12.py`: {sum(1 for l in open('src/proper_g12.py') if l.startswith('CITES["g12-'))} chips, and every key starts with `g12-`.
- I edited only the ADD entries in `src/event_more_revival.py` and that one file.
- I did not edit or delete any Wikipedia chip definition.
- I did not run build.py or git.
- `python3 S/check.py src/event_more_revival.py src/proper_g12.py` gives no errors and reports 0 markers that name Wikipedia.

## Numbers

| | Markers (English + Welsh) |
|---|---|
| At start (markercounts.json) | **490** |
| **Fixed** (every Wikipedia key replaced by proper chips) | **{490-sum(v[0] for v in wait.values())}** |
| **Waiting** | **{sum(v[0] for v in wait.values())}** |
| Markers left empty | 0 |

Here is what happened to the old English sentences on the pages I fixed (each Welsh twin was changed the same way):

| | Old English sentences |
|---|---|
| Kept word for word, only the source swapped | {len(sw)} |
| **Reworded**: still in the entry, now worded to its source | **{len(rw)}** |
| **Taken out**: gone, because no proper source I read says it | **{len(to)}** |

To sort the changed sentences, I counted how many of an old sentence's content words still stand in the entry: 60% or more counts as reworded, less counts as taken out. The split is approximate, and a sentence that was heavily rewritten can show as taken out. Where a detail was taken out, I usually put in its place a sentence on the same theme that the proper source does support, so no paragraph was left empty. I took the old text from `_listen/pages.json` (built at 19:29, before I started).

Headings I changed, because the paragraph under them changed:
""")
for h in heads: A(f"- {h.split(' | ')[0]}: `{h.split(' | ')[1]}`")
A("""
The main proper sources are:
- **Dictionary of Welsh Biography** (English and Welsh): Ellis Wynne, Theophilus Evans, Theophilus Jones, Bridget Bevan, Pantycelyn, Lewis Morris, Richard Morris, Cynan, Guest, Crawshay, Thomas Williams, Richard Price, Elihu Yale and Lewis Edwards. I also reused the existing DWB chips for Thomas Charles, Owain Myfyr, Howel Harris, Lhuyd, Barti Ddu and John Evans.
- **Heritage bodies:**
  - Cadw: Eliseg, the Yale tomb, Trefeca and Trefeca Isaf.
  - Coflein: the Cyfarthfa canal, Penrhyn quarry and Bethesda.
  - People's Collection Wales.
  - GGAT on Dowlais.
  - Amgueddfa Cymru: slate, the Gorsedd and its robes.
  - Pembrokeshire Coast National Park, on Fishguard Fort (an existing chip).
- **Old texts:**
  - Drych y Prif Oesoedd, 1740 (archive.org).
  - Lewis, Topographical Dictionary, 1849 (BHO).
  - Tyerman, Life of Whitefield.
- **Societies, universities and museums:**
  - The Cymmrodorion (its history page, and the Transactions on the Drych).
  - Cymdeithas Edward Llwyd.
  - Oxford University Museum of Natural History.
  - Yale Center for British Art, and Saybrook College.
  - Cardiff University (the Bala Bible story).
- **News:**
  - BBC Wales and BBC News: the circulating schools, Pantycelyn, the hymn-writers, Cyfarthfa, Parys, the Gorsedd and Jemima Nicholas.
  - WalesOnline: Barti Ddu and Fishguard.
  - Daily Post: the Penrhyn strike.
  - The Guardian: Jemima Nicholas.
  - Deeside.com.
- **Others:** Historic UK, on Fishguard; North East Wales, on the Corwen statue; and Zip World, on Penrhyn today.
- **Added in round 2:**
  - Coflein on the Glamorganshire Canal, the Queen Street tunnel and the boat weighing machine.
  - WalesOnline 2018 on Cardiff's lost canals.
  - Cadw's register entry for Hafod, and the Hafod Trust.
  - BBC on the Hafod Arch.
  - Cadw on the Ynysfach engine house, with the Cyfarthfa museum and Coflein's furnace record.
  - People's Collection on Parys Mountain, the copar ledis and the Penrhyn lockout.
  - The IWA (Martyn Hooper) and The Conversation on Richard Price.
  - BBC Cymru Fyw 2019 on the Gorsedd Cymru name.
  - The DWB lives of John Morris-Jones and T. Gwynn Jones.

## Waiting

Nothing is waiting: every Wikipedia marker in my entries has been replaced.

Two pages from round 2 were still "not yet" when I finished: "slate sizes duchesses countesses" and "hafod thetis banks sculpture". As the coordinator asked, I did not wait for them. I reworded those sentences to what the sources I already had say:
- **Penrhyn:** in place of the slate-size names, the opening of Port Penrhyn and the Penrhyn Tramway, and the peak of the slate trade in 1898.
- **Hafod:** in place of the Thetis sculpture, Mariamne's garden and the Bedford Monument.

If those pages arrive, the details could go back in.

## Anything odd

- **pmsa.org.uk** (Public Monuments and Sculpture Association) has been taken over by a payday-loan site, so I did not use it.
- **The need "cyfarthfa castle cadw"** returned Cadw record 16073, which is the Ynysfach Engine House, not Cyfarthfa Castle.
- **Other fetched pages were no use:**
  - People's Collection 9534 is an unrelated sketch.
  - The Coflein cpg324 PDF covers a different house.
  - Gutenberg gave a 503 error for The Sleeping Bard.
  - Every Coflein record for the Glamorganshire Canal timed out.
- **Errors I put right in the text:**
  - The Welsh twin on the canal page said the boat weighing machine came "o Donysguboriau" (Tonysguboriau), but the English says Tongwynlais. I corrected it to "o Dongwynlais".
  - The Thomas Charles page said "training school" where the DWB says "preparatory school". I fixed it in both languages.
- **The sources disagree in places:**
  - Jemima Nicholas: the 1755 baptism record found in 2006 would make her 41 in 1797 and about 77 at her death, but the Guardian and BBC say she was 47 in 1797 and died aged 82. I give the baptism record, as the BBC reports it, and leave out her age at death.
  - Fishguard: Historic UK dates the surrender to 25 February and has the ships sail from Camaret on 18 February. WalesOnline and the Guardian give 24 February, and I followed them. The old text said Brest on 16 February, and I dropped that date.
  - Fishguard Fort: the National Park says its gunners fired "a volley of blanks", where the old text had "a single blank round". I followed the National Park.
- **The DWB does not say the Welsh Indians were the Mandan.** It says only that they were reputed to live on the upper Missouri. I reworded the sentence to the DWB, with Iolo Morganwg's planned journey of 1792.
- **Round-2 pages that were no use:**
  - Gutenberg still gave a 503 error for The Sleeping Bard. I rebuilt that paragraph from the DWB lives of Theophilus Jones, John Morris-Jones and T. Gwynn Jones, all of whom worked on the book.
  - The searches for John Evans's legacy (BBC, Guardian, WalesOnline search pages) returned nothing about Ceiriog, Y Madogwys or American Interior. That paragraph now covers his map, his death and David Williams's study of 1949, all from the DWB.
  - No page supports Christine James as the first woman Archdruid, so that clause is gone. The 2019 name change is now cited to BBC Cymru Fyw.
  - The National Trust page on the Penrhyn strike returned only a browser check, and llechicymru.info failed. So the co-operative quarries and the 2003 plaque are gone, and in their place is the People's Collection account of the lockout.
  - The cyfarthfa.com pages redirect to the museum's home page, and Coflein 275868 has no description. I used each only for the bare fact it shows.
- **The old canal page disagreed with Coflein:** it said Cardiff Corporation bought the canal "for £44,000 under an act of 1943", but Coflein gives 1944 as the year of purchase. It also gave a different reason for the 1898 closure (Aberfan), which Coflein does not mention. I followed Coflein.
- **The Cymmrodorion:** the old sentence on the Bowles case (Trefdraeth, 1773) is gone, because no proper source I read supported it as written. In its place I put the second Cymmrodorion's Welsh church in London (St Etheldreda's, 1843), from the society's own history.

## Every sentence reworded or taken out

The file for all of these is `src/event_more_revival.py`. The entry id is the `ADD["..."]` key. The reason in every case is that no proper source I read says the sentence as it stood. Each line gives the old English.
""")
order=[]
for x in D:
    if x['entry'] not in order: order.append(x['entry'])
for e in order:
    xs=[x for x in D if x['entry']==e and x['kind']!='source swapped']
    if not xs: continue
    A(f"\n### {e}\n")
    for x in xs:
        A(f"- **{x['kind']}**: {x['old']}")
open(S+"/reports/g12.md","w").write("\n".join(L)+"\n")
print(len(L), sum(v[0] for v in wait.values()))
