def doi_xung(s):
    s = s.replace(" ", "").lower()  #: Dọn trước, so sau. `replace` trả về chuỗi mới, nên phải gán lại cho `s`.
    return s == s[::-1]  #: `s[::-1]` là chuỗi đi lùi. Phép so đã ra sẵn `True` hoặc `False`, không cần viết `if`.
