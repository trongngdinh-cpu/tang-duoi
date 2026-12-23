def nguong(tu_tin, dung, thuong=1.0, phat=4.0):
    ds = sorted(zip(tu_tin, dung), key=lambda x: -x[0])  #: Xếp từ tự tin nhất xuống.
    tot, diem, so_dung = (float("inf"), 0, 0.0, 0.0), 0, 0  #: Mặc định là không trả lời câu nào: ngưỡng vô cùng, điểm 0.
    for i, (t, d) in enumerate(ds, 1):
        diem += thuong if d else -phat  #: Hạ ngưỡng xuống thêm một câu: đúng thì được thưởng, sai thì bị phạt nặng hơn.
        so_dung += bool(d)
        if (i == len(ds) or ds[i][0] != t) and diem > tot[1]:  #: Chỉ được cắt ở chỗ độ tự tin **thay đổi**, vì hai câu cùng độ tự tin thì phải cùng trả lời hoặc cùng bỏ.
            tot = (t, diem, round(i / len(ds), 3), round(so_dung / i, 3))  #: Ghi lại ngưỡng, điểm, tỉ lệ câu được trả lời, và tỉ lệ đúng trong số đó.
    return tot
