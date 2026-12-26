import heapq

def a_sao(ke, dau, dich, uoc):
    g, tu = {dau: 0}, {dau: None}  #: `g` là quãng thật tốt nhất tới giờ, `tu` nhớ mình tới mỗi đỉnh từ đâu.
    h = [(uoc(dau), 0, dau)]  #: Xếp hàng theo số đứng đầu là f. Số thứ hai là g lúc cho vào, để lát nữa biết nó đã cũ chưa.
    while h:
        _, d, u = heapq.heappop(h)
        if d > g[u]:  #: Đã có đường ngắn hơn tới `u` sau khi cho mục này vào heap, bỏ qua. Không chốt bằng set nên đỉnh vẫn được mở lại khi cần.
            continue
        if u == dich:  #: Chỉ kết luận khi **lấy ra**, không phải khi vừa nhìn thấy.
            duong = []
            while u is not None:
                duong.append(u)
                u = tu[u]
            return d, duong[::-1]
        for v, w in ke(u):
            if d + w < g.get(v, float("inf")):
                g[v], tu[v] = d + w, u
                heapq.heappush(h, (d + w + uoc(v), d + w, v))  #: Chỗ duy nhất khác Dijkstra: cộng thêm lời đoán vào số xếp hàng, còn `g` vẫn là quãng thật.
    return None
