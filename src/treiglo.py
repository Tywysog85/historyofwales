"""Welsh mutations for place names dropped into a sentence.

yn_lle("Caerdydd") -> "yng Nghaerdydd"   (nasal mutation after "yn")
meddal("Dinbych")  -> "Ddinbych"         (soft mutation, e.g. after "o", "i")

Found by the Cysill check (November 2026): templates such as
"Mwy yn {sir}" and "Diwrnod allan o {tref}" printed the place unmutated.
"""

_SOFT = [("Ll", "L"), ("Rh", "R"), ("C", "G"), ("P", "B"), ("T", "D"),
         ("G", ""), ("B", "F"), ("D", "Dd"), ("M", "F")]
_NASAL = [("C", "yng Ngh"), ("P", "ym Mh"), ("T", "yn Nh"),
          ("G", "yng Ng"), ("B", "ym M"), ("D", "yn N")]


def meddal(name):
    """Soft mutation of a capitalised place name."""
    if name.startswith(("Ch", "Ph", "Th", "Dd", "Ff", "Ng")):
        return name
    for a, b in _SOFT:
        if name.startswith(a):
            rest = name[len(a):]
            if not b:                       # G drops: Gwent -> Went
                return rest[:1].upper() + rest[1:]
            return b + rest
    return name


def o_lle(name):
    """'o' + place name: 'o Ddinbych', 'o’r Trallwng'."""
    if name.startswith("Y "):
        return "o’r " + name[2:]
    return "o " + meddal(name)


def yn_lle(name):
    """'yn' + place name, with the nasal mutation."""
    if name.startswith("Y "):
        return "yn y " + name[2:]
    if name.startswith(("Ch", "Ph", "Th", "Dd", "Ff", "Ng")):
        return "yn " + name
    for a, b in _NASAL:
        if name.startswith(a):
            rest = name[len(a):]
            return b + rest
    if name.startswith("M"):
        return "ym " + name
    return "yn " + name
