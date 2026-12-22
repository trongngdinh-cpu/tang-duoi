def chia_doi(n, ghet):
    ke = [[] for _ in range(n)]
    for a, b in ghet:
        ke[a].append(b)
        ke[b].append(a)
    doi = [None] * n
    for i in range(n):
        if doi[i] is not None:
            continue
        doi[i], st = 0, [i]
        while st:
            u = st.pop()
            for v in ke[u]:
                if doi[v] is None:
                    doi[v] = 1 - doi[u]
                    st.append(v)
                elif doi[v] == doi[u]:
                    return False
    return True
