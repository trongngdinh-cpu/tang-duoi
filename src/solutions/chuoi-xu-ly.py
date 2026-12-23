def boc(loi, cac_lop):
    for lop in reversed(cac_lop):  #: Bọc từ trong ra ngoài, nên phải đi ngược. Lớp đầu tiên trong list sẽ nằm ngoài cùng.
        loi = (lambda lop, tiep: lambda y: lop(y, tiep))(lop, loi)  #: `lambda lop, tiep:` được gọi ngay để giữ đúng `lop` và `loi` của vòng này. Không có nó thì mọi lớp đều nhìn thấy giá trị của vòng cuối.
    return loi
