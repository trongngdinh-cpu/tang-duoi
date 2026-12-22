def tong_moi_khach(db):
    return db.execute(
        "SELECT ten, COUNT(don.id), COALESCE(SUM(tien), 0) AS tong FROM khach LEFT JOIN don ON don.khach_id = khach.id "
        "GROUP BY khach.id ORDER BY tong DESC, ten"
    ).fetchall()
