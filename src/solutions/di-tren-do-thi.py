import heapq

def di(ke, cach, bat_dau, k, ef):
    d = cach(bat_dau)
    thay, cho, tot, n = {bat_dau}, [(d, bat_dau)], [(-d, -bat_dau)], 1  #: `cho` là các điểm sẽ đi tới, gần nhất ra trước. `tot` là các điểm tốt nhất đã gặp, xa nhất ra trước nhờ đổi dấu.
    while cho:
        d, u = heapq.heappop(cho)
        if len(tot) == ef and d > -tot[0][0]:  #: Điểm gần nhất còn chờ mà vẫn xa hơn mọi điểm đang giữ thì dừng được.
            break
        for v in ke[u]:  #: Từ mỗi điểm chỉ nhìn các hàng xóm, nên cả triệu vector mà chỉ phải đo vài trăm lần.
            if v in thay:
                continue
            thay.add(v)
            e, n = cach(v), n + 1
            if len(tot) < ef or e < -tot[0][0]:
                heapq.heappush(cho, (e, v))
                heapq.heappush(tot, (-e, -v))
                if len(tot) > ef:
                    heapq.heappop(tot)
    return [-v for _, v in sorted(tot, reverse=True)][:k], n
