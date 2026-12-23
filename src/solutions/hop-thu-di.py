def dat_hang(db, don, viec):
    db.execute("BEGIN")
    try:
        db.execute("INSERT INTO don VALUES (?, ?)", don)
        for v in viec:
            db.execute("INSERT INTO thu_di(noi_dung) VALUES (?)", (v,))  #: Đơn hàng và lời nhắn nằm chung một giao dịch: có cả hai hoặc không có gì.
        db.execute("COMMIT")
    except BaseException:
        db.execute("ROLLBACK")
        raise


def chuyen(db, gui):
    n = 0
    for i, noi_dung in db.execute("SELECT id, noi_dung FROM thu_di WHERE da_gui = 0 ORDER BY id").fetchall():
        try:
            gui(i, noi_dung)
        except Exception:
            break  #: Gửi hỏng thì dừng lại, để giữ thứ tự.
        db.execute("UPDATE thu_di SET da_gui = 1 WHERE id = ?", (i,))  #: Gửi xong mới đánh dấu. Máy chết ở giữa thì thư được gửi hai lần, nên bên nhận phải biết chống trùng.
        n += 1
    return n
