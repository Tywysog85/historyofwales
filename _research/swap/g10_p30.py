import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g10_ed import edits
EN_ROME=('''    "## Hywel and Æthelstan",''',
'''    "## Rome, 928",
    "The Annals of Wales give the journey in four words, ‘Higuel rex perrexit ad romam’, King Hywel went to Rome, under 928. J. E. Lloyd wrote that it ‘finds no true parallel in the life of any other Welsh prince’. Cyngen of Powys and an earlier Hywel had died at Rome, but Hywel Dda went in the full prime of his life, and came home to rule ‘with vigour and marked intelligence for twenty years’.[[cite:g10-lloyd-sea]] Lloyd thought that Hywel took Alfred as his model, for Alfred had twice visited Rome as a boy; the pope who received Hywel was either Leo VI or Stephen VII.[[cite:g10-lloyd-sea]]",
    "## Hywel and Æthelstan",''')
CY_ROME=('''    "## Hywel ac Æthelstan",''',
'''    "## Rhufain, 928",
    "Mae Annales Cambriae yn rhoi’r daith mewn pedwar gair, ‘Higuel rex perrexit ad romam’, aeth y Brenin Hywel i Rufain, dan y flwyddyn 928. Ysgrifennodd J. E. Lloyd nad oes iddi wir gymar ym mywyd yr un tywysog Cymreig arall. Roedd Cyngen o Bowys a Hywel cynharach wedi marw yn Rhufain, ond aeth Hywel Dda ar anterth ei oes, a dod adref i deyrnasu’n egnïol ac yn ddeallus iawn am ugain mlynedd.[[cite:g10-lloyd-sea]] Tybiai Lloyd i Hywel gymryd Alfred yn batrwm, oherwydd bu Alfred ddwywaith yn Rhufain yn fachgen; y pab a dderbyniodd Hywel oedd naill ai Leo VI neu Steffan VII.[[cite:g10-lloyd-sea]]",
    "## Hywel ac Æthelstan",''')
edits("Hywel goes to Rome", [
 EN_ROME, CY_ROME,
 ("and he very likely visited the court of Wessex from time to time.[[cite:k3-hywel-dwb]]\",",
  "and he very likely visited the court of Wessex from time to time.[[cite:k3-hywel-dwb]] J. E. Lloyd found that from 928 to 949 Hywel’s name is on every charter that bears Welsh names, and always first among them; in three he is the only under-king. No Welsh prince entered so heartily into Athelstan’s plan, and all that is known of Hywel, Lloyd wrote, shows him ‘a warm admirer, not only of Alfred, but also of English civilisation’. His son Edwin even bore an English name.[[cite:g10-lloyd-sea]]\","),
 ("ac mae’n debyg iawn iddo ymweld â llys Wessex o bryd i’w gilydd.[[cite:k3-hywel-dwb]]\",",
  "ac mae’n debyg iawn iddo ymweld â llys Wessex o bryd i’w gilydd.[[cite:k3-hywel-dwb]] Canfu J. E. Lloyd fod enw Hywel, o 928 hyd 949, ar bob siarter sy’n dwyn enwau Cymreig, a hynny bob tro yn gyntaf yn eu plith; mewn tair ef yw’r unig is-frenin. Ni chofleidiodd yr un tywysog Cymreig gynllun Athelstan mor galonnog, ac mae’r cyfan a wyddys am Hywel, meddai Lloyd, yn ei ddangos yn edmygydd cynnes nid yn unig o Alfred ond o wareiddiad Lloegr hefyd. Roedd hyd yn oed enw Saesneg ar ei fab Edwin.[[cite:g10-lloyd-sea]]\","),
])
F="/home/user/historyofwales/src/proper_g10.py"
t=open(F,encoding="utf-8").read()
for o,n in [("P. 335: Hywel of West Wales","Pp. 334–5: Hywel’s visit to Rome in 928 (note: ‘Higuel rex perrexit ad romam’, Harl. MS. 3859) ‘finds no true parallel in the life of any other Welsh prince’; Cyngen of Powys and ‘the unknown Hywel of 886’ died at Rome, but Hywel ‘returned to Wales to wield the sceptre with vigour and marked intelligence for twenty years’; he made Alfred, who ‘had twice visited Rome as a boy’, his model; the pope was Leo VI (928–9) or Stephen VII (929–31). P. 335: Hywel of West Wales"),
            ("P. 338, note 66:","Pp. 336–7: ‘from 928 to 949 his name is appended to every charter which has Welsh signatures and is among them placed first; in three cases he is the only under-king who joins in the grant’; no prince ‘entered so heartily into Athelstan’s design’; ‘All that is known of Hywel points him out as a warm admirer, not only of Alfred, but also of English civilisation’; ‘Edwin ap Hywel Dda bore an English name’. P. 338, note 66:"),
            ("T. 335: enwir Hywel o Orllewin Cymru","Tt. 334–5: nid oes i ymweliad Hywel â Rhufain yn 928 (nodyn: ‘Higuel rex perrexit ad romam’, Harl. MS. 3859) wir gymar ym mywyd yr un tywysog Cymreig arall; bu farw Cyngen o Bowys a ‘Hywel anhysbys 886’ yn Rhufain, ond dychwelodd Hywel i deyrnasu’n egnïol ac yn ddeallus iawn am ugain mlynedd; cymerodd Alfred, a fu ddwywaith yn Rhufain yn fachgen, yn batrwm; y pab oedd Leo VI (928–9) neu Steffan VII (929–31). T. 335: enwir Hywel o Orllewin Cymru"),
            ("T. 338, nodyn 66:","Tt. 336–7: o 928 hyd 949 mae ei enw ar bob siarter sy’n dwyn llofnodion Cymreig, a hynny’n gyntaf yn eu plith; mewn tair ef yw’r unig is-frenin yn y rhodd; ni chofleidiodd yr un tywysog gynllun Athelstan mor galonnog; mae’r cyfan a wyddys am Hywel yn ei ddangos yn edmygydd cynnes nid yn unig o Alfred ond o wareiddiad Lloegr hefyd; roedd enw Saesneg ar Edwin ap Hywel Dda. T. 338, nodyn 66:")]:
    assert t.count(o)==1,o; t=t.replace(o,n)
open(F,"w",encoding="utf-8").write(t); print("ok note")
