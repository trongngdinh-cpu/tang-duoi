def tach_duoc(s, tu_dien):
    f = [True] + [False] * len(s)  #: `f[i]` là "i ký tự đầu có tách được không". Chuỗi rỗng thì tách được.
    for i in range(1, len(s) + 1):
        f[i] = any(len(t) <= i and f[i - len(t)] and s[i - len(t):i] == t for t in tu_dien)  #: Từ cuối cùng là `t`, vậy phần đứng trước nó phải tách được. Phần đó đã tính rồi.
    return f[-1]
