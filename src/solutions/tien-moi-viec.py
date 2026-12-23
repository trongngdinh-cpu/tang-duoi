def chon(agent, sai, nguoi, toi_thieu=0.0):
    ra, tiet_kiem = {}, 0
    for nhom, gia in nguoi.items():
        uv = [(round(gia, 9), 0, "người", gia)]  #: Người làm cũng là một lựa chọn. Bằng tiền thì chọn người.
        for ten, bang in agent.items():
            p, chay = bang[nhom]
            if p >= toi_thieu:
                t = chay + (1 - p) * sai[nhom]  #: Giá thật gồm tiền chạy cộng tiền dọn hậu quả của những lần sai.
                uv.append((round(t, 9), 1, ten, t))
        _, _, ai, t = min(uv)
        ra[nhom] = ai, round(t, 4)
        tiet_kiem += gia - t
    return ra, round(tiet_kiem, 4)
