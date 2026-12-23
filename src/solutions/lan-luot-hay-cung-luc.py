import asyncio


async def ho_so(lay_id, lay_ten, lay_diem, email):
    ma = await lay_id(email)  #: Việc này phải xong trước, vì hai việc sau cần `ma`.
    ten, diem = await asyncio.gather(lay_ten(ma), lay_diem(ma))  #: Hai việc này không cần nhau nên chạy cùng lúc: chờ bằng việc lâu nhất, không phải bằng tổng.
    return ten, diem
