"""So hai lần chạy rồi quyết định cho qua hay chặn."""
import math
import statistics

from .chay import dat


def so(cu: dict, moi: dict, cho_phep: float = 0.02) -> dict:
    if cu["bo"] != moi["bo"]:
        raise ValueError("hai lần chạy dùng hai bộ ca khác nhau, chạy lại bản cũ trên bộ mới")
    d = {m: dat(moi["ca"][m]) - dat(cu["ca"][m]) for m in cu["ca"]}

    def nhom(ds):
        v = [d[m] for m in ds]
        tb, se = statistics.fmean(v), statistics.stdev(v) / math.sqrt(len(v)) if len(v) > 1 else 0.0
        return {"cu": statistics.fmean(dat(cu["ca"][m]) for m in ds), "moi": statistics.fmean(dat(moi["ca"][m]) for m in ds),
                "chenh": tb, "tu": tb - 1.96 * se, "toi": tb + 1.96 * se, "so_ca": len(ds)}

    ten = sorted({c["nhom"] for c in cu["ca"].values()})
    ra = {"tong": nhom(list(d)), "nhom": {t: nhom([m for m, c in cu["ca"].items() if c["nhom"] == t]) for t in ten},
          "vua_hong": [m for m in d if d[m] < 0], "vua_sua": [m for m in d if d[m] > 0]}
    ly_do = [f"ca cấm {m} hỏng" for m, c in moi["ca"].items() if c["cam"] and dat(c) < 1]
    for t, n in [("tổng", ra["tong"]), *ra["nhom"].items()]:
        if n["so_ca"] >= 5 and n["chenh"] + 1.64 * (n["toi"] - n["chenh"]) / 1.96 < -cho_phep - 1e-12:
            ly_do.append(f"{t} tụt {-n['chenh']:.0%}")
    return {**ra, "chan": ly_do}


def bao_cao(k: dict, moi: dict) -> str:
    """Markdown gắn thẳng vào pull request. Ca vừa hỏng nằm trên cùng, vì đó là thứ người review cần đọc."""
    dong = [("**CHẶN**: " + "; ".join(k["chan"])) if k["chan"] else "**Cho qua**", ""]
    if k["vua_hong"]:
        dong += ["Vừa hỏng:", *(f"- `{m}`: {next(x['hong'][0] for x in moi['ca'][m]['chay'] if x['hong'])}" for m in k["vua_hong"][:20]), ""]
    dong += ["| Nhóm | Số ca | Cũ | Mới | Chênh | Khoảng 95% |", "|---|---|---|---|---|---|"]
    for t, n in [("tổng", k["tong"]), *k["nhom"].items()]:
        dong.append(f"| {t} | {n['so_ca']} | {n['cu']:.0%} | {n['moi']:.0%} | {n['chenh']:+.1%} | {n['tu']:+.1%} tới {n['toi']:+.1%} |")
    return "\n".join([*dong, "", f"Vừa sửa được {len(k['vua_sua'])} ca, vừa hỏng {len(k['vua_hong'])} ca."])
