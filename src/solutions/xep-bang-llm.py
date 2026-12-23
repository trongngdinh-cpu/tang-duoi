def xep(ds, llm, rong=20, buoc=10):
    if not 0 < buoc <= rong:
        raise ValueError("cần 0 < buoc <= rong")
    ds = list(ds)
    if len(ds) < 2:
        return ds
    a = max(0, len(ds) - rong)  #: Bắt đầu từ cuối danh sách, đẩy dần các bài hay lên đầu.
    while True:
        w = ds[a:a + rong]
        try:
            tl = llm(list(w))
        except Exception:
            tl = None
        if isinstance(tl, list):
            hop = [i - 1 for i in dict.fromkeys(tl) if isinstance(i, int) and 1 <= i <= len(w)]  #: Bỏ các số trùng và các số nằm ngoài khoảng, vì LLM có thể trả về bừa.
            ds[a:a + rong] = [w[i] for i in hop] + [x for i, x in enumerate(w) if i not in hop]  #: Bài nào LLM quên nhắc thì vẫn giữ lại, theo thứ tự cũ.
        if a == 0:
            return ds
        a = max(0, a - buoc)  #: Cửa sổ chồng lên nhau, nhờ vậy bài hay đi được từ cuối lên tới đầu.
