def chia_doi(n, ghet):
    ke = [[] for _ in range(n)]
    for a, b in ghet:
        ke[a].append(b)
        ke[b].append(a)
    doi = [None] * n
    for i in range(n):  #: Phải thử từ mọi người, vì đồ thị có thể có nhiều mảnh rời nhau.
        if doi[i] is not None:
            continue
        doi[i], st = 0, [i]
        while st:
            u = st.pop()
            for v in ke[u]:
                if doi[v] is None:
                    doi[v] = 1 - doi[u]  #: Người bị ghét thì sang đội kia. Không có lựa chọn nào khác.
                    st.append(v)
                elif doi[v] == doi[u]:  #: Hai người ghét nhau mà cùng đội: không có cách chia nào được.
                    return False
    return True
