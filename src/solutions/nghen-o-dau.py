import heapq

def mo_phong(n, doc, worker, tinh, hang_doi):
    ranh, bat_dau, gpu = [0] * worker, [], 0
    for i in range(n):
        tu, cho = heapq.heappop(ranh), i - hang_doi - worker  #: Người đọc nào rảnh sớm nhất thì nhận batch kế tiếp.
        if cho >= 0:  #: Hàng đợi đầy thì người đọc phải chờ GPU lấy bớt.
            tu = max(tu, bat_dau[cho])
        heapq.heappush(ranh, tu + doc)
        bat_dau.append(max(gpu, tu + doc))  #: GPU phải chờ cả hai: batch trước tính xong **và** batch này đọc xong.
        gpu = bat_dau[-1] + tinh
    return gpu, round(100 * n * tinh / gpu, 2)  #: GPU bận bao nhiêu phần trăm. Thấp là nghẽn ở khâu đọc, mua GPU mạnh hơn không giúp gì.
