#!/bin/bash
# Merge origin/main into the branch even when helpers have uncommitted edits in files main also changed.
# Each such file gets main's change merged into the helper's copy (3-way); stops if any conflict.
cd /home/user/historyofwales
M=/tmp/claude-0/-home-user/2fa35971-2b81-55ea-b741-a3dd13195a9e/scratchpad/mrg; mkdir -p $M
files=$(git merge --no-edit origin/main 2>&1 | grep -P "^\t" | tr -d '\t')
[ -z "$files" ] && { git log --oneline -1; exit 0; }
for f in $files; do b=$(basename $f)
  cp $f $M/$b.work; git show HEAD:$f > $M/$b.base; git show origin/main:$f > $M/$b.theirs; cp $M/$b.work $M/$b.merged
  git merge-file $M/$b.merged $M/$b.base $M/$b.theirs || { echo "CONFLICT in $f"; exit 1; }
  python3 -c "import ast;ast.parse(open('$M/$b.merged').read())" || { echo "PARSE FAIL $f"; exit 1; }
done
for f in $files; do b=$(basename $f); cmp -s $f $M/$b.work || { echo "CHANGED meanwhile $f"; exit 1; }; done
git checkout -q -- $files && git merge -q --no-edit origin/main || exit 1
for f in $files; do b=$(basename $f); cp $M/$b.merged $f; done
echo "merged with helper edits kept: $files"; git log --oneline -1
