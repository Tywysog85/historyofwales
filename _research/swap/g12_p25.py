import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g12_ed import edits
F="/home/user/historyofwales/src/event_more_revival.py"
t=open(F,encoding="utf-8").read()
i=t.index('ADD["The Corwen eisteddfod"] = dict(');j=t.index("\n])",i)
lines=t[i:j].split("\n")
def L(start):
    m=[l for l in lines if l.strip().startswith('"'+start)]
    assert len(m)==1,(start,len(m)); return m[0]
def q(s): return '    "'+s+'",'
N="g12-newales-statue"; D="pv-myfyr-dwb"
edits("The Corwen eisteddfod",[
('"## Corwen in Edeirnion"','"## Glyndŵr’s country"'),
('"## Corwen yn Edeirnion"','"## Bro Glyndŵr"'),
(L("Corwen lies in the Dee valley"), q(f"Owain Glyndŵr came from a village near Corwen, and every year he is remembered on 16 September.[[cite:{N}]] Since 2007 a great statue of Owain galloping on his armoured horse, by the sculptor Colin Spofforth, has stood in the town square.[[cite:{N}]]")),
(L("Mae Corwen yn nyffryn Dyfrdwy"), q(f"Hanai Owain Glyndŵr o bentref ger Corwen, a bob blwyddyn fe’i cofir ar 16 Medi.[[cite:{N}]] Er 2007 mae cerflun mawr o Owain yn carlamu ar ei farch arfog, gan y cerflunydd Colin Spofforth, yn sefyll ar sgwâr y dref.[[cite:{N}]]")),
(L("In 1801 came the first two"), q(f"In 1798 a grand plan was made to publish the whole contents of the old manuscripts, and in 1801 came two large volumes of The Myvyrian Archaiology of Wales, with the poems of the Cynfeirdd and the Gogynfeirdd and the Bruts; a third followed in 1807.[[cite:{D}]] Owain Myfyr paid copyists to gather a fairly full collection of the works of the cywyddwyr, and he paid the costs of publishing, spending thousands of pounds.[[cite:{D}]]")),
(L("Yn 1801 daeth dwy gyfrol"), q(f"Yn 1798 lluniwyd cynllun mawreddog i gyhoeddi holl gynnwys yr hen lawysgrifau, ac yn 1801 daeth dwy gyfrol fawr The Myvyrian Archaiology of Wales, gyda gwaith y Cynfeirdd a’r Gogynfeirdd a’r Brutiau; dilynodd trydedd gyfrol yn 1807.[[cite:{D}]] Talodd Owain Myfyr i gopïwyr am gasglu gweithiau’r cywyddwyr yn weddol gyflawn, ac ef a dalai gostau’r cyhoeddi, gan wario miloedd o bunnoedd.[[cite:{D}]]")),
("When the London churchyard where he lay was bombed in the Second World War, his gravestone was in time brought home to Llanfihangel Glyn Myfyr.[[cite:pv-myfyr-wiki]]",
 f"His manuscripts and papers are kept in the British Museum.[[cite:{D}]]"),
("Pan fomiwyd y fynwent yn Llundain lle gorweddai yn yr Ail Ryfel Byd, daethpwyd â’i garreg fedd adref yn y man i Lanfihangel Glyn Myfyr.[[cite:pv-myfyr-wiki]]",
 f"Cedwir ei lawysgrifau a’i bapurau yn yr Amgueddfa Brydeinig.[[cite:{D}]]"),
])
