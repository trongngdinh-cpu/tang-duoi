def tang_toc(tuan_tu, nhan):
    con = tuan_tu + (1 - tuan_tu) / nhan  #: Coi tổng thời gian ban đầu là 1. Phần tuần tự giữ nguyên, phần còn lại chia đều cho các nhân.
    return 1 / con if con else float("inf")  #: Nhanh gấp mấy là thời gian cũ chia thời gian mới. `con` bằng 0 chỉ khi mọi thứ đều chia được và có vô số nhân, lúc đó là vô cực.
