import asyncio


async def chay_gioi_han(viec, k):
    cua = asyncio.Semaphore(k)  #: Như bãi xe có k chỗ. Hết chỗ thì xe sau đứng chờ.

    async def boc(v):
        async with cua:
            return await v()  #: Lời gọi nằm **trong** khối `async with`, nên chỉ có k cái chạy cùng lúc. Xong là tự nhả chỗ, kể cả khi lỗi.
    return await asyncio.gather(*(boc(v) for v in viec))  #: Giao hết việc một lượt. `gather` giữ kết quả đúng thứ tự đưa vào, không theo thứ tự xong.
