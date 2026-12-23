def khac(cu, moi):
    so, ra = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool), []
    for k in sorted(cu.keys() | moi.keys()):  #: Gộp khóa của cả hai bên, để thấy cả thứ được thêm và thứ bị xóa.
        if k not in cu:
            ra.append(f"+ {k}: {moi[k]}")
        elif k not in moi:
            ra.append(f"- {k}: {cu[k]}")
        elif cu[k] != moi[k]:
            a, b, them = cu[k], moi[k], ""
            if so(a) and so(b) and a * b > 0:
                if b / a >= 10:
                    them = f"  (gấp {round(b / a)} lần)"  #: Thêm một số 0 là lỗi rất dễ lọt qua mắt, nên phải nói thẳng ra là gấp mấy lần.
                elif a / b >= 10:
                    them = f"  (còn 1/{round(a / b)})"
            ra.append(f"~ {k}: {a} → {b}{them}")
    return ra
