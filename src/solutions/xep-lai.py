import asyncio

async def xep_lai(hoi, uv, cham, k=5, lo=16, han=1.0, san=None):
    if not uv:
        return [], "ok"
    viec = {asyncio.create_task(cham(hoi, uv[i:i + lo])): i for i in range(0, len(uv), lo)}  #: Chia ứng viên thành từng lô, mỗi lô một task. Nhớ lô bắt đầu từ vị trí nào.
    xong, dang = await asyncio.wait(viec, timeout=han)  #: Chờ tối đa `han` giây, rồi đi tiếp với những gì đã có.
    for t in dang:
        t.cancel()  #: Hủy những lô quá giờ.
    if dang:
        await asyncio.gather(*dang, return_exceptions=True)  #: Chờ chúng hủy xong hẳn, để không còn task mồ côi.
    diem = {}
    for t in xong:
        if t.exception() is None:
            diem.update(enumerate(t.result(), viec[t]))  #: Lô thành công thì ghi điểm vào đúng vị trí.
    tt = "ok" if len(diem) == len(uv) else "mot phan" if diem else "du phong"  #: Đủ hết, được một phần, hay phải dùng thứ tự cũ.
    co = sorted((i for i in diem if san is None or diem[i] >= san), key=lambda i: (-diem[i], i))  #: Những ứng viên có điểm, xếp theo điểm. `san` là điểm tối thiểu.
    return (co + [i for i in range(len(uv)) if i not in diem])[:k], tt  #: Ứng viên chưa kịp chấm thì nối theo sau, giữ thứ tự của vòng một.
