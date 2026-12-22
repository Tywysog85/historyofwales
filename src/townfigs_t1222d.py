# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222d): New Quay, Neyland and
Penygroes. Each photo was checked on Geograph for its place (title, description and position) and looked at before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "new-quay-pier1835": fig("new-quay", "2675850", "Stuart Logan", 640, 427,
                             "The stone pier of 1835 curving round New Quay harbour, seen from the hill above the town",
                             "Pier carreg 1835 yn crymu o amgylch harbwr Cei Newydd, o’r bryn uwchben y dref"),
    "new-quay-tabernacle": fig("new-quay", "6026738", "Eirian Evans", 551, 640,
                               "Tabernacle, the Calvinistic Methodist chapel of New Quay, where the revival of 1904 began",
                               "Y Tabernacl, capel y Methodistiaid Calfinaidd yng Nghei Newydd, lle dechreuodd diwygiad 1904"),
    "new-quay-llwchaiarn": fig("new-quay", "1874667", "David Purchase", 640, 480,
                               "The Church of St Llwchaiarn, New Quay, rebuilt in 1863–65, with its short stone spire",
                               "Eglwys Sant Llwchaearn, Cei Newydd, a ailgodwyd yn 1863–65, â’i meindwr carreg byr"),
    "neyland-haven": fig("neyland", "533187", "Philip Halling", 640, 426,
                         "Neyland on the northern shore of Milford Haven, seen from the water",
                         "Neyland ar lan ogleddol Aberdaugleddau, o’r dŵr"),
    "neyland-gwr-rails": fig("neyland", "3204154", "Gordon Hatton", 640, 345,
                             "The railing along the old railway quay at Neyland, made from old Great Western Railway rails",
                             "Y rheiliau ar hyd hen gei’r rheilffordd yn Neyland, wedi’u gwneud o hen gledrau Rheilffordd y Great Western"),
    "neyland-brunel": fig("neyland", "4217244", "Arthur C Harris", 424, 640,
                          "The bronze statue of Isambard Kingdom Brunel by the old quay at Neyland",
                          "Cerflun efydd Isambard Kingdom Brunel ger yr hen gei yn Neyland"),
    "penygroes-crossroads": fig("penygroes", "7565761", "DS Pugh", 640, 464,
                                "The crossroads at the heart of Penygroes, where Victoria Road meets Water Street",
                                "Y groesffordd yng nghanol Pen-y-groes, lle mae Ffordd Victoria yn cwrdd â Stryd y Dŵr"),
    "penygroes-muriau": fig("penygroes", "1068287", "Eirian Evans", 640, 477,
                            "Muriau on Water Street, Penygroes, built as an inn and farmhouse in 1823, with its shop-front of about 1923",
                            "Muriau ar Stryd y Dŵr, Pen-y-groes, a godwyd yn dafarn a ffermdy yn 1823, â’i ffenestr siop o tua 1923"),
    "penygroes-tollhouse": fig("penygroes", "3740706", "Chris Andrews", 640, 480,
                               "The old toll cottage on the turnpike road just east of Penygroes, of granite banded with slate, with a patterned slate roof",
                               "Hen fwthyn tollborth y ffordd dyrpeg ychydig i’r dwyrain o Ben-y-groes, o wenithfaen â bandiau o lechi, a tho llechi patrymog"),
})
