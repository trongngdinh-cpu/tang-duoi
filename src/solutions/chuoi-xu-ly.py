def boc(loi, cac_lop):
    for lop in reversed(cac_lop):
        loi = (lambda lop, tiep: lambda y: lop(y, tiep))(lop, loi)
    return loi
