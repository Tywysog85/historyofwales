import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g10_ed import edits
edits("Hywel Dda dies", [
 ("and of Edwin a few years later, and Owain ruled on in the south.", "and of Edwin a few years later, while Owain fought on in the south."),
 ("ac Edwin ychydig flynyddoedd wedyn, a pharhaodd Owain i reoli yn y de.", "ac Edwin ychydig flynyddoedd wedyn, tra parhaodd Owain i ymladd yn y de."),
])
F="/home/user/historyofwales/src/proper_g10.py"
t=open(F,encoding="utf-8").read()
old_en="907: Cadell son of Rhodri dies."
new_en="893: ‘Anarawd came to devastate Ceredigion and the Vale of Tywi.’ 900: ‘Igmond came to the isle of Mona, and fought the battle of Rhos Meilon.’ 907: Cadell son of Rhodri dies."
old_en2="954: ‘Edwin, son of Howel, died.’"
new_en2="954: ‘Edwin, son of Howel, died.’ 958: ‘Owain devastated the Gorwennydd.’ 969: ‘Mark, son of Harold, devastated Penmon.’ 970: ‘Godfrey, son of Harold, devastated Mona, and by great craft subjugated the whole island.’"
old_en3="977: ‘the Grove of Celynog the Great was devastated a second time’."
new_en3="977: ‘the Grove of Celynog the Great was devastated a second time’. 981: ‘Godfrey, son of Harold, devastated Dyved and Menevia.’"
old_cy="907: marw Cadell fab Rhodri."
new_cy="893: daeth Anarawd i ddiffeithio Ceredigion ac Ystrad Tywi. 900: daeth Igmwnd i Fôn ac ymladd brwydr Rhos Meilon. 907: marw Cadell fab Rhodri."
old_cy2="954: marw Edwin fab Hywel."
new_cy2="954: marw Edwin fab Hywel. 958: diffeithiodd Owain Gorwennydd. 969: diffeithiodd Marc fab Harald Benmon. 970: diffeithiodd Godfrey fab Harald Fôn, a thrwy ddichell fawr darostwng yr ynys gyfan."
old_cy3="977: diffeithio Clynnog Fawr yr eilwaith."
new_cy3="977: diffeithio Clynnog Fawr yr eilwaith. 981: diffeithiodd Godfrey fab Harald Ddyfed a Thyddewi."
for o,n in [(old_en,new_en),(old_en2,new_en2),(old_en3,new_en3),(old_cy,new_cy),(old_cy2,new_cy2),(old_cy3,new_cy3)]:
    assert t.count(o)==1,o; t=t.replace(o,n)
t=t.replace("the years 844 to 999","the years 681 to 1282") if False else t
open(F,"w",encoding="utf-8").write(t); print("ok brut")
