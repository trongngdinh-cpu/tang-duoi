import asyncio

async def tim_nhieu(cau, viet, tim, n=3, k=5, k_rrf=60):
    chuan = lambda c: " ".join(c.lower().split())  #: Đưa về chữ thường và gộp khoảng trắng, để nhận ra hai câu trùng nhau.
    try:
        khac = await viet(cau, n)
    except Exception:
        khac = []  #: Khâu viết lại mà hỏng thì vẫn tìm bằng câu gốc.
    ds = {chuan(cau): cau}  #: Câu gốc luôn đứng đầu.
    for c in khac if isinstance(khac, list) else []:
        if chuan(c) and len(ds) <= n:  #: Thêm từng câu mới, bỏ câu rỗng, câu trùng, và không quá `n` câu.
            ds.setdefault(chuan(c), c)
    ds = list(ds.values())
    kq = await asyncio.gather(*map(tim, ds), return_exceptions=True)  #: Tìm song song. `return_exceptions=True` để một nhánh hỏng không kéo sập cả nhóm.
    diem, duoc = {}, []
    for i, (c, r) in enumerate(zip(ds, kq)):
        if isinstance(r, BaseException):  #: Bỏ qua nhánh hỏng.
            continue
        duoc.append(c)
        for h, x in enumerate(dict.fromkeys(r), 1):
            diem[x] = diem.get(x, 0) + (2 if i == 0 else 1) / (k_rrf + h)  #: RRF, câu gốc có trọng số gấp đôi vì nó là lời thật của người dùng.
    if not duoc:  #: Mọi nhánh đều hỏng thì phải báo, không được trả về danh sách rỗng như thể không tìm thấy gì.
        raise RuntimeError("mọi nhánh tìm đều hỏng")
    return {"ids": sorted(diem, key=lambda x: -diem[x])[:k], "cau": duoc}
