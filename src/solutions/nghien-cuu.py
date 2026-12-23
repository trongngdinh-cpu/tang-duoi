import asyncio
from copy import deepcopy

async def nghien_cuu(cau_hoi, tach, tim, hoi_them, max_tim=20, kien_nhan=2, cung_luc=4):
    so_tay, theo_y, hong, da_tim, te, cua = [], {}, [], set(), 0, asyncio.Semaphore(cung_luc)  #: Sổ các ý, bảng tra ý theo chữ, câu tìm hỏng, câu đã tìm, số vòng trắng tay, và cửa giới hạn số lần tìm cùng lúc.

    def ra(ly_do):
        return {"y": so_tay, "hong": hong, "so_tim": len(da_tim), "ly_do": ly_do}

    async def mot(c):
        async with cua:  #: Xếp hàng qua cửa: tối đa `cung_luc` lần tìm chạy một lúc.
            try:
                return await tim(c)
            except Exception:
                return None  #: Một lần tìm hỏng không được làm hỏng cả cuộc nghiên cứu.

    cau = tach(cau_hoi)
    while True:
        moi = [c for c in dict.fromkeys(cau) if c not in da_tim][:max_tim - len(da_tim)]  #: Bỏ câu trùng, câu đã tìm, và cắt theo ngân sách còn lại.
        if not moi:  #: Không còn gì để hỏi thêm.
            return ra("du")
        da_tim.update(moi)
        truoc_do = len(so_tay)
        for c, kq in zip(moi, await asyncio.gather(*map(mot, moi))):  #: Cả vòng chạy song song, rồi xử lý kết quả theo đúng thứ tự câu hỏi.
            if kq is None:
                hong.append(c)
            for m in kq or []:
                k = m["y"].strip().lower()  #: Hai cách viết hoa của cùng một ý thì gộp làm một.
                if k not in theo_y:
                    theo_y[k] = {"y": m["y"], "nguon": []}
                    so_tay.append(theo_y[k])
                if m["nguon"] not in theo_y[k]["nguon"]:  #: Ý cũ mà có nguồn mới thì ghi thêm nguồn: đó là được xác nhận.
                    theo_y[k]["nguon"].append(m["nguon"])
        te = 0 if len(so_tay) > truoc_do else te + 1  #: Vòng này không có ý nào mới thì cộng một vòng trắng tay.
        if te >= kien_nhan:
            return ra("bao hoa")
        if len(da_tim) >= max_tim:
            return ra("het phep")
        cau = hoi_them(cau_hoi, deepcopy(so_tay))  #: Đưa sổ cho model xem để nó đặt câu hỏi cho chỗ còn trống.
