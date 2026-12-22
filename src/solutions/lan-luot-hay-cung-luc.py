import asyncio


async def ho_so(lay_id, lay_ten, lay_diem, email):
    ma = await lay_id(email)
    ten, diem = await asyncio.gather(lay_ten(ma), lay_diem(ma))
    return ten, diem
