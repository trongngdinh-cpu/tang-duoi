from collections import Counter

def tui(van_ban):
    tu_dien = sorted({t for v in van_ban for t in v})
    return tu_dien, [[c[t] for t in tu_dien] for c in map(Counter, van_ban)]
