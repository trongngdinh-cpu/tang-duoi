def hoan_vi(ds):
    ra, dang, dung = [], [], [False] * len(ds)

    def thu():
        if len(dang) == len(ds):
            ra.append(dang[:])  #: Phải **chép** ra. Bỏ thẳng `dang` vào thì mọi kết quả cùng chỉ vào một list, cuối cùng rỗng hết.
            return
        for i, x in enumerate(ds):
            if dung[i]:  #: Đánh dấu theo vị trí, không theo giá trị, nên có số trùng cũng không sao.
                continue
            dung[i] = True
            dang.append(x)
            thu()
            dang.pop()  #: Quay lui: trả mọi thứ về đúng như trước khi thử, rồi mới thử lựa chọn khác.
            dung[i] = False

    thu()
    return ra
