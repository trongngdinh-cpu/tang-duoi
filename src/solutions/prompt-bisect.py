from difflib import SequenceMatcher

def tim(cu, moi, dat):
    a, b = cu.split("\n"), moi.split("\n")
    ops = SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
    nho = {}

    def hong(tap):
        p = "\n".join(d for i, (t, a1, a2, b1, b2) in enumerate(ops) for d in (b[b1:b2] if i in tap else a[a1:a2]))  #: Ghép prompt từ bản cũ, chỉ áp dụng một phần các thay đổi.
        if p not in nho:
            nho[p] = not dat(p)
        return nho[p]

    ds = [i for i, o in enumerate(ops) if o[0] != "equal"]
    if hong(()) or not hong(ds):
        raise ValueError("bản cũ phải đạt và bản mới phải hỏng")
    n = 2
    while len(ds) > 1:
        phan = [ds[len(ds) * i // n:len(ds) * (i + 1) // n] for i in range(n)]  #: Chia các thay đổi thành nhiều phần, tìm phần tự nó đã đủ gây hỏng.
        k = next((p for p in phan if hong(p)), None)
        if k is not None:
            ds, n = k, 2
            continue
        k = next((r for p in phan for r in [[x for x in ds if x not in p]] if hong(r)), None)  #: Không có thì thử bỏ từng phần ra, xem bỏ phần nào mà vẫn hỏng.
        if k is not None:
            ds, n = k, max(n - 1, 2)
        elif n >= len(ds):
            break
        else:
            n = min(2 * n, len(ds))  #: Vẫn không thu hẹp được thì chia nhỏ hơn.
    return [(a[ops[i][1]:ops[i][2]], b[ops[i][3]:ops[i][4]]) for i in ds], len(nho)
