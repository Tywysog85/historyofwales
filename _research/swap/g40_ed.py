import sys
def rep(path, pairs):
    p = "/home/user/historyofwales/" + path
    t = open(p, encoding="utf-8").read()
    for old, new in pairs:
        n = t.count(old)
        assert n == 1, (n, old[:120])
        t = t.replace(old, new)
    open(p, "w", encoding="utf-8").write(t)
    print("ok", len(pairs))
