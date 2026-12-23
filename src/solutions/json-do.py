import json

def doc_do(s):
    # Quét một lượt: ghi lại ngoặc đang mở và trạng thái trong chuỗi tại mỗi vị trí cắt
    mo, trong, thoat, moc = [], False, False, [("", False)]
    for c in s:
        if trong:
            if thoat:
                thoat = False
            elif c == "\\":
                thoat = True
            elif c == '"':
                trong = False
        elif c == '"':  #: Ngoặc nằm trong chuỗi thì không tính là ngoặc.
            trong = True
        elif c in "{[":
            mo.append("}" if c == "{" else "]")
        elif c in "}]":
            mo.pop()
        moc.append(("".join(reversed(mo)), trong))  #: Ở mỗi vị trí, ghi lại cần đóng những gì nếu dừng tại đây.
    for i in range(len(s), 0, -1):  #: Thử từ cuối lùi dần, tới khi đóng ngoặc xong thì đọc được.
        dong, trong = moc[i]
        if not trong and i == len(s) and (s[-1].isalnum() or s[-1] in "+-."):
            continue  # số hoặc từ khóa ở cuối, chưa biết đã hết chưa  #: Số ở cuối có thể còn đang viết: `1` có thể sắp thành `15`.
        if not trong and i < len(s) and (s[i - 1].isalnum() or s[i - 1] in "+-.") and (s[i].isalnum() or s[i] in "+-."):
            continue  # đang cắt ngang một số hoặc từ khóa
        if not trong and s[:i].rstrip()[-1:] in tuple("+-.0123456789") and i < len(s) and s[i:].strip() == "":
            pass
        try:
            return json.loads(s[:i] + ('"' if trong else "") + dong)
        except json.JSONDecodeError:
            continue
    return None
