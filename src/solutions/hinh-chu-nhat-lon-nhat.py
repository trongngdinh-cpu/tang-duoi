def lon_nhat(cot):
    st, tot = [], 0  #: Stack giữ các cột cao dần. Mỗi cột chờ tới khi gặp cột thấp hơn chặn bên phải.
    for i, h in enumerate(cot + [0]):  #: Thêm một cột cao 0 ở cuối để đẩy hết các cột còn chờ ra.
        while st and cot[st[-1]] >= h:
            cao = cot[st.pop()]
            trai = st[-1] + 1 if st else 0  #: Sau khi lấy ra, đỉnh mới là cột thấp hơn gần nhất bên trái. Hình chữ nhật trải từ ngay sau nó tới ngay trước cột `i`.
            tot = max(tot, cao * (i - trai))
        st.append(i)
    return tot
