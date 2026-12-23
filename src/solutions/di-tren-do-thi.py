import heapq

def di(ke, cach, bat_dau, k, ef):
    d = cach(bat_dau)
    thay, cho, tot, n = {bat_dau}, [(d, bat_dau)], [(-d, -bat_dau)], 1
    while cho:
        d, u = heapq.heappop(cho)
        if len(tot) == ef and d > -tot[0][0]:
            break
        for v in ke[u]:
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
