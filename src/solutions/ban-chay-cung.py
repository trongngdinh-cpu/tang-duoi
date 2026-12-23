def mua_cung(db):
    return db.execute(
        "SELECT a.mon, b.mon, COUNT(*) AS n FROM chi_tiet a JOIN chi_tiet b ON a.don_id = b.don_id AND a.mon < b.mon "  #: Ghép bảng với chính nó: hai món cùng một đơn. `a.mon < b.mon` để không ghép món với chính nó, và mỗi cặp chỉ tính một chiều.
        "GROUP BY a.mon, b.mon HAVING n >= 2 ORDER BY n DESC, a.mon, b.mon"
    ).fetchall()
