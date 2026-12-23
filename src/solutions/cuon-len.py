async def cuon(may, ban, so, cum, them=1, thieu=0, cho=30):
    if them <= 0 and thieu <= 0:
        raise ValueError("phải cho phép dư hoặc thiếu ít nhất một máy")
    cu, moi = list(may), []

    async def doi(ten):
        for lan in range(cho):
            if await cum.san_sang(ten):
                return True
            if lan < cho - 1:
                await cum.ngu(1)
        return False

    async def nghi(ds):
        ten = ds.pop(0)
        await cum.ngung_nhan(ten)
        await cum.tat(ten)

    async def lui(vua):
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

    while cu or len(moi) < so:
        while cu and len(cu) - 1 + len(moi) >= so - thieu and (len(moi) >= so or len(cu) + len(moi) >= so + them):
            await nghi(cu)
        vua = []
        while len(moi) + len(vua) < so and len(cu) + len(moi) + len(vua) < so + them:
            try:
                vua.append(await cum.bat(ban))
            except Exception:
                return await lui(vua)
        for i, ten in enumerate(list(vua)):
            if not await doi(ten):
                moi += vua[:i]
                return await lui(vua[i:])
        moi += vua
        while cu and len(cu) - 1 + len(moi) >= so - thieu:
            await nghi(cu)
    return "xong", moi
