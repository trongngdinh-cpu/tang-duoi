async def cuon(may, ban, so, cum, them=1, thieu=0, cho=30):
    if them <= 0 and thieu <= 0:  #: Không cho dư cũng không cho thiếu thì không thay được máy nào.
        raise ValueError("phải cho phép dư hoặc thiếu ít nhất một máy")
    cu, moi = list(may), []  #: Máy chạy bản cũ và máy chạy bản mới.

    async def doi(ten):  #: Chờ một máy sẵn sàng.
        for lan in range(cho):
            if await cum.san_sang(ten):  #: Hỏi thăm tới khi máy sẵn sàng, có giới hạn số lần.
                return True
            if lan < cho - 1:
                await cum.ngu(1)
        return False

    async def nghi(ds):
        ten = ds.pop(0)
        await cum.ngung_nhan(ten)  #: Ngừng gửi khách **trước**, rồi mới tắt. Đảo lại là khách bị đứt ngang.
        await cum.tat(ten)

    async def lui(vua):  #: Lùi: tắt các máy mới vừa bật, dựng lại đủ máy cũ, rồi cho các máy mới còn lại nghỉ.
        for ten in vua:
            await cum.tat(ten)
        while moi or len(cu) < so:
            if len(cu) < so:
                ten = await cum.bat("cũ")
                await doi(ten)
                cu.append(ten)
            if moi:
                await nghi(moi)
        return "lùi", cu

    while cu or len(moi) < so:  #: Còn máy cũ, hoặc chưa đủ máy mới thì còn làm.
        while cu and len(cu) - 1 + len(moi) >= so - thieu and (len(moi) >= so or len(cu) + len(moi) >= so + them):  #: Chỉ cho máy cũ nghỉ khi số máy còn lại vẫn đủ phục vụ.
            await nghi(cu)
        vua = []
        while len(moi) + len(vua) < so and len(cu) + len(moi) + len(vua) < so + them:
            try:
                vua.append(await cum.bat(ban))  #: Bật thêm máy mới trong phạm vi được phép dư.
            except Exception:
                return await lui(vua)
        for i, ten in enumerate(list(vua)):
            if not await doi(ten):  #: Một máy mới không sẵn sàng được là lùi ngay, không đi tiếp.
                moi += vua[:i]
                return await lui(vua[i:])
        moi += vua
        while cu and len(cu) - 1 + len(moi) >= so - thieu:
            await nghi(cu)
    return "xong", moi
