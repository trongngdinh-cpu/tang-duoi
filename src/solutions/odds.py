import math

def giai_thich(p, w, tang):
    k = math.exp(w * tang)  #: Đặc trưng tăng thêm `tang` thì odds được **nhân** với số này.
    o = p / (1 - p) * k
    return k, o / (1 + o)  #: Đổi odds ngược về xác suất. Cùng một mức nhân, nhưng xác suất tăng nhiều hay ít còn tùy đang ở đâu.
