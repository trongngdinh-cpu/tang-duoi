def ve_thap_phan(s):
    n = 0
    for c in s:
        n = 2 * n + (c == "1")
    return n
