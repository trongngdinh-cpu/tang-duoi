import math

def can(luot_giay, giay, cho_moi_may, ban_toi_da=0.7, du=1):
    dang = luot_giay * giay  #: Luật Little: số việc đang chạy bằng số lượt mỗi giây nhân với thời gian mỗi lượt.
    du_dung = max(1, math.ceil(dang / (cho_moi_may * ban_toi_da) - 1e-9))  #: Không dùng tới 100% công suất, vì càng gần đầy thì hàng chờ càng dài ra rất nhanh.
    return {"dang_chay": round(dang, 2), "may": du_dung + du,
            "ban": round(dang / ((du_dung + du) * cho_moi_may), 3), "ban_khi_mat": round(dang / (du_dung * cho_moi_may), 3)}  #: Con số cuối: lúc mất một máy thì các máy còn lại bận tới mức nào.
