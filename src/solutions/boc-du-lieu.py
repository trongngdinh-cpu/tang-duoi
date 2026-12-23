import re

def boc(ten, noi_dung):
    k = 0
    while True:
        t = f"{ten}-{k}" if k else ten
        if not re.search(r"<\s*/?\s*" + re.escape(t), noi_dung, re.I):  #: Nội dung có sẵn thẻ này thì nó có thể tự đóng thẻ rồi giả làm chỉ dẫn. Đổi sang tên khác chưa xuất hiện.
            return f"<{t}>\n{noi_dung}\n</{t}>"
        k += 1
