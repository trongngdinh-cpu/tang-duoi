def tim(db, chu):
    return [i for (i,) in db.execute("SELECT id FROM don WHERE instr(khach, ?) > 0 ORDER BY id", (chu,))]  #: Dấu `?` là chỗ trống, chữ người dùng gõ đi đường riêng nên không bao giờ thành lệnh SQL. Dùng `instr` thay cho `LIKE` để dấu `%` và `_` trong chữ tìm không bị hiểu là ký tự đặc biệt.
