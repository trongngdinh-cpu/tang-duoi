def doi_xung(s):
    trai, phai = 0, len(s) - 1
    while trai < phai:
        if not s[trai].isalnum():
            trai += 1
        elif not s[phai].isalnum():
            phai -= 1
        elif s[trai].lower() != s[phai].lower():
            return False
        else:
            trai, phai = trai + 1, phai - 1
    return True
