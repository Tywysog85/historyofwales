import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g10_ed import edits
edits("Rhodri gains Powys", [
 (" The kingdom then stood in the path of Offa of Mercia, who attacked Powys in 760 at Hereford, and again in 778, 784 and 796.[[cite:k3-powys-wiki]]",
  "[[cite:k3-powys-wiki]] The kingdom stood in the path of Mercia. The Annals of Wales record a battle between the Britons and the Saxons at Hereford in 760, the devastation of the South Britons by Offa in 778, and of Britain by Offa in the summer of 784.[[cite:g10-ac]]"),
 (" Safai’r deyrnas wedyn yn llwybr Offa o Fersia, a ymosododd ar Bowys yn 760 yn Henffordd, ac eto yn 778, 784 a 796.[[cite:k3-powys-wiki]]",
  "[[cite:k3-powys-wiki]] Safai’r deyrnas yn llwybr Mersia. Mae Annales Cambriae yn cofnodi brwydr rhwng y Brytaniaid a’r Saeson yn Henffordd yn 760, anrheithio Brytaniaid y De gan Offa yn 778, ac anrheithio Prydain gan Offa yn haf 784.[[cite:g10-ac]]"),
 ("After Rhodri, Powys passed to his son Merfyn, while his brothers Anarawd and Cadell founded the lines of Aberffraw and Dinefwr. In time Rhodri’s grandson Hywel Dda took Powys from Merfyn’s son, Llywelyn ap Merfyn.[[cite:k3-powys-wiki]]",
  "Of Rhodri’s sons, Anarawd took Môn and the lands of Gwynedd near it, and Cadell most probably a large share of the south, but J. E. Lloyd wrote that what portion fell to Merfyn ‘can only be conjectured’. In 942, when Idwal Foel ab Anarawd fell, Rhodri’s grandson Hywel Dda made himself master of Gwynedd and, most probably, of Powys also.[[cite:g10-lloyd-sea]]"),
 ("Wedi Rhodri, aeth Powys i’w fab Merfyn, tra sefydlodd ei frodyr Anarawd a Chadell linachau Aberffraw a Dinefwr. Maes o law cymerodd ŵyr Rhodri, Hywel Dda, Bowys oddi ar fab Merfyn, Llywelyn ap Merfyn.[[cite:k3-powys-wiki]]",
  "O feibion Rhodri, cymerodd Anarawd Fôn a thiroedd Gwynedd gerllaw, a Chadell gyfran fawr o’r de yn ôl pob tebyg, ond ysgrifennodd J. E. Lloyd na ellir ond dyfalu pa ran a gafodd Merfyn. Yn 942, pan syrthiodd Idwal Foel ab Anarawd, gwnaeth ŵyr Rhodri, Hywel Dda, ei hun yn feistr ar Wynedd ac, yn fwyaf tebyg, ar Bowys hefyd.[[cite:g10-lloyd-sea]]"),
])
F="/home/user/historyofwales/src/proper_g10.py"
t=open(F,encoding="utf-8").read()
R=[("P. 338, note 66:","P. 337: in 942 Idwal Foel and his brother were slain by the English, and Hywel, ‘driving out the young heirs, made himself master of Gwynedd and, most probably, of Powys also’. P. 338, note 66:"),
   ("T. 338, nodyn 66:","T. 337: yn 942 lladdwyd Idwal Foel a’i frawd gan y Saeson, a gwnaeth Hywel, gan yrru’r etifeddion ifanc allan, ei hun yn feistr ar Wynedd ac, yn fwyaf tebyg, ar Bowys hefyd. T. 338, nodyn 66:")]
for o,n in R:
    assert t.count(o)==1,o; t=t.replace(o,n)
open(F,"w",encoding="utf-8").write(t); print("ok")
