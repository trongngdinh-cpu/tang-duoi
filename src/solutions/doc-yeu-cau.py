def doc(chu):
    ra = {}  #: Tên package là key, phiên bản là value.
    for dong in chu.split("\n"):  #: Cắt nội dung thành từng dòng.
        dong = dong.split("#")[0].strip()  #: Cắt ở dấu `#`, lấy phần `[0]` phía trước, rồi bỏ khoảng trắng thừa. Dòng không có `#` thì `split` vẫn trả về một phần, nên `[0]` luôn an toàn.
        if not dong:  #: Dòng trống, hoặc dòng chỉ có ghi chú, giờ đều thành chuỗi rỗng.
            continue  #: Bỏ dòng này, sang dòng sau.
        phan = [p.strip() for p in dong.split("==")]  #: Cắt ở `==` rồi dọn khoảng trắng từng phần.
        ra[phan[0]] = phan[1] if len(phan) > 1 else None  #: Có hai phần thì phần sau là phiên bản. Chỉ có một phần nghĩa là không ghi phiên bản.
    return ra  #: Ngang hàng với `for`, chạy sau khi đã đọc hết.
