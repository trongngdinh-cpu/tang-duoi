from collections import deque

def nhieu_tang(viec, luot):
    tang = [deque() for _ in luot]
    tang[0].extend(viec)
    ra = []
    while any(tang):
        i = next(k for k, q in enumerate(tang) if q)  #: Luôn lấy việc ở tầng cao nhất đang có người.
        ten, con = tang[i].popleft()
        t = min(luot[i], con)
        ra.append((ten, t))
        if con > t:  #: Dùng hết lượt mà chưa xong thì là việc nặng, đẩy xuống một tầng. Việc ngắn xong ngay nên luôn được phục vụ nhanh.
            tang[min(i + 1, len(tang) - 1)].append((ten, con - t))  #: `min` giữ việc ở tầng đáy, không rơi xuống nữa.
    return ra
