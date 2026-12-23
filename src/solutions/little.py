import math

def can(luot_giay, giay, cho_moi_may, ban_toi_da=0.7, du=1):
    dang = luot_giay * giay
    du_dung = max(1, math.ceil(dang / (cho_moi_may * ban_toi_da) - 1e-9))
    return {"dang_chay": round(dang, 2), "may": du_dung + du,
            "ban": round(dang / ((du_dung + du) * cho_moi_may), 3), "ban_khi_mat": round(dang / (du_dung * cho_moi_may), 3)}
