import asyncio

async def chay(ke_hoach, ham):
    viec = {}  #: Id của việc → task đang chạy.

    async def mot(v):
        can = {k: x[1:] for k, x in v["doi_so"].items() if isinstance(x, str) and x.startswith("$")}  #: Tham số dạng `"$a"` nghĩa là lấy kết quả của việc `a`.
        kq = {i: await viec[i] for i in dict.fromkeys(can.values())}  #: Chờ mọi việc mình cần. Việc nào không cần gì thì chạy luôn, nên tự nhiên thành song song.
        hong = [w["id"] for w in ke_hoach if w["id"] in kq and kq[w["id"]][0] != "ok"]  #: Có việc cần mà không xong thì mình cũng bỏ, và ghi rõ vì ai.
        if hong:
            return "bo", hong
        try:
            return "ok", await ham[v["ham"]](**(v["doi_so"] | {k: kq[i][1] for k, i in can.items()}))  #: Thay các dấu `$` bằng kết quả thật rồi gọi hàm.
        except Exception as e:
            return "loi", f"{type(e).__name__}: {e}"

    for v in ke_hoach:
        viec[v["id"]] = asyncio.create_task(mot(v))  #: Tạo task cho **mọi** việc ngay từ đầu, chúng tự chờ nhau.
    return {i: await t for i, t in viec.items()}  #: Gom kết quả.
