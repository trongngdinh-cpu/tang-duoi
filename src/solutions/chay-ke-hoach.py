import asyncio

async def chay(ke_hoach, ham):
    viec = {}

    async def mot(v):
        can = {k: x[1:] for k, x in v["doi_so"].items() if isinstance(x, str) and x.startswith("$")}
        kq = {i: await viec[i] for i in dict.fromkeys(can.values())}
        hong = [w["id"] for w in ke_hoach if w["id"] in kq and kq[w["id"]][0] != "ok"]
        if hong:
            return "bo", hong
        try:
            return "ok", await ham[v["ham"]](**(v["doi_so"] | {k: kq[i][1] for k, i in can.items()}))
        except Exception as e:
            return "loi", f"{type(e).__name__}: {e}"

    for v in ke_hoach:
        viec[v["id"]] = asyncio.create_task(mot(v))
    return {i: await t for i, t in viec.items()}
