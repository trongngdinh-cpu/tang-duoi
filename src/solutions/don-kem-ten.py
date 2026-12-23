def tong_moi_khach(db):
    return db.execute(
        "SELECT ten, COUNT(don.id), COALESCE(SUM(tien), 0) AS tong FROM khach LEFT JOIN don ON don.khach_id = khach.id "  #: `LEFT JOIN` để khách chưa mua gì vẫn có mặt. `COUNT(don.id)` đếm đơn thật nên ra 0 cho họ. `SUM` của không có gì là `NULL`, `COALESCE` đổi thành 0.
        "GROUP BY khach.id ORDER BY tong DESC, ten"  #: Gom theo `khach.id` chứ không theo tên, vì hai người có thể trùng tên.
    ).fetchall()
