def tach(url):
    giao_thuc, _, con = url.partition("://")  #: `partition` cắt ở lần gặp **đầu tiên** và luôn trả về ba mảnh, không có dấu phân cách thì mảnh sau rỗng. Nhờ vậy không phải kiểm trường hợp thiếu.
    con, _, ts = con.partition("?")  #: Tách phần sau dấu hỏi ra trước, vì trong đó có thể có dấu `/` làm hỏng bước sau.
    may, gach, duong = con.partition("/")
    may, _, cong = may.partition(":")
    return {
        "giao_thuc": giao_thuc,
        "may": may,
        "cong": int(cong) if cong else {"https": 443, "http": 80}[giao_thuc],  #: Không ghi cổng thì dùng cổng quen thuộc của giao thức.
        "duong": gach + duong or "/",  #: `+` làm trước `or`: ghép dấu gạch với đường dẫn, rỗng cả hai thì mới lấy `"/"`.
        "tham_so": {k: v for k, _, v in (p.partition("=") for p in ts.split("&") if p)},
    }
