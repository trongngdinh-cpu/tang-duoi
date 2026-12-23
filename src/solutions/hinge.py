def hinge(y, diem):
    m = [a * s for a, s in zip(y, diem)]  #: Dương là đúng phía, và càng lớn thì càng xa ranh giới.
    return sum(max(0, 1 - v) for v in m) / len(m), [-a if v < 1 else 0 for a, v in zip(y, m)]  #: Đúng mà còn nằm trong lề thì vẫn bị phạt. Ra ngoài lề rồi thì gradient bằng 0, điểm đó không còn ảnh hưởng gì.
