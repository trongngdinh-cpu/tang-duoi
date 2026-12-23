def agent(model, ham, nhiem_vu, max_buoc=10, max_tien=float("inf")):
    lich_su, tien, buoc, gan = [("nhiem_vu", nhiem_vu)], 0, 0, []

    def ra(ket_qua, ly_do):
        return {"ket_qua": ket_qua, "ly_do": ly_do, "buoc": buoc, "tien": tien, "lich_su": lich_su}

    while buoc < max_buoc:
        if tien >= max_tien:
            return ra(None, "het tien")
        b = model(list(lich_su))
        buoc, tien = buoc + 1, tien + b["tien"]
        if "xong" in b:
            return ra(b["xong"], "xong")
        ten, doi_so = b["goi"]
        if ten not in ham:
            kq = f"lỗi: không có hàm {ten}, chỉ có: {', '.join(sorted(ham))}"
        else:
            try:
                kq = str(ham[ten](**doi_so))
            except Exception as e:
                kq = f"lỗi: {type(e).__name__}: {e}"
        lich_su += [("goi", ten, doi_so), ("ket_qua", kq)]
        gan = (gan + [(ten, doi_so, kq)])[-3:]
        if len(gan) == 3 and gan[0] == gan[1] == gan[2]:
            return ra(None, "mac ket")
    return ra(None, "het buoc")
