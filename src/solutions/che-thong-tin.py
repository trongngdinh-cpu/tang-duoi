import re

MAU = [("EMAIL", re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"), str.lower),  #: Mỗi loại: tên nhãn, mẫu để tìm, và hàm đưa về dạng chuẩn để biết hai cách viết là một.
       ("THE", re.compile(r"(?<!\d)\d{4}(?:[ -]?\d{4}){3}(?!\d)"), lambda s: re.sub(r"\D", "", s)),  #: Số thẻ đứng trước số điện thoại, vì 16 số cũng chứa 10 số. `(?<!\d)` nghĩa là phía trước không được là chữ số.
       ("SDT", re.compile(r"(?<!\d)(?:\+84|0)(?:[ .-]?\d){9}(?!\d)"), lambda s: re.sub(r"\D", "", s.replace("+84", "0", 1)))]


def che(s):
    bang = {}
    for loai, mau, chuan in MAU:
        nhan = {}  #: Cùng một email xuất hiện hai lần thì dùng cùng một nhãn, để model vẫn hiểu đó là một người.

        def thay(m):
            k = chuan(m[0])
            if k not in nhan:
                nhan[k] = f"<{loai}_{len(nhan) + 1}>"
                bang[nhan[k]] = m[0]  #: Nhớ bản gốc để lát nữa trả lại.
            return nhan[k]

        s = mau.sub(thay, s)  #: Thay mọi chỗ khớp.
    return s, bang


def tra(chu, bang):  #: Đổi nhãn về bản gốc trong câu trả lời. Nhãn lạ do model bịa thì để nguyên.
    return re.sub(r"<[A-Z]+_\d+>", lambda m: bang.get(m[0], m[0]), chu)
