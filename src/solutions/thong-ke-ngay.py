def theo_thang(db):
    return db.execute(
        "SELECT substr(ngay, 1, 7) AS thang, COUNT(*) AS so, SUM(tien), MAX(tien) FROM don GROUP BY thang HAVING so >= 2 ORDER BY thang"  #: `substr(ngay, 1, 7)` cắt `2026-12-23` còn `2026-12`. `HAVING` lọc **sau** khi gom nhóm, còn `WHERE` lọc trước, nên điều kiện về số đơn phải nằm ở `HAVING`.
    ).fetchall()
