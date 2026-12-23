def tong(ds):
    s = 0
    for x in ds:
        if isinstance(x, list):  #: Gặp list con thì giao cho chính hàm này, tin rằng nó trả về đúng tổng của list con. Gặp số thì cộng luôn, đó là chỗ dừng.
            s += tong(x)
        else:
            s += x
    return s
