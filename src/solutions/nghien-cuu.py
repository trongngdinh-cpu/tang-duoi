import asyncio
from copy import deepcopy

async def nghien_cuu(cau_hoi, tach, tim, hoi_them, max_tim=20, kien_nhan=2, cung_luc=4):
    so, theo_y, hong, da_tim, te, cua = [], {}, [], set(), 0, asyncio.Semaphore(cung_luc)

    def ra(ly_do):
        return {"y": so, "hong": hong, "so_tim": len(da_tim), "ly_do": ly_do}

    async def mot(c):
        async with cua:
            try:
                return await tim(c)
            except Exception:
                return None

    cau = tach(cau_hoi)
    while True:
        moi = [c for c in dict.fromkeys(cau) if c not in da_tim][:max_tim - len(da_tim)]
        if not moi:
            return ra("du")
        da_tim.update(moi)
        truoc_do = len(so)
        for c, kq in zip(moi, await asyncio.gather(*map(mot, moi))):
            if kq is None:
                hong.append(c)
            for m in kq or []:
                k = m["y"].strip().lower()
                if k not in theo_y:
                    theo_y[k] = {"y": m["y"], "nguon": []}
                    so.append(theo_y[k])
                if m["nguon"] not in theo_y[k]["nguon"]:
                    theo_y[k]["nguon"].append(m["nguon"])
        te = 0 if len(so) > truoc_do else te + 1
        if te >= kien_nhan:
            return ra("bao hoa")
        if len(da_tim) >= max_tim:
            return ra("het phep")
        cau = hoi_them(cau_hoi, deepcopy(so))
