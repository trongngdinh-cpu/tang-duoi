import numpy as np

def p_value(a, b, lan=5000, hat=0):
    r, n = np.random.default_rng(hat), len(a)  #: Bộ sinh ngẫu nhiên, và cỡ nhóm thứ nhất.
    tat = np.array([*a, *b], dtype=float)  #: Đổ chung hai nhóm vào một mảng.
    lech = lambda x: abs(x[:n].mean() - x[n:].mean())  #: Chênh lệch trung bình giữa n số đầu và phần còn lại. Lấy giá trị tuyệt đối vì lệch bên nào cũng tính.
    that = lech(tat)  #: Chênh lệch thật, khi chưa xáo.
    dem = sum(lech(r.permutation(tat)) >= that - 1e-12 for _ in range(lan))  #: Xáo nhãn hàng nghìn lần, đếm số lần may rủi tạo ra chênh lệch lớn bằng hoặc hơn thật. Trừ `1e-12` để sai số làm tròn không làm mất trường hợp bằng nhau.
    return (dem + 1) / (lan + 1)  #: Cách chia thật cũng là một cách xáo, nên cộng 1 cả trên lẫn dưới.
