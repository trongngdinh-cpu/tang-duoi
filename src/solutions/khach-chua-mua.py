def chua_mua(db):
    cau = "SELECT ten FROM khach LEFT JOIN don ON don.khach_id = khach.id WHERE don.id IS NULL ORDER BY ten"  #: `LEFT JOIN` giữ lại cả khách không có đơn, các cột của đơn khi đó là `NULL`. Lọc đúng những dòng đó. Phải viết `IS NULL`, vì `= NULL` không bao giờ đúng.
    return [t for (t,) in db.execute(cau)]
