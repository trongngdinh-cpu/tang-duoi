def top(db, k):
    return db.execute(
        "SELECT khach, SUM(tien) AS tong FROM don WHERE tien > 0 GROUP BY khach ORDER BY tong DESC, khach LIMIT ?", (k,)  #: Đọc theo thứ tự chạy: lọc đơn có tiền dương, gom theo khách, cộng tiền từng nhóm, xếp giảm dần. Thêm `khach` vào `ORDER BY` để hai người bằng tiền luôn ra cùng một thứ tự.
    ).fetchall()  #: Lấy hết. `(k,)` là tuple một phần tử, dấu phẩy là bắt buộc.
