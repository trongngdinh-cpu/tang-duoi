import heapq

def mo_phong(n, doc, worker, tinh, hang_doi):
    ranh, bat_dau, gpu = [0] * worker, [], 0
    for i in range(n):
        tu, cho = heapq.heappop(ranh), i - hang_doi - worker
        if cho >= 0:
            tu = max(tu, bat_dau[cho])
        heapq.heappush(ranh, tu + doc)
        bat_dau.append(max(gpu, tu + doc))
        gpu = bat_dau[-1] + tinh
    return gpu, round(100 * n * tinh / gpu, 2)
