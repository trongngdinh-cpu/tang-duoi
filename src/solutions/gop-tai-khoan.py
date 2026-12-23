def gop_tk(tk):
    cha = list(range(len(tk)))

    def tim(x):
        while cha[x] != x:
            cha[x] = cha[cha[x]]
            x = cha[x]
        return x

    chu = {}
    for i, (_, *emails) in enumerate(tk):
        for e in emails:
            cha[tim(i)] = tim(chu.setdefault(e, i))  #: `setdefault` cho biết ai là người đầu tiên có email này. Gộp nhóm của tài khoản đang xét với nhóm của người đó.
    nhom = {}
    for e, i in chu.items():
        nhom.setdefault(tim(i), []).append(e)  #: Gộp xong hết mới gom email theo người đại diện.
    return sorted([tk[i][0], *sorted(ds)] for i, ds in nhom.items())
