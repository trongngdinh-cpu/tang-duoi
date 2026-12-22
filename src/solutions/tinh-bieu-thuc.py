def tinh(ds):
    st = []
    for x in ds:
        if x in ("+", "-", "*", "/"):
            b, a = st.pop(), st.pop()
            st.append(a + b if x == "+" else a - b if x == "-" else a * b if x == "*" else int(a / b))
        else:
            st.append(int(x))
    return st[0]
