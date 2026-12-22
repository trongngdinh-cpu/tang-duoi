def doi_bao_nhieu(g, huong, dai):
    n = sum(x * x for x in huong) ** 0.5
    return sum(a * b for a, b in zip(g, huong)) / n * dai
