def quyet(diem, san=0.3, cach=0.1):
    if not diem or diem[0] < san:
        return "khong co"
    if len(diem) > 1 and diem[1] >= san and diem[0] - diem[1] < cach:
        return "hoi lai"
    return "tra loi"
