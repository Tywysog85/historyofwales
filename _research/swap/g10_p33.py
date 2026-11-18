import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g10_ed import edits
edits("Hywel rules most of Wales", [
 ("At his death the Annals of Wales call him ‘king of the Britons, called the Good’.[[cite:g10-ac]]",
  "At his death the Annals of Wales call him king of the Britons, and a later version adds ‘called the Good’.[[cite:g10-ac]] J. E. Lloyd wrote that of all the princes who ruled in Wales in the Middle Ages, he alone was honoured by later ages with the title Good, a name that came early into use from the prefaces to the lawbooks.[[cite:g10-lloyd-sea]]"),
 ("Ar ei farw mae Annales Cambriae yn ei alw’n ‘frenin y Brytaniaid, a elwir Da’.[[cite:g10-ac]]",
  "Ar ei farw mae Annales Cambriae yn ei alw’n frenin y Brytaniaid, ac mae fersiwn diweddarach yn ychwanegu ‘a elwir Da’.[[cite:g10-ac]] Ysgrifennodd J. E. Lloyd mai ef yn unig o’r holl dywysogion a fu’n teyrnasu yng Nghymru yn yr Oesoedd Canol a anrhydeddwyd gan yr oesoedd wedyn â’r teitl Da, enw a ddaeth i’w arfer yn gynnar o ragymadroddion y llyfrau cyfraith.[[cite:g10-lloyd-sea]]"),
])
edits("Rhodri Mawr falls", [
 ("A verse lament for him follows.[[cite:au-878]]",
  "A verse lament for him follows.[[cite:au-878]] With him fell Gwriad, his son in the oldest text of the Annals of Wales, his brother in the later texts and in the Brut.[[cite:g10-lloyd-sea]]"),
])
F="/home/user/historyofwales/src/proper_g10.py"
t=open(F,encoding="utf-8").read()
R=[("P. 327: on the death of Ceolwulf","Note 25: ‘Rotri et filius eius guriat a saxonibus iugulatur’ (Harl. MS. 3859); MS. B., B.T. and B. Saes. have ‘frater’ and ‘brawd’. P. 333: ‘One prince only, among the many who bore rule in Wales in the Middle Ages, was honoured by posterity with the title of “Good”’; note 48: the title does not appear in Harl. MS. 3859 or any other contemporary source, ‘but obtained an early currency from the prefaces to the editions of the Laws’. P. 327: on the death of Ceolwulf"),
   ("T. 327: ar farw Ceolwulf","Nodyn 25: ‘Rotri et filius eius guriat a saxonibus iugulatur’ (Harl. MS. 3859); mae MS. B., Brut y Tywysogion a Brenhinedd y Saeson yn rhoi ‘frater’ a ‘brawd’. T. 333: dim ond un tywysog o’r llu a fu’n teyrnasu yng Nghymru yn yr Oesoedd Canol a anrhydeddwyd gan yr oesoedd wedyn â’r teitl ‘Da’; nodyn 48: nid yw’r teitl yn Harl. MS. 3859 nac mewn unrhyw ffynhonnell gyfoes, ond daeth i’w arfer yn gynnar o ragymadroddion y Cyfreithiau. T. 327: ar farw Ceolwulf")]
for o,n in R:
    assert t.count(o)==1,o; t=t.replace(o,n)
open(F,"w",encoding="utf-8").write(t); print("ok")
