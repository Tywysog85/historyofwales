"""g05 helper: apply marker/text edits to ADD entries (en and cy twin) in event_more_medieval.py.
usage: python3 g05edit.py ops.py   (ops.py defines OPS = [...])
ops:
  ("k", entry, i, old_keys, new_keys, n)   replace [[cite:old_keys]] by [[cite:new_keys]] in en and cy paragraph i
                                           (n = occurrence index within the paragraph, or None for all). new_keys "" deletes marker.
  ("t", entry, i, en_old, en_new, cy_old, cy_new)   exact text replace (once) in en and cy paragraph i
  ("show", entry, i)
  ("p", entry, i, en_new, cy_new)   replace whole en and cy paragraph i
"""
import re, sys
F = '/home/user/historyofwales/src/event_more_medieval.py'


def spans(t, name):
    start = t.index('ADD["%s"] = dict(en=[' % name)
    end = t.index('\n])\n', start) + 4
    mid = t.index('], cy=[', start)
    assert mid < end
    def items(a, b):
        out = []
        for m in re.finditer(r'^    "(.*)",$', t[a:b], re.M):
            out.append((a + m.start(1), a + m.end(1)))
        return out
    return items(start, mid), items(mid, end)


def apply(t, op):
    kind = op[0]
    if kind == "show":
        en, cy = spans(t, op[1])
        print(t[en[op[2]][0]:en[op[2]][1]]); print(t[cy[op[2]][0]:cy[op[2]][1]])
        return t
    en, cy = spans(t, op[1])
    i = op[2]
    assert len(en) == len(cy), (op[1], len(en), len(cy))
    # do cy first (later in file) so en offsets stay valid
    pairs = [(cy[i], 'cy'), (en[i], 'en')]
    for (a, b), lang in pairs:
        p = t[a:b]
        if kind == "k":
            _, _, _, old, new, n = op
            om = '[[cite:%s]]' % old
            nm = ('[[cite:%s]]' % new) if new else ''
            cnt = p.count(om)
            assert cnt >= 1, (op, lang, p[:80])
            if n is None:
                p2 = p.replace(om, nm)
            else:
                idx = -1
                for _ in range(n + 1):
                    idx = p.index(om, idx + 1)
                p2 = p[:idx] + nm + p[idx + len(om):]
        elif kind == "p":
            p2 = op[3] if lang == 'en' else op[4]
            assert '"' not in p2 and '\n' not in p2
        elif kind == "t":
            old, new = (op[3], op[4]) if lang == 'en' else (op[5], op[6])
            assert p.count(old) == 1, (op[1], i, lang, old, p.count(old))
            p2 = p.replace(old, new)
        else:
            raise ValueError(kind)
        t = t[:a] + p2 + t[b:]
    return t


if __name__ == '__main__':
    ns = {}
    exec(open(sys.argv[1], encoding='utf-8').read(), ns)
    t = open(F, encoding='utf-8').read()
    for op in ns['OPS']:
        t = apply(t, op)
    open(F, 'w', encoding='utf-8').write(t)
    print('applied', len(ns['OPS']))
