---
title: Thư viện deep learning của riêng bạn
phase: 6
hours: khoảng 8 đến 10 giờ
summary: Tensor biết tự tính đạo hàm, vài lớp, Adam, và một mạng nhận diện chữ số viết tay đúng trên 95%. Không có PyTorch.
needs: [autograd, backprop-mlp, toi-uu, dropout, khoi-tao-chuan-hoa]
sources:
  - title: micrograd
    url: https://github.com/karpathy/micrograd
    note: Bản tối giản cho từng con số. Project này làm cho cả mảng, khó hơn ở chỗ broadcast
    checked: "2026-12-23"
  - title: Broadcasting, NumPy
    url: https://numpy.org/doc/stable/user/basics.broadcasting.html
    note: Quy tắc cần thuộc để viết phần gradient cho đúng
    checked: "2026-12-23"
---

Sau project này, `loss.backward()` hết là phép màu. Bạn sẽ đọc tài liệu PyTorch bằng con mắt của người đã viết một cái.

Trang này không có lời giải. Bộ test kiểm từng gradient bằng cách nhích từng con số một.

## Bài toán

Bài Autograd đã làm cho từng **con số**. Mạng thật cần làm cho cả **mảng**, và sinh ra ba chuyện mới:

1. Phép nhân ma trận: gradient chia về hai phía thế nào?
2. Broadcast: `(64, 10) + (10,)` thì gradient của cái nhỏ phải cộng dồn lại cho đúng cỡ.
3. Mạng sâu nghìn phép toán thì đệ quy sẽ tràn.

## Kiến trúc

```
mang-no-ron/
  src/mang_no_ron/
    tensor.py    Tensor: .x dữ liệu, .g gradient, .backward()
    lop.py       Linear, ReLU, Dropout, Day, luu, nap
    toi_uu.py    SGD có momentum, Adam
    chu_so.py    vòng train, dữ liệu, dòng lệnh
  tests/
```

:::file pyproject.toml

## Chặng 1: Tensor

Các phép: `+ - * /` (cả hai phía với số thường), `**` số mũ là hằng, `@`, `relu()`, `tanh()`, `sum(axis=None)`, `mean()`, `cross_entropy(y)` với `y` là mảng nhãn số nguyên. `backward()` đặt gradient của chính nó là 1 rồi đi ngược.

Hai lỗi ai cũng gặp: ghi `=` thay vì `+=` khi một tensor được dùng hai lần, và tính softmax trước rồi mới lấy log.

:::file tests/test_tensor.py

- [ ] Viết ra giấy: `C = A @ B` thì gradient của A và của B là gì, kèm cỡ từng ma trận
- [ ] Mọi test trong `test_tensor.py` qua
- [ ] Commit, mỗi phép một commit

## Chặng 2: lớp và bộ tối ưu

- `Linear(vao, ra, rng)` khởi tạo kiểu He, bias bằng 0. `Dropout(p, rng)`, `ReLU()`, `Day(*lop)`.
- Mỗi lớp có `tham_so()` và `che_do(train)`.
- `SGD(ts, lr, momentum)`, `Adam(ts, lr, b1, b2, eps, wd)` với `ve_khong()` và `buoc()`. `wd` là weight decay kiểu AdamW.
- `luu(m, file)`, `nap(m, file)`: nạp vào mạng khác cỡ thì `ValueError`.

## Chặng 3: chữ số viết tay

`du_lieu(hat=0)` trả về ba cặp train, validation, test (1200, 300, còn lại) từ `load_digits`, chia cho 16. `train(m, X, y, Xv, yv, vong, ...)` trả về list `(loss, độ đúng validation)` và giữ lại bộ tham số tốt nhất.

:::file tests/test_mang.py

- [ ] Mọi test trong `test_mang.py` qua
- [ ] `python -m mang_no_ron.chu_so` in ra tiến trình và độ đúng trên test
- [ ] In 10 ảnh bị đoán sai. Bạn có đoán được không?
- [ ] Commit chặng 3

## Chặng 4: chứng minh từng thứ có ích

- [ ] Bảng bỏ thử: tắt dropout, tắt weight decay, đổi He thành số rất nhỏ, đổi Adam thành SGD. Mỗi cái chạy 5 hạt giống, ghi trung bình và độ lệch
- [ ] So tốc độ một vòng train với PyTorch cùng mạng đó. Chậm hơn mấy lần, và vì sao?
- [ ] README có sơ đồ một lần `backward`, bảng bỏ thử, và giới hạn
- [ ] Đẩy lên GitHub

## Tự đánh giá

- [ ] Vì sao phải đi ngược theo thứ tự topo, đi kiểu BFS từ loss thì sai ở đâu?
- [ ] Quên gọi `ve_khong()` thì chuyện gì xảy ra, và khi nào người ta cố ý quên?
- [ ] Bộ nhớ lúc train gấp mấy lần lúc chỉ dùng? Phần dư đó để làm gì?
- [ ] Thêm lớp Conv thì phải viết thêm những gì?

## Làm thêm

Viết `LayerNorm` và `Embedding`, rồi một khối Transformer. Bộ test gradient sẵn có vẫn dùng được.
