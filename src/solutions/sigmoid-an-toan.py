import math

def sigmoid(z):
    if z >= 0:
        return 1 / (1 + math.exp(-z))  #: z dương thì `exp(-z)` nhỏ, không tràn.
    e = math.exp(z)
    return e / (1 + e)  #: z rất âm thì `exp(-z)` sẽ tràn, nên dùng dạng viết khác của cùng công thức.
