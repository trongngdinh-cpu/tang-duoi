def tinh(ds):
    st = []
    for x in ds:
        if x in ("+", "-", "*", "/"):
            b, a = st.pop(), st.pop()  #: Lấy ra **ngược** thứ tự: số lấy trước là vế phải. Đảo nhầm thì phép trừ và chia sai.
            st.append(a + b if x == "+" else a - b if x == "-" else a * b if x == "*" else int(a / b))  #: `int(a / b)` cắt về phía 0 như đề yêu cầu. `//` làm tròn xuống nên sai với số âm.
        else:
            st.append(int(x))
    return st[0]
