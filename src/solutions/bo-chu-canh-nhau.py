def xoa_cap(s):
    st = []
    for c in s:
        if st and st[-1] == c:  #: Đỉnh stack là chữ còn sống gần nhất. Trùng thì hai chữ xóa nhau, và chữ phía dưới tự lộ ra để so tiếp.
            st.pop()
        else:
            st.append(c)
    return "".join(st)
