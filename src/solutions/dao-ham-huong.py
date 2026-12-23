def doi_bao_nhieu(g, huong, dai):
    n = sum(x * x for x in huong) ** 0.5  #: Chia cho độ dài để chỉ giữ lại hướng.
    return sum(a * b for a, b in zip(g, huong)) / n * dai  #: Dot product của gradient với hướng đi: cùng chiều thì tăng nhanh nhất, vuông góc thì đứng yên.
