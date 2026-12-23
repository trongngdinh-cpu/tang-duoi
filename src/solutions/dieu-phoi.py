import asyncio

async def dieu_phoi(nhiem_vu, chia, tho, gop, max_tho=3, han=5.0, ngan_sach=100, lai=1):
    viec, cua, token = chia(nhiem_vu), asyncio.Semaphore(max_tho), 0  #: Danh sách việc con, cửa giới hạn số thợ chạy cùng lúc, và tổng token đã tiêu.

    async def mot(v):
        nonlocal token  #: Hàm bên trong được phép sửa biến của hàm bên ngoài.
        async with cua:
            for _ in range(lai + 1):
                if token >= ngan_sach:  #: Hết ngân sách thì không nhận thêm việc.
                    return None
                try:
                    kq, n = await asyncio.wait_for(tho(v), han)  #: Mỗi thợ có hạn giờ. Quá giờ thì bị hủy và làm lại.
                except Exception:
                    continue
                token += n
                return kq
        return None

    kq = await asyncio.gather(*map(mot, viec))  #: Chạy mọi việc, kết quả về đúng thứ tự ban đầu.
    hong = sum(k is None for k in kq)
    return {"tra_loi": gop(nhiem_vu, list(zip(viec, kq))) if hong < len(viec) else None, "token": token, "hong": hong}  #: Có ít nhất một thợ xong thì vẫn tổng hợp, kèm số thợ hỏng để người đọc biết là thiếu. Hỏng hết thì không bịa ra câu trả lời.
