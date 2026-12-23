from collections import deque

def duong_di(g, dau, dich):
    tu, q = {dau: None}, deque([dau])  #: `tu[v]` là đỉnh đã dẫn tới `v`. Nó kiêm luôn việc đánh dấu đã gặp.
    while q:
        u = q.popleft()  #: Lấy đỉnh gặp sớm nhất.
        if u == dich:  #: Tới đích.
            ra = []
            while u is not None:  #: Lần ngược từng bước về điểm đầu, vì điểm đầu có `tu` là `None`.
                ra.append(u)
                u = tu[u]
            return ra[::-1]  #: Đang có thứ tự từ đích về đầu nên phải đảo lại.
        for v in g[u]:
            if v not in tu:  #: Chưa gặp bao giờ.
                tu[v] = u  #: Ghi người dẫn đường ngay lúc cho vào queue.
                q.append(v)
    return None  #: Queue cạn mà chưa tới: không có đường.
