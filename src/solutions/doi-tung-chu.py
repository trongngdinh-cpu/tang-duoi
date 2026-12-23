from collections import deque

def doi_chu(dau, dich, tu_dien):
    con = set(tu_dien)
    con.discard(dau)  #: Từ xuất phát không cần đi lại.
    q = deque([(dau, 1)])
    while q:
        t, k = q.popleft()
        if t == dich:
            return k
        for i in range(len(t)):  #: Thay từng vị trí bằng từng chữ cái, rồi tra set. Nhanh hơn so với mọi từ trong từ điển.
            for c in "abcdefghijklmnopqrstuvwxyz":
                moi = t[:i] + c + t[i + 1:]
                if moi in con:
                    con.remove(moi)  #: Gặp lần đầu là đường ngắn nhất tới từ đó, nên gỡ khỏi danh sách luôn.
                    q.append((moi, k + 1))
    return 0
