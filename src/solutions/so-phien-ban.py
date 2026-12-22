def moi_nhat(ds):
    if not ds:
        return None

    def so(v):
        phan = [int(x) for x in v.split(".")]
        while phan and phan[-1] == 0:
            phan.pop()
        return phan
    return max(ds, key=so)
