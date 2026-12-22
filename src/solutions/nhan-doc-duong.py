from functools import lru_cache

def anh_huong(canh, tu, toi):
    @lru_cache(None)
    def f(n):
        if n == toi:
            return 1
        return sum(d * f(k) for k, d in canh.get(n, {}).items())
    return f(tu)
