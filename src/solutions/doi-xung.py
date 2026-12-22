def doi_xung(s):
    s = s.replace(" ", "").lower()
    return s == s[::-1]
