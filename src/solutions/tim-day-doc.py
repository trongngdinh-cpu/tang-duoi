def cho_phang(df, a, b):
    for _ in range(80):
        giua = (a + b) / 2
        if df(giua) < 0:
            a = giua
        else:
            b = giua
    return (a + b) / 2
