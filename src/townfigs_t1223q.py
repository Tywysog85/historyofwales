# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 23 December 2026 (batch t1223q): Fishguard,
Pontrhydfendigaid and Tongwynlais. Each photo was checked on Geograph for its place (title, description and position)
and looked at before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "fishguard-lowertown": fig("fishguard", "7004543", "Colin Smith", 640, 480,
                               "The tidal harbour of Fishguard’s Lower Town at the mouth of the Gwaun, at low tide, seen from the Marine Walk",
                               "Harbwr llanw’r Cwm, Abergwaun, wrth aber y Gwaun, ar drai, o’r Rhodfa Forol"),
    "fishguard-fort": fig("fishguard", "7004548", "Colin Smith", 640, 480,
                          "Fishguard Fort on Castle Point, built from 1781, with its cannon facing the sea and the ruined storehouse below",
                          "Caer Abergwaun ar Bentir y Castell, a godwyd o 1781, â’i chanonau’n wynebu’r môr a’r storfa adfeiliedig islaw"),
    "fishguard-royaloak": fig("fishguard", "7823794", "Jeff Buck", 640, 427,
                              "The Royal Oak on the Square in Fishguard, where the French surrender of 1797 was agreed",
                              "Y Royal Oak ar y Sgwâr yn Abergwaun, lle cytunwyd ar ildio’r Ffrancod yn 1797"),
    "pontrhydfendigaid-bridge": fig("pontrhydfendigaid", "819683", "Stephen Elwyn Roddick", 640, 480,
                                    "The old stone bridge over the Teifi at Pontrhydfendigaid, seen from the riverbank",
                                    "Yr hen bont garreg dros Deifi ym Mhontrhydfendigaid, o lan yr afon"),
    "pontrhydfendigaid-chapel": fig("pontrhydfendigaid", "2554493", "Jeremy Bolwell", 640, 480,
                                    "Rhydfendigaid Calvinistic Methodist chapel, built in 1859–60, in Pontrhydfendigaid",
                                    "Capel y Methodistiaid Calfinaidd Rhydfendigaid, a godwyd yn 1859–60, ym Mhontrhydfendigaid"),
    "pontrhydfendigaid-plaque": fig("pontrhydfendigaid", "6902947", "Philip Halling", 640, 640,
                                    "The blue plaque to Caradoc Jones, the first Welshman to climb Everest, on the Red Lion in Pontrhydfendigaid",
                                    "Y plac glas i Caradoc Jones, y Cymro cyntaf i ddringo Everest, ar y Red Lion ym Mhontrhydfendigaid"),
    "tongwynlais-castellcoch": fig("tongwynlais", "1938404", "Philip Halling", 480, 640,
                                   "The high walls and a tall tower of Castell Coch, rebuilt by William Burges above Tongwynlais",
                                   "Muriau uchel a thŵr tal Castell Coch, a ailgodwyd gan William Burges uwchben Tongwynlais"),
    "tongwynlais-drawingroom": fig("tongwynlais", "3768505", "Richard Croft", 640, 427,
                                   "The drawing room at Castell Coch, with its painted walls, vaulted ceiling and the Three Fates above the fireplace",
                                   "Yr ystafell groeso yng Nghastell Coch, â’i muriau paentiedig, ei nenfwd bwaog a’r Tair Tynged uwchben y lle tân"),
    "tongwynlais-stmichael": fig("tongwynlais", "2188937", "John Lord", 640, 480,
                                 "St Michael and All Angels, Tongwynlais, opened in 1877, with Castell Coch on the wooded hillside behind",
                                 "Eglwys Sant Mihangel a’r Holl Angylion, Tongwynlais, a agorodd yn 1877, â Chastell Coch ar y llethr coediog y tu ôl"),
})
