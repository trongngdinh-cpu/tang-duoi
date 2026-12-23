import asyncio


async def tai_het(tai, urls):  #: Phải là `async` vì bên trong có `await`.
    kq = await asyncio.gather(*(tai(u) for u in urls), return_exceptions=True)  #: `tai(u) for u in urls` tạo coroutine cho từng url, dấu `*` rải ra. `return_exceptions=True` nghĩa là trang nào lỗi thì trả về **object lỗi** thay vì làm hỏng tất cả.
    return {u: None if isinstance(x, Exception) else x for u, x in zip(urls, kq)}  #: `gather` giữ đúng thứ tự đưa vào nên ghép lại bằng `zip` là khớp. Gặp object lỗi thì thay bằng `None`.
