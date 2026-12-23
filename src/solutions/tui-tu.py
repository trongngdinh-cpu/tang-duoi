from collections import Counter

def tui(van_ban):
    tu_dien = sorted({t for v in van_ban for t in v})  #: Từ điển chung cho mọi văn bản, để cột thứ i luôn là cùng một từ.
    return tu_dien, [[c[t] for t in tu_dien] for c in map(Counter, van_ban)]  #: Chỉ còn đếm, không còn thứ tự. "Chó cắn người" và "người cắn chó" ra giống nhau.
