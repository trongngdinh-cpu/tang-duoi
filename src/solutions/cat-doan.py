import re

def cat(van_ban, toi_da, chong=1):
    cau = [c for c in re.split(r"(?<=[.!?])\s+", van_ban.strip()) if c]  #: Cắt sau dấu chấm câu, dấu câu vẫn ở lại với câu trước.
    dem = lambda ds: sum(len(c.split()) for c in ds)
    ra, dang, moi = [], [], 0
    for c in cau:
        if moi and dem(dang) + dem([c]) > toi_da:
            ra.append(" ".join(dang))
            dang, moi = dang[-chong:] if chong else [], 0  #: Mang vài câu cuối sang đoạn mới, để ý nằm vắt qua ranh giới không bị mất.
        if not moi:
            while dang and dem(dang) + dem([c]) > toi_da:  #: Phần mang sang mà làm đoạn mới quá dài thì bỏ bớt từ đầu.
                dang.pop(0)
        dang.append(c)
        moi += 1
    return ra + [" ".join(dang)] if moi else ra
