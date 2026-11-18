import sys; sys.path.insert(0, "/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g40_ed import rep
F="src/event_more_britons.py"
L=open("/home/user/historyofwales/"+F,encoding="utf-8").read().split("\n")
en1,en2,cy1,cy2=L[81].strip()[1:-2],L[82].strip()[1:-2],L[88].strip()[1:-2],L[89].strip()[1:-2]
assert en1.startswith("Why make") and en2.startswith("The zigzag") and cy1.startswith("Pam gwneud") and cy2.startswith("Mae’r tonnau")
rep(F, [
('"## The ship of the sun",', '"## A boat of gold",'),
('"## Llong yr haul",', '"## Cwch o aur",'),
(en1, "Why make a boat of shale and gold? Amgueddfa Cymru reads the bowl as a sea-going boat: the zigzags round the base are waves, the long triangles are oars, the eyes on the prow and the stern kept the sailors safe, and the circles below the gunwale are the shields of its voyagers, or perhaps discs of the sun.[[cite:g24-museum-caergwrle-bowl]] Its materials speak of far journeys too: shale from Dorset, tin from Cornwall and gold from Ireland or Wales.[[cite:g24-museum-caergwrle-bowl]]"),
(en2, "Gold had been worked in Wales long before the bowl was made. One of the earliest gold ornaments from Wales is a lunula, a crescent-shaped collar of the early Bronze Age, and its decoration is like that on a number of the Beaker pots of Wales.[[cite:g40-museum-lunula]]"),
(cy1, "Pam gwneud cwch o siâl ac aur? Mae Amgueddfa Cymru yn darllen y bowlen fel cwch môr: tonnau yw’r igam-ogamau o gwmpas y gwaelod, rhwyfau yw’r trionglau hir, cadwai’r llygaid ar y blaen a’r starn y morwyr yn ddiogel, a’r cylchoedd dan yr ymyl yw tarianau ei mordeithwyr, neu ddisgiau’r haul efallai.[[cite:g24-museum-caergwrle-bowl]] Mae ei defnyddiau’n sôn am deithiau pell hefyd: siâl o Ddorset, tun o Gernyw ac aur o Iwerddon neu Gymru.[[cite:g24-museum-caergwrle-bowl]]"),
(cy2, "Roedd aur yn cael ei weithio yng Nghymru ymhell cyn gwneud y bowlen. Un o addurniadau aur cynharaf Cymru yw lunula, coler ar ffurf cilgant o Oes yr Efydd gynnar, ac mae ei haddurn yn debyg i’r addurn ar nifer o botiau Biceri Cymru.[[cite:g40-museum-lunula]]"),
])
