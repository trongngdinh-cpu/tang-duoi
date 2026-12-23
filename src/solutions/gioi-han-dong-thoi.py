import asyncio

async def chay_gioi_han(viec, n):
    ra, chong = [None] * len(viec), enumerate(viec)  #: Mọi người làm dùng chung một `enumerate`. Ai rảnh thì lấy việc kế tiếp, nên không việc nào bị làm hai lần.

    async def nguoi_lam():
        for i, f in chong:
            ra[i] = await f()  #: Ghi vào đúng chỗ thứ `i`, nên kết quả đúng thứ tự dù xong trước hay xong sau.

    await asyncio.gather(*(nguoi_lam() for _ in range(n)))  #: Tạo đúng `n` người làm, vậy lúc nào cũng chỉ có tối đa `n` việc đang chạy.
    return ra
