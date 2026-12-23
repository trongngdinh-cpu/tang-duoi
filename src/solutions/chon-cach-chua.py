def xep_tang(du_lieu, tang):
    con = [suc for _, suc, _ in tang]
    cho, tong = {}, 0
    for ten in sorted(du_lieu, key=lambda t: (-du_lieu[t][1] / du_lieu[t][0], t)):  #: Thứ đáng nằm ở tầng nhanh nhất là thứ được đọc nhiều **trên mỗi byte**, không phải thứ được đọc nhiều nhất.
        co, doc = du_lieu[ten]
        for i, (ten_tang, _, tg) in enumerate(tang):
            if con[i] >= co:  #: Thử từ tầng nhanh nhất xuống, tầng nào còn chỗ thì đặt vào đó.
                con[i] -= co
                cho[ten] = ten_tang
                tong += doc * tg
                break
        else:  #: `else` của vòng `for` chỉ chạy khi không gặp `break`, tức là không tầng nào chứa nổi.
            raise ValueError(f"không đủ chỗ cho {ten}")
    return cho, tong
