def tim(doan, nguoi, nhom_cua, k, cham):
    try:
        nhom = set(nhom_cua(nguoi) or ())
    except Exception:
        nhom = set()  #: Không tra được nhóm thì coi như không thuộc nhóm nào, chỉ còn thấy tài liệu công khai.
    nhom |= {"*", "u:" + nguoi}
    duoc = [d for d in doan if nhom & d.get("cho", set()) and not nhom & d.get("cam", set())]  #: Lọc **trước** khi chấm điểm và lấy k. Lọc sau thì vừa thiếu kết quả vừa lộ là có tài liệu đó. Cấm thắng cho phép.
    diem = [cham(d) for d in duoc]
    xep = sorted(range(len(duoc)), key=lambda i: -diem[i])[:k]
    return [duoc[i]["id"] for i in xep], len(duoc)
