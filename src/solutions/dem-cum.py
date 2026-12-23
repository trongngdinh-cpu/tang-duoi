def dem_cum(n, canh):
    ke = [[] for _ in range(n)]
    for a, b in canh:
        ke[a].append(b)
        ke[b].append(a)  #: Quen nhau là hai chiều nên ghi cả hai bên.
    gap, dem = [False] * n, 0
    for i in range(n):
        if gap[i]:
            continue
        dem += 1  #: Ai chưa thuộc cụm nào thì mở ra một cụm mới, rồi kéo hết người quen vào.
        gap[i], st = True, [i]
        while st:
            for v in ke[st.pop()]:
                if not gap[v]:
                    gap[v] = True
                    st.append(v)
    return dem
