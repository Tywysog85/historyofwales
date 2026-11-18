import sys; sys.path.insert(0,"/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad")
from g12_ed import edits
D="pv-jevans-dwb"
edits("John Evans reaches the Mandan",[
("John Evans was born at Gwredog Uchaf, in the parish of Llanwnda, and baptised on 14 April 1770. Later the family moved across the river Gwyrfai to Hafod Olau, Waunfawr.[[cite:pv-jevans-cy]]",
 f"John Evans was born at Waunfawr in Caernarfonshire and christened on 14 April 1770.[[cite:{D}]]"),
("Ganed John Evans yng Ngwredog Uchaf, ym mhlwyf Llanwnda, ac fe’i bedyddiwyd ar 14 Ebrill 1770. Yn ddiweddarach symudodd y teulu dros afon Gwyrfai i Hafod Olau, y Waunfawr.[[cite:pv-jevans-cy]]",
 f"Ganed John Evans yn y Waunfawr, Sir Gaernarfon, ac fe’i bedyddiwyd ar 14 Ebrill 1770.[[cite:{D}]]"),
("Many in Wales believed that the Welsh Indians were the Mandan people, and it was to them that Evans was bound.[[cite:pv-jevans-cy]]",
 f"In 1792 he agreed to go with Iolo Morganwg to visit the Welsh Indians who were said to live on the upper reaches of the Missouri, and when Iolo withdrew, Evans went on alone.[[cite:{D}]]"),
("Credai llawer yng Nghymru mai pobl y Mandan oedd yr Indiaid Cymreig, ac atyn nhw yr oedd Evans yn mynd.[[cite:pv-jevans-cy]]",
 f"Yn 1792 cytunodd i fynd gydag Iolo Morganwg i ymweld â’r Indiaid Cymreig y dywedid eu bod yn byw ar ran uchaf afon Missouri, a phan dynnodd Iolo’n ôl, aeth Evans ymlaen ar ei ben ei hun.[[cite:{D}]]"),
])
