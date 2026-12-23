def lap(hanh_dong, lan=3):
    for d in range(1, len(hanh_dong) // lan + 1):  #: Thử mọi độ dài chu kỳ: A A A, hoặc A B A B A B.
        duoi = hanh_dong[-d * lan:]
        if all(x == duoi[i % d] for i, x in enumerate(duoi)):  #: Đoạn cuối có đúng là một mẫu lặp lại `lan` lần không.
            return duoi[:d]
    return None
