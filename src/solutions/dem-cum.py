def dem_cum(n, canh):
    ke = [[] for _ in range(n)]
    for a, b in canh:
        ke[a].append(b)
        ke[b].append(a)
    gap, dem = [False] * n, 0
    for i in range(n):
        if gap[i]:
            continue
        dem += 1
        gap[i], st = True, [i]
        while st:
            for v in ke[st.pop()]:
                if not gap[v]:
                    gap[v] = True
                    st.append(v)
    return dem
