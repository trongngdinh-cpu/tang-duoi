def moi_nhat(ds):
    if not ds:
        return None

    def so(v):
        phan = [int(x) for x in v.split(".")]  #: Phải đổi thành số. So bằng chữ thì `"1.10"` nhỏ hơn `"1.9"`, vì ký tự `1` đứng trước `9`.
        while phan and phan[-1] == 0:  #: `1.2` và `1.2.0` là một phiên bản, nên bỏ số 0 ở cuối trước khi so.
            phan.pop()
        return phan
    return max(ds, key=so)  #: `max` với `key` so bằng list số, nhưng trả về chuỗi gốc.
