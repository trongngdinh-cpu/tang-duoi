import math

def le_va_sv(X, y, w, b):
    m = [c * (sum(p * q for p, q in zip(w, x)) + b) for x, c in zip(X, y)]
    return 2 / math.hypot(*w), [i for i, v in enumerate(m) if v <= 1 + 1e-6], sum(v <= 0 for v in m)  #: Bề rộng của lề là 2/‖w‖, nên trọng số nhỏ nghĩa là lề rộng. Support vector là các điểm nằm trên lề hoặc bên trong lề.
