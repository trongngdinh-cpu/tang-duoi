def dung(xs, ys):
    doc = [(y2 - y1) / (x2 - x1) for x1, x2, y1, y2 in zip(xs, xs[1:], ys, ys[1:])]  #: Độ dốc của từng đoạn thẳng.
    return ys[0], list(xs[:-1]), [d - truoc for d, truoc in zip(doc, [0, *doc])]  #: Mỗi ReLU bật lên ở một điểm gãy, và trọng số của nó là **độ dốc đổi bao nhiêu** tại đó. Đủ nhiều đoạn thì vẽ được đường cong bất kỳ.
