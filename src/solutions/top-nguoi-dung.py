def top(db, k):
    return db.execute(
        "SELECT khach, SUM(tien) AS tong FROM don WHERE tien > 0 GROUP BY khach ORDER BY tong DESC, khach LIMIT ?", (k,)
    ).fetchall()
