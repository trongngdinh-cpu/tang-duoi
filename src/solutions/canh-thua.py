def canh_thua(canh):
    cha = list(range(max((max(c) for c in canh), default=0) + 1))

    def tim(x):
        while cha[x] != x:
            cha[x] = cha[cha[x]]  #: Vừa đi lên vừa cho mỗi nút trỏ tắt lên ông. Những lần tìm sau gần như đi một bước.
            x = cha[x]
        return x

    for a, b in canh:
        x, y = tim(a), tim(b)
        if x == y:  #: Hai đầu dây đã nối được với nhau từ trước, nên dây này tạo thành vòng.
            return [a, b]
        cha[y] = x
    return None
