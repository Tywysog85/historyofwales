"""An editor's instruction never reaches the site (audit, 29 Dec 2026, W29-131: "[Delete this paragraph.]" stood on four live
pages after an audit report was applied by script). The build stops and names the line; take the instruction, and an empty
paragraph with it, out of the text."""
import glob
import os
import re
import sys

PAT = re.compile(r"\[(?:Delete|Remove|Replace|Keep|Insert|Dileer|Dilëer|Dileu|Tynnwch|Cadwer|Mewnosoder) (?:this|the|y|yr|hwn)\b[^\]\n]{0,80}\]")


def check(root):
    hits = []
    for path in glob.glob(os.path.join(root, "src", "**", "*.py"), recursive=True):
        if os.path.basename(path) == "leftover_rule.py":
            continue
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        hits += [f"  {os.path.relpath(path, root)}:{text.count(chr(10), 0, m.start()) + 1}: {m.group(0)}" for m in PAT.finditer(text)]
    if hits:
        sys.exit("STOP: an editor's instruction is left in the text (src/leftover_rule.py). Take it out:\n" + "\n".join(hits))


if __name__ == "__main__":
    check(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
