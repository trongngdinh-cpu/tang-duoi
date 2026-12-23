def vay(ban):
    if not ban:
        return []
    m, n = len(ban), len(ban[0])
    st = [(i, j) for i in range(m) for j in range(n) if ban[i][j] == "O" and (i in (0, m - 1) or j in (0, n - 1))]  #: Đi ngược câu hỏi: thay vì tìm quân bị vây, tìm quân **thoát được**, bắt đầu từ mép bàn.
    thoat = set(st)
    while st:
        a, b = st.pop()
        for x, y in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
            if 0 <= x < m and 0 <= y < n and ban[x][y] == "O" and (x, y) not in thoat:
                thoat.add((x, y))
                st.append((x, y))
    return ["".join("O" if (i, j) in thoat else "X" for j in range(n)) for i in range(m)]  #: Quân O nào không nối được ra mép thì bị ăn.
