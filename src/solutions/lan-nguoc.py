import math

def lan_nguoc(nut, gia_tri):
    gt = dict(gia_tri)  #: Giá trị của mọi nút, bắt đầu bằng các đầu vào.
    for ten, phep, vao in nut:
        a, b = gt[vao[0]], gt[vao[-1]]  #: `vao[-1]` là phần tử cuối: phép hai ngôi thì là vế thứ hai, phép một ngôi thì chính là vế thứ nhất.
        gt[ten] = {"+": lambda: a + b, "-": lambda: a - b, "*": lambda: a * b,  #: Dict chọn phép tính. Bọc trong `lambda` để chỉ phép cần dùng mới chạy.
                   "exp": lambda: math.exp(a), "relu": lambda: max(0, a)}[phep]()
    d = dict.fromkeys(gt, 0)  #: Đạo hàm của mọi nút bắt đầu từ 0, vì sẽ **cộng dồn**.
    cuoi = nut[-1][0]
    d[cuoi] = 1  #: Điểm bắt đầu của lượt ngược.
    for ten, phep, vao in reversed(nut):  #: Đi ngược thứ tự đã tính, nên tới nút nào thì đạo hàm của nút đó đã được cộng đủ.
        a, b, g = vao[0], vao[-1], d[ten]
        if phep in "+-":
            d[a] += g  #: Cộng và trừ: vế đầu nhận nguyên.
            d[b] += g if phep == "+" else -g  #: Phép trừ thì vế sau nhận ngược dấu.
        elif phep == "*":
            d[a] += g * gt[b]  #: Nhân: đổi chéo.
            d[b] += g * gt[a]
        elif phep == "exp":
            d[a] += g * gt[ten]  #: Đạo hàm của exp là chính nó.
        else:
            d[a] += g if gt[a] > 0 else 0  #: ReLU: chỉ cho qua khi đầu vào dương.
    return gt[cuoi], {k: d[k] for k in gia_tri}  #: Chỉ trả về đạo hàm của các đầu vào.
