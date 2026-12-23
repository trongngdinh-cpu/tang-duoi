def cat(hoi_thoai, dem, toi_da):
    n = 1 if hoi_thoai and hoi_thoai[0][0] == "system" else 0  #: Lời dặn của hệ thống luôn được giữ lại.
    dau, than = hoi_thoai[:n], hoi_thoai[n:]
    con = toi_da - sum(map(dem, dau))
    for i in range(len(than)):
        if than[i][0] == "user" and sum(map(dem, than[i:])) <= con:  #: Cắt từ đầu, và phải bắt đầu bằng lượt của người dùng, nếu không hội thoại bị cụt nghĩa.
            return dau + than[i:]
    raise ValueError("lượt cuối cùng cũng không vừa")  #: Không vừa thì báo ra, đừng cắt lén câu hỏi của người ta.
