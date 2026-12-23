def dat_hang(db, don, viec):
    db.execute("BEGIN")
    try:
        db.execute("INSERT INTO don VALUES (?, ?)", don)
        for v in viec:
            db.execute("INSERT INTO thu_di(noi_dung) VALUES (?)", (v,))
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
            break
        db.execute("UPDATE thu_di SET da_gui = 1 WHERE id = ?", (i,))
        n += 1
    return n
