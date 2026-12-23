from collections import deque  #: Hàng đợi lấy đầu và thêm cuối đều nhanh.

def chia_luot(viec, luot, phi):
    q, gio, truoc, xong = deque(viec), 0, None, {}  #: Hàng đợi, đồng hồ, việc vừa chạy, và giờ hoàn thành của từng việc.
    while q:
        ten, con = q.popleft()  #: Lấy việc đứng đầu, kèm thời gian còn thiếu.
        if truoc not in (None, ten):  #: Chỉ tốn phí khi **đổi** sang việc khác. Việc đầu tiên, hoặc chạy tiếp chính nó, thì không.
            gio += phi
        t = min(luot, con)  #: Còn ít hơn một lượt thì chỉ chạy phần còn lại, không ngồi giữ CPU.
        gio, truoc = gio + t, ten  #: Đồng hồ chạy, ghi lại ai vừa chạy.
        if con > t:
            q.append((ten, con - t))  #: Chưa xong thì xuống cuối hàng.
        else:
            xong[ten] = gio  #: Xong thì ghi giờ.
    return xong
