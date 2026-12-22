def chua_mua(db):
    cau = "SELECT ten FROM khach LEFT JOIN don ON don.khach_id = khach.id WHERE don.id IS NULL ORDER BY ten"
    return [t for (t,) in db.execute(cau)]
