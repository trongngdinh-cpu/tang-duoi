def xep(pod, may, dang=()):
    con, o, dat, duoi = {m: [x["cpu"], x["ram"]] for m, x in may.items()}, {m: [] for m in may}, {}, []
    ut = lambda p: p.get("uu_tien", 0)

    def vao(p, m, dau=1):
        con[m][0] -= dau * p["cpu"]
        con[m][1] -= dau * p["ram"]
        o[m].append(p) if dau == 1 else o[m].remove(p)

    vua = lambda p, cpu, ram: p["cpu"] <= cpu + 1e-9 and p["ram"] <= ram + 1e-9
    for p, m in dang:
        vao(p, m)
    for p in sorted(pod, key=lambda p: -ut(p)):  #: Việc quan trọng được chọn chỗ trước.
        hop = [m for m, x in may.items() if p.get("can", set()) <= x["nhan"] and x["cam"] <= p.get("chiu", set())]  #: Máy phải có đủ nhãn cần, và việc phải chịu được các hạn chế của máy.
        duoc = [m for m in hop if vua(p, *con[m])]
        if duoc:
            cung = lambda m: sum(q.get("nhom") == p["nhom"] for q in o[m]) if "nhom" in p else 0
            trong = lambda m: round((con[m][0] - p["cpu"]) / may[m]["cpu"] + (con[m][1] - p["ram"]) / may[m]["ram"], 9)
            m = min(duoc, key=lambda m: (cung(m), trong(m), m))  #: Tránh đặt hai bản của cùng một dịch vụ lên một máy, rồi mới chọn chỗ vừa khít nhất.
        else:
            tot = None
            for m in hop:
                cpu, ram, ds = *con[m], []
                for _, q in sorted(enumerate(o[m]), key=lambda t: (ut(t[1]), -t[0])):
                    if ut(q) >= ut(p) or vua(p, cpu, ram):  #: Hết chỗ thì đuổi bớt việc **kém** quan trọng hơn, và đuổi càng ít càng tốt.
                        break
                    ds.append(q)
                    cpu, ram = cpu + q["cpu"], ram + q["ram"]
                if vua(p, cpu, ram) and (tot is None or (len(ds), m) < tot[:2]):
                    tot = len(ds), m, ds
            if tot is None:
                continue
            _, m, ds = tot
            for q in ds:
                vao(q, m, -1)
                dat.pop(q["ten"], None)
                duoi.append(q["ten"])
        vao(p, m)
        dat[p["ten"]] = m
    return {"dat": dat, "cho": [p["ten"] for p in pod if p["ten"] not in dat and p["ten"] not in duoi], "duoi": duoi,
            "trong": {m: (round(a, 9), round(b, 9)) for m, (a, b) in con.items()}}
