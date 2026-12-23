def agent(model, ham, nhiem_vu, max_buoc=10, max_tien=float("inf")):
    lich_su, tien, buoc, gan = [("nhiem_vu", nhiem_vu)], 0, 0, []  #: Lịch sử là toàn bộ trí nhớ của agent. `gan` giữ ba lần gọi gần nhất để phát hiện mắc kẹt.

    def ra(ket_qua, ly_do):  #: Mọi đường thoát đều trả về cùng một dạng, luôn kèm lý do dừng.
        return {"ket_qua": ket_qua, "ly_do": ly_do, "buoc": buoc, "tien": tien, "lich_su": lich_su}

    while buoc < max_buoc:
        if tien >= max_tien:  #: Kiểm ngân sách **trước** khi gọi model.
            return ra(None, "het tien")
        b = model(list(lich_su))  #: Đưa bản sao của lịch sử, để model giả hay thật không sửa nhầm bản gốc.
        buoc, tien = buoc + 1, tien + b["tien"]
        if "xong" in b:  #: Model nói đã xong thì trả lời luôn.
            return ra(b["xong"], "xong")
        ten, doi_so = b["goi"]
        if ten not in ham:  #: Hàm bịa: ghi lỗi vào lịch sử cho model đọc, không ném lỗi.
            kq = f"lỗi: không có hàm {ten}, chỉ có: {', '.join(sorted(ham))}"
        else:
            try:
                kq = str(ham[ten](**doi_so))  #: Chạy hàm thật.
            except Exception as e:
                kq = f"lỗi: {type(e).__name__}: {e}"
        lich_su += [("goi", ten, doi_so), ("ket_qua", kq)]  #: Ghi cả hành động lẫn kết quả. Đây là bước "quan sát".
        gan = (gan + [(ten, doi_so, kq)])[-3:]  #: Chỉ giữ ba lần cuối.
        if len(gan) == 3 and gan[0] == gan[1] == gan[2]:  #: Ba lần liền cùng hàm, cùng tham số, **cùng kết quả**: nó đang quay vòng.
            return ra(None, "mac ket")
    return ra(None, "het buoc")
