import asyncio

async def tim_nhieu(cau, viet, tim, n=3, k=5, k_rrf=60):
    chuan = lambda c: " ".join(c.lower().split())
    try:
        khac = await viet(cau, n)
    except Exception:
        khac = []
    ds = {chuan(cau): cau}
    for c in khac if isinstance(khac, list) else []:
        if chuan(c) and len(ds) <= n:
            ds.setdefault(chuan(c), c)
    ds = list(ds.values())
    kq = await asyncio.gather(*map(tim, ds), return_exceptions=True)
    diem, duoc = {}, []
    for i, (c, r) in enumerate(zip(ds, kq)):
        if isinstance(r, BaseException):
            continue
        duoc.append(c)
        for h, x in enumerate(dict.fromkeys(r), 1):
            diem[x] = diem.get(x, 0) + (2 if i == 0 else 1) / (k_rrf + h)
    if not duoc:
        raise RuntimeError("mọi nhánh tìm đều hỏng")
    return {"ids": sorted(diem, key=lambda x: -diem[x])[:k], "cau": duoc}
