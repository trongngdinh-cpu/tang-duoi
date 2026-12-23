def cho_phang(df, a, b):
    for _ in range(80):  #: Mỗi vòng khoảng cách còn một nửa. 80 vòng thì nhỏ hơn mọi sai số của số thực.
        giua = (a + b) / 2
        if df(giua) < 0:  #: Đạo hàm âm là đang xuống dốc, đáy nằm bên phải.
            a = giua
        else:
            b = giua
    return (a + b) / 2
