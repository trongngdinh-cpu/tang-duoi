def cap(ids, cua_so):
    return [(a, ids[j]) for i, a in enumerate(ids) for j in range(max(0, i - cua_so), min(len(ids), i + cua_so + 1)) if j != i]  #: Mỗi từ ghép với các hàng xóm trong cửa sổ hai bên, trừ chính nó.
