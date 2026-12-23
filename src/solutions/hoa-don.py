def hoa_don(luot, gia):
    theo, bot = {}, 0
    for l in luot:
        vao, ra, cache = gia[l["model"]]
        tien = ((l["vao"] - l["cache"]) * vao + l["cache"] * cache + l["ra"] * ra) / 1e6
        theo[l["model"]] = theo.get(l["model"], 0) + tien
        bot += l["cache"] * (vao - cache) / 1e6
    tong = sum(theo.values())
    return round(tong, 4), {m: round(100 * t / tong, 1) if tong else 0.0 for m, t in theo.items()}, round(bot, 4)
