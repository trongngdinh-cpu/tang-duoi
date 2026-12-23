import random

def bao_cao(trace, kiem, n, hat=0, giam=0.05):
    nhom = {}
    for t in trace:
        nhom.setdefault((t["ngay"], t["ban"]), []).append(t)

    def dat(f, t):
        try:
            return bool(f(t))
        except Exception:
            return False

    bang, canh_bao = {}, []
    for ngay, ban in sorted(nhom):
        ds = nhom[ngay, ban]
        mau = random.Random(f"{hat}-{ngay}-{ban}").sample(ds, n) if len(ds) > n else ds  #: Hạt giống gắn với ngày, nên chạy lại báo cáo cũ vẫn bốc đúng mẫu cũ.
        nay = bang[ngay, ban] = {k: round(sum(dat(f, t) for t in mau) / len(mau), 3) for k, f in kiem.items()}
        cu = [g for g in bang if g[0] < ngay]
        cu = [g for g in cu if g[1] == ban] or cu  #: So với cùng phiên bản của hôm trước. Phiên bản mới ra thì so với bản cũ gần nhất.
        if cu:
            xua = bang[max(cu)]
            canh_bao += [(ngay, ban, k, xua[k], v) for k, v in nay.items() if xua[k] - v >= giam - 1e-9]  #: Tụt quá mức cho phép thì báo.
    return bang, canh_bao
