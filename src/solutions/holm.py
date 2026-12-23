def holm(ps, alpha=0.05):
    m, ra = len(ps), [False] * len(ps)
    for hang, i in enumerate(sorted(range(m), key=lambda i: ps[i])):  #: Xét từ bằng chứng mạnh nhất.
        if ps[i] > alpha / (m - hang):  #: Thử càng nhiều thì càng dễ gặp may, nên ngưỡng phải khắt khe hơn. Trượt một cái là dừng, các cái sau còn yếu hơn.
            break
        ra[i] = True
    return ra
