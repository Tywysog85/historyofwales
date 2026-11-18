import json
S="/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad"
d=json.load(open(S+"/g10_cls.json"))
order=[]
for x in d:
    if x['entry'] not in order: order.append(x['entry'])
nrew=sum(x['kind']=='reworded' for x in d); nrem=len(d)-nrew
L=[]
L.append("""# g10 report: src/event_more_kings.py (20 entries)

New chips are in `src/proper_g10.py`: 47 chips, and every key starts with `g10-`. I edited only my 20 entries in `src/event_more_kings.py` and that file. I did not edit or delete any Wikipedia chip definition, and I ran neither build.py nor git. `python3 S/check.py src/event_more_kings.py src/proper_g10.py` gives no errors. Its count of 2 Wikipedia markers is for the whole file: both are in other groups' entries, and **none is in my 20 entries**.

## Numbers

| | Markers (English + Welsh) |
|---|---|
| At start, in my 20 entries | **404** (202 English, each with its Welsh twin) |
| **Fixed** (every Wikipedia key replaced by proper chips) | **404** (202 + 202) |
| **Waiting** | **0** |
| **Removed** as whole markers | **0** (no marker was left empty) |

Only 4 of the 202 English markers kept their old wording with just the source swapped. For all the others, the sentences were rewritten to say only what the proper source says. Counted by sentence, the rewriting touched %d old English sentences:
- **%d reworded**: the matter is still in the entry, now worded to its source.
- **%d taken out or replaced**: the detail is no longer in the entry, because no proper source I read supports it. In most cases the paragraph now carries other matter from the proper source in its place, so no paragraph or heading was lost.

The Welsh twin of each was changed in the same way.

To sort these two groups I checked how many of an old sentence's content words still stand in the entry. A sentence that was heavily rewritten can therefore show as "taken out", and the split is approximate. The full list is below.

The main sources are as follows:
- **Dictionary of Welsh Biography:** Merfyn, Rhodri, Anarawd, Hywel, Idwal, Morgan Hen, Cyngen, Asser, Iorwerth ap Madog, Taliesin, Rhys ap Tewdwr and Iago.
- **Old texts:**
  - Annales Cambriae (Fordham)
  - Brut y Tywysogion (maryjones.us)
  - Asser, in Cook's 1906 translation and in Giles
  - the Historia Brittonum (an existing chip)
  - Armes Prydein and Llyfr Taliesin (maryjones.us)
  - the Harleian laws (maryjones.us)
  - Gerald's Itinerary
- **Lloyd:** J. E. Lloyd, *History of Wales* I, the first 250k only.
- **Heritage bodies:** Cadw and Coflein (Aberffraw, Maen Achwyfan, Eliseg).
- **News:**
  - BBC: the Eliseg dig, the Leominster hoard and the Via Francigena
  - The Guardian, the Independent and The National
  - Lichfield Live
- **Universities:** UCL (Eliseg), Kentucky (St Chad) and Nottingham (Viking Wirral).
- **Others:**
  - the Viking Ship Museum (Fellows-Jensen, Norse names)
  - the Senedd (Tŷ Hywel and the Siambr)
  - the Hywel Dda Centre
  - Hywel Dda University Health Board
  - Lewis's *Topographical Dictionary*

I also reused existing non-wiki chips: the DWB `pk-*` and `k3-*` chips, `asser-giles`, `sa-hb`, `sa-ac`, `au-878`, `gerald-desc-4`, `armes-williams`, `huws-hmc`, and the `g03`, `g04` and `g05` chips for the Llandeilo Gospels, Dinefwr, Deganwy and Llandeilo.

## Third round (the round-2 pages, fetched 17 November)

These pages were fetched and used: Lloyd vol. I parts 3 and 4, the Anglo-Saxon Chronicle on Avalon (ang09 and ang10), Fordham's Historia Brittonum, the Fordham Æthelflæd page with VCH Chester on BHO, the Monastic Wales archive records 128 and 130, Kermode's *Manx Crosses* on the Manx Notebook, the Bangor University Eliseg news page, and the Catholic Encyclopedia on Sedulius. Four fetches came back empty or failed: CODECS (navigation only), iMuseum ("Request Rejected"), Britannica (403) and the earlier Eliseg report links.

New chips:
- `g10-lloyd-sea`: Lloyd, chapter X, pp. 320–348, and the note to chapter VIII.
- `g10-lloyd-tribal`: Lloyd, pp. 42, 196, 242–3, 249, 254 and 273–5.
- `g10-hb-fordham`, `g10-asc-avalon9`, `g10-asc-avalon10` and `g10-vch-chester`.
- `g10-kermode-guriat`, `g10-bangor-eliseg`, `g10-mw-neath`, `g10-mw-whitland` and `g10-catholic-sedulius`.

I also added the 760, 778 and 784 Offa entries to the `g10-ac` note.

The 41 English sentences that were waiting were all reworded to these pages, in both languages. Taking the sentences entry by entry:
- **History of the Britons:**
  - The battle list is now from the Fordham/Lupack text, with "Agnet" as that text spells it.
  - "Shoulders/shield" became *dux bellorum*, "Arthur the soldier" and Badon.
  - The thirteen *Mirabilia* became Carn Cabal and Licat Amr.
  - Dinas Emrys and Geoffrey became the HB's own story of the mountains of Heremus and Ambrose.
  - "796/831 years" became the preface's "858th year … 24th year of Mervin".
  - Chartres and Dumville became Giles's 1848 translation and the Fordham edition.
- **Merfyn:**
  - The Mercian collapse is now told from the ASC and Lloyd, and Lloyd's own words are quoted exactly ("possessed himself of the throne of Gwynedd and the royal seat of Aberffraw").
  - Rhŷs on Gwriad became Lloyd and Kermode on the Crux Guriat.
  - Cyfoesi became "Meruin vrych o dir manaw" from Lloyd's note.
  - The Bamberg Cryptogram became the HB preface's "Mervin, king of the Britons".
  - "Merfynion" became Lloyd on the blood of Rhodri as the first qualification for rule.
- **Rhodri ap Merfyn:**
  - Ben Guy and Abergele became Lloyd on the Harleian pedigrees made in Owain ap Hywel's reign.
  - The later sons became Jesus College MS 20's "Aidan, Meuruc, Morgant".
- **Eliseg:** the Lhuyd reading and the cists became the Bangor University account.
- **Powys:**
  - Pagenses and the Cornovii became Lloyd on the men of Powys.
  - The Gwertherion became Cadell Ddyrnllug.
  - "By 717 … Mathrafal" was replaced by Lloyd, who calls that story "of modern growth", first told by David Powel in 1584.
  - Offa's attacks now come from the Annals.
  - Merfyn's share of Powys follows Lloyd: it "can only be conjectured".
- **Seisyllwg:** Gwgon's Cunedda pedigree and "no early source says that Seisyll founded the kingdom" became Lloyd on the -wg names and on Rhodri's marriage to Angharad.
- **Rhodri falls:** Ceolwulf's small kingdom and Kirby's dates became the ASC's "unwise king's thane" and Lloyd on Ceolwulf as "the last king of Mercia".
- **Revenge:**
  - Edryd Long-Hair and Charles-Edwards became Lloyd's "day of divine vengeance for Rhodri".
  - "892 Viking host from Chester" became Lloyd's 893–4 winter at Chester.
- **Vikings driven from Môn:** the burh list now comes from VCH Chester and the ASC (Eddisbury, Chirbury, Warburton, Runcorn). Thelwall, Manchester and Cledemutha are dropped as named sites.
- **Hywel rules:** "Huwal" became the ASC's "Howel, King of West-Wales", with Lloyd and Plummer.
- **Annals:**
  - The A text now comes from Lloyd.
  - B now comes from Monastic Wales: TNA E 164/1, probably Neath.
  - The D and E texts became the Cronica de Wallia: Exeter MS 3514, Whitland, 1190–1266.
  - Owain's wish is now Lloyd's "unmistakably compiled in the reign of Owain ap Hywel Dda".
  - Dropped: "five versions in four manuscripts", folios 190–193, the C text at St Davids and the Isidore/Caesar opening.
- **Morgan Hen:** Venta, Caradog Freichfras, the four cantrefi of Gwent and the Glevum etymology became Lloyd on Glywys, Meurig ap Tewdrig, Venta/Caerwent and the seven cantrefi of Morgannwg.
- **Sedulius:**
  - Hartgar and "Flamina nos Boreae" became the Catholic Encyclopedia on Liège, St Lambert's, the 90 poems, his letters and *De Rectoribus Christianis*.

**Added, so the pages stay full** (all from Lloyd unless noted, in both languages):
- **Hywel goes to Rome:** a new section, "Rome, 928", on the visit, which "finds no true parallel", with the pope and Alfred as his model. Also the charters of 928–949 and "a warm admirer … of English civilisation".
- **Hywel Dda dies:** "Higuel rex brittonum", a title given before only to Rhodri Molwynog, and Lloyd's "beginning of Welsh jurisprudence".
- **Hywel rules:** the title "Good", given by later ages only to him. I also corrected the Annals quotation (see below).
- **Morgan Hen:** "dying at a patriarchal age", his father the "Uwen Wenta cyning", and his brothers Gruffydd and Cadwgan.
- **Rhodri Mawr falls:** Gwriad, son or brother, who fell with Rhodri.

## Reworded or taken out (old English sentences)

The reason for each change follows from its tag:
- **Reworded:** the old wording came from Wikipedia. No proper source I read gives it exactly, so the sentence now says only what the new chip says. The chips are named after the arrow.
- **Taken out:** none of the proper sources I read (DWB, the old texts, Cadw, Coflein, news and university pages, the first part of Lloyd) gives this detail. The other sentences in the entry already carry its paragraph.
""" % (len(d), nrew, nrem))
for e in order:
    L.append("\n### %s\n" % e)
    for x in d:
        if x['entry']!=e: continue
        nk=",".join(x['newkeys'])
        if x['kind']=='reworded':
            L.append("- *Reworded*: \"%s\" (was %s) → now cites `%s`" % (x['old'], ",".join(x['oldkeys']), nk))
        else:
            L.append("- *Taken out*: \"%s\" (was %s)" % (x['old'], ",".join(x['oldkeys'])))
L.append(open(S+"/g10_odd.md",encoding="utf-8").read())
open(S+"/reports/g10.md","w",encoding="utf-8").write("\n".join(L)+"\n")
print("written", len(d))
