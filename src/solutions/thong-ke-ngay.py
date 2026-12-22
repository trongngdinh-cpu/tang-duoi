def theo_thang(db):
    return db.execute(
        "SELECT substr(ngay, 1, 7) AS thang, COUNT(*) AS so, SUM(tien), MAX(tien) FROM don GROUP BY thang HAVING so >= 2 ORDER BY thang"
    ).fetchall()
