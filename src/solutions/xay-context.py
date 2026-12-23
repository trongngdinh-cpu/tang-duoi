def xay(phan, C, chua):
    con, cap = C - chua, {}  #: Ngân sách còn lại sau khi chừa chỗ trả lời, và số token cấp cho từng phần.
    thu_tu = sorted(phan, key=lambda p: p["uu_tien"])  #: Ưu tiên nhỏ là quan trọng hơn.
    for p in thu_tu:  #: Vòng một: ai cũng nhận mức **tối thiểu** trước.
        if p["it_nhat"] <= con:
            cap[p["ten"]] = p["it_nhat"]
            con -= p["it_nhat"]
        elif p["uu_tien"] == 0:  #: Phần bắt buộc mà không vừa thì phải báo, không được âm thầm bỏ.
            raise ValueError(f"phần bắt buộc {p['ten']} không vừa ngân sách")
    for p in thu_tu:  #: Vòng hai: chỗ còn thừa chia tiếp theo thứ tự ưu tiên.
        if p["ten"] in cap:
            them = min(con, p["token"] - cap[p["ten"]])
            cap[p["ten"]] += them
            con -= them
    return {p["ten"]: cap[p["ten"]] for p in phan if cap.get(p["ten"])}  #: Trả về theo thứ tự ban đầu của danh sách, vì đó là thứ tự xếp trong prompt.
