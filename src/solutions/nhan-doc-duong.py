from functools import lru_cache

def anh_huong(canh, tu, toi):
    @lru_cache(None)
    def f(n):
        if n == toi:
            return 1
        return sum(d * f(k) for k, d in canh.get(n, {}).items())  #: Trên một đường thì nhân, có nhiều đường thì cộng. `lru_cache` để mỗi nút chỉ tính một lần, dù có hàng triệu đường đi qua nó.
    return f(tu)
