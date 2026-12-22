def dung_som(losses, kien_nhan):
    tot_nhat, cho = losses[0], 0
    for i, loss in enumerate(losses[1:], start=1):
        if loss < tot_nhat:
            tot_nhat, cho = loss, 0
        else:
            cho += 1
            if cho == kien_nhan:
                return i
    return len(losses) - 1
