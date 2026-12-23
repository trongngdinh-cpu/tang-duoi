import hashlib

def nang_cap(db, buoc):
    db.execute("CREATE TABLE IF NOT EXISTS _ban(so INTEGER PRIMARY KEY, ten TEXT, bam TEXT)")  #: Database tự nhớ đã chạy tới bước nào.
    da = dict(db.execute("SELECT so, bam FROM _ban"))
    moi = {}
    for so, ten, sql in buoc:
        if so in moi:
            raise ValueError(f"trùng số {so}")
        moi[so] = ten, sql, hashlib.sha256("\n".join(sql).encode()).hexdigest()
    for so, bam in da.items():
        if so not in moi:
            raise ValueError(f"bước {so} đã chạy nhưng không còn file")
        if moi[so][2] != bam:  #: Bước đã chạy mà nội dung bị sửa thì máy này và máy khác không còn giống nhau.
            raise ValueError(f"bước {so} đã chạy rồi mà nội dung bị sửa")
    can = sorted(moi.keys() - da.keys())
    if can and da and can[0] < max(da):
        raise ValueError(f"bước {can[0]} chen vào trước bước đã chạy")
    for so in can:
        ten, sql, bam = moi[so]
        db.execute("BEGIN")  #: Mỗi bước là một giao dịch: hỏng giữa chừng thì quay về như chưa làm gì.
        try:
            for c in sql:
                db.execute(c)
            db.execute("INSERT INTO _ban VALUES (?, ?, ?)", (so, ten, bam))
            db.execute("COMMIT")
        except BaseException:
            db.execute("ROLLBACK")
            raise
    return can
