import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g10_ed import edits
edits("Hywel rules most of Wales", [
 ("first among the kings of the island who came under Athelstan, with Owain of Gwent.[[cite:g10-asc-avalon10]] J. E. Lloyd took him to be Hywel Dda, though Charles Plummer thought",
  "first among the kings of the island who came under Athelstan, with ‘Owen, King of Monmouth’.[[cite:g10-asc-avalon10]] J. E. Lloyd took them to be Hywel Dda and Owain of Gwent, though Plummer thought"),
 ("yn gyntaf o frenhinoedd yr ynys a ddaeth dan Athelstan, gydag Owain o Went.[[cite:g10-asc-avalon10]] Credai J. E. Lloyd mai Hywel Dda oedd hwn, er i Charles Plummer dybio",
  "yn gyntaf o frenhinoedd yr ynys a ddaeth dan Athelstan, gydag ‘Owen, brenin Monmouth’.[[cite:g10-asc-avalon10]] Credai J. E. Lloyd mai Hywel Dda ac Owain o Went oedd y rhain, er i Plummer dybio"),
])
edits("The Vikings driven from Môn", [
 ("Lloyd thought that some, such as Chirbury, stood on the Welsh frontier, so she and the Welsh leaders can scarcely have been on easy terms.[[cite:g10-lloyd-sea]]",
  "Lloyd judged from where her forts stood, Chirbury among them, that she and the leaders of the Welsh can scarcely have been on entirely easy terms.[[cite:g10-lloyd-sea]]"),
 ("Tybiai Lloyd fod rhai, megis Chirbury, ar y ffin â Chymru, felly prin y bu hi ac arweinwyr y Cymry ar delerau esmwyth.[[cite:g10-lloyd-sea]]",
  "Barnai Lloyd, o’r mannau lle safai ei chaerau, Chirbury yn eu plith, mai prin y bu hi ac arweinwyr y Cymry ar delerau cwbl esmwyth."+"[[cite:g10-lloyd-sea]]"),
])
F="/home/user/historyofwales/src/proper_g10.py"
t=open(F,encoding="utf-8").read()
for o,n in [("some of her forts, for instance Chirbury, were most likely built on the Welsh frontier.","some of her forts were most likely built ‘on the eastern frontier of Mercia, for instance, at Chirbury’, in which case she and the leaders of the Welsh ‘can scarcely have been upon entirely friendly and easy terms’."),
            ("codwyd rhai o’i chaerau, Chirbury er enghraifft, ar y ffin â Chymru yn ôl pob tebyg.","codwyd rhai o’i chaerau ar ffin ddwyreiniol Mersia yn ôl pob tebyg, yn Chirbury er enghraifft, ac os felly prin y bu hi ac arweinwyr y Cymry ar delerau cwbl gyfeillgar ac esmwyth.")]:
    assert t.count(o)==1,o; t=t.replace(o,n)
open(F,"w",encoding="utf-8").write(t); print("ok note")
