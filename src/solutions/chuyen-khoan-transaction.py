import sqlite3

def chuyen_tk(db, a, b, tien):
    if tien <= 0:
        return False
    try:
        with db:  #: `with db` mở một giao dịch: ra khỏi khối bình thường thì ghi thật, có lỗi thì trả lại như cũ.
            for chu, them in ((a, -tien), (b, tien)):
                if db.execute("UPDATE tk SET so_du = so_du + ? WHERE chu = ?", (them, chu)).rowcount == 0:  #: `rowcount` bằng 0 nghĩa là không có tài khoản đó. `UPDATE` không trúng dòng nào thì không báo lỗi, phải tự hỏi.
                    raise LookupError(chu)
    except (sqlite3.IntegrityError, LookupError):  #: Tiền âm thì ràng buộc trong bảng báo `IntegrityError`. Để database giữ luật thì hai người rút cùng lúc cũng không lọt.
        return False
    return True
