---
title: Đường tắt, nhờ nó mới có mạng 100 lớp
phase: 6
order: 11
summary: Cộng đầu vào vào đầu ra. Một dấu cộng biến mạng không train nổi thành ResNet, rồi thành Transformer.
pattern: học phần cần sửa, không học lại từ đầu
needs: [cnn, khoi-tao-chuan-hoa]
mainTask: residual
lab:
  id: residual
  title: Gradient có và không có đường tắt
  text: Kéo số lớp lên 50 và xem gradient tới lớp đầu còn lại bao nhiêu.
videos:
  - "ZILIbUvp5lk | C4W2L03 Resnets | DeepLearningAI | Cả video | Vẽ đường tắt và viết công thức của một khối. | Vì sao mạng 56 lớp thường lại thua mạng 20 lớp ngay trên tập train?"
sources:
  - "Deep Residual Learning for Image Recognition | https://arxiv.org/abs/1512.03385 | Bài báo ResNet"
  - "Residual Networks Behave Like Ensembles | https://arxiv.org/abs/1605.06431 | Nhìn mạng residual như nhiều mạng nông"
---

# 1. Thêm lớp mà kém đi
> Năm 2015, mạng 56 lớp thua mạng 20 lớp. Thua cả trên tập **train**.

:::hoi doan-1 tay
Thua cả trên tập train thì nguyên nhân là gì?
- [ ] Overfit, mạng càng sâu thì càng dễ học thuộc nên điểm càng kém :: Overfit thì train phải rất tốt.
- [x] Mạng sâu khó tối ưu, dù về lý thuyết nó không thể kém hơn :: 36 lớp thừa chỉ cần học "để nguyên, không làm gì" là đủ bằng mạng 20 lớp. Nhưng học được việc "không làm gì" lại rất khó.
- [ ] Thiếu dữ liệu :: Thiếu dữ liệu thì hỏng ở tập test.
:::

:::hoi nhac-1 tay
Nhắc bài Mạng nhiều lớp. Gradient đi qua 10 lớp, mỗi lớp nhân với khoảng 0,25. Còn lại?
- [ ] 2,5 :: Đó là cộng.
- [x] Khoảng một phần triệu :: 0,25 mũ 10. Đường tắt sinh ra để gradient có lối đi không bị nhân.
- [ ] 0,025, vì mười lớp thì chia cho mười :: Phải nhân dồn cả mười lần.
:::

# 2. Sửa bài văn
> Cách một: mỗi người chép lại cả bài. Cách hai: mỗi người chỉ ghi chú chỗ cần sửa bên lề.

Chép lại 100 lần thì bài văn biến dạng, dù ai cũng cố chép đúng. Ghi chú bên lề thì bản gốc luôn còn nguyên. Người không có gì để sửa thì để trắng.

Khối residual là cách hai: đầu ra = **bản gốc** + phần sửa.

# 3. Một dấu cộng
> Và vì sao nó cứu được gradient.

## Vấn đề mà nó giải quyết

Năm 2015, người ta thấy một chuyện vô lý: mạng 56 lớp cho sai số **train** cao hơn mạng 20 lớp. Không phải overfitting, vì overfitting thì train phải thấp. Mạng sâu hơn đáng lẽ chỉ cần học "các lớp thừa giữ nguyên đầu vào" là đã bằng mạng nông. Nhưng gradient descent không tìm ra nổi điều đó.

Lý do: bắt một chồng ma trận và ReLU **giữ nguyên** đầu vào là việc khó. Còn bắt nó ra số 0 thì dễ, chỉ cần trọng số gần 0. Vậy hãy viết lại sao cho "không làm gì" ứng với số 0: đầu ra = đầu vào + phần sửa.

## Tính tay một lần

Mười lớp, mỗi lớp có đạo hàm $F' = 0{,}1$.

- Không có đường tắt: gradient về tới lớp đầu là $0{,}1^{10} = 10^{-10}$. Coi như không có.
- Có đường tắt: $(1 + 0{,}1)^{10} \approx 2{,}6$. Còn nguyên.

Chỉ thêm một dấu cộng, không thêm tham số nào.


$$
y = x + F(x) \qquad \frac{\partial y}{\partial x} = 1 + F'(x)
$$

Số 1 đó là tất cả. Dù $F'(x)$ gần 0 thì gradient vẫn đi qua nguyên vẹn. Qua $L$ khối:

$$
\prod_{l=1}^{L} \big(1 + F_l'\big) \quad \text{thay vì} \quad \prod_{l=1}^{L} F_l'
$$

Hai điều kiện để dấu cộng chạy được:

- **Shape phải bằng nhau.** Khi đổi số kênh thì đường tắt đi qua một conv 1 × 1 cho khớp.
- **Khởi tạo F gần 0.** Lúc đầu cả mạng gần như là phép giữ nguyên, rất dễ học. Rồi mỗi khối dần thêm phần của mình.

Trong Transformer, mỗi khối có hai đường tắt: quanh attention và quanh MLP. Chuẩn hóa đặt **trong nhánh** (*pre-norm*): $x + F(\text{norm}(x))$, để đường chính từ đầu tới cuối không bị ai đụng vào.

:::hoi vi-sao tay
Trong pre-norm, vì sao không đặt chuẩn hóa ngay trên đường chính?
- [x] Đường chính sạch thì gradient từ loss về thẳng lớp đầu, không bị lớp nào co giãn :: Bản gốc 2017 đặt chuẩn hóa trên đường chính (post-norm), phải dùng warmup rất cẩn thận mới train nổi mạng sâu.
- [ ] Để tiết kiệm tham số :: Số tham số như nhau.
- [ ] Vì phép chuẩn hóa rất chậm, đặt nó ngay trên đường chính thì mỗi bước train phải chờ thêm nhiều lần :: Nó rất rẻ so với attention.
:::

# 4. Gradient đi về từng lớp
> Mỗi lớp có đạo hàm ngẫu nhiên quanh một cỡ cho trước.

:::thuat
## Có và không có đường tắt
goi: di_ve(so_lop, co)
nhap: so_lop = 20 :: Số lớp
nhap: co = 0.5 :: Cỡ đạo hàm của mỗi lớp
mau: 50 lớp | so_lop=50
mau: Đạo hàm rất nhỏ | co=0.1 | so_lop=30
mau: Đạo hàm lớn, đường tắt cũng nổ | co=1.4 | so_lop=30
kiem: 2 <= so_lop <= 60 and 0 < co <= 2 :: 2 tới 60 lớp, cỡ đạo hàm tới 2.
ve: duong {"không có đường tắt": thuong, "có đường tắt": tat} | ten=log10 độ lớn gradient, đi từ lớp cuối về lớp đầu
bien: lop, dao_ham, g_thuong, g_tat
---
import random
from math import log10
#%%
def di_ve(so_lop, co):
    r = random.Random(5)
    g_thuong, g_tat, dao_ham, lop = 1.0, 1.0, None, so_lop
    thuong, tat = [0], [0]
    for lop in range(so_lop - 1, -1, -1):  #= Đi ngược từng lớp
        dao_ham = round(r.gauss(0, co), 2)
        g_thuong = float(f"{g_thuong * dao_ham:.3g}")  #= Mạng thường: nhân với F'  #: Lớp {lop}: F' = {dao_ham}. Mạng thường nhân với {dao_ham}, còn {g_thuong}.
        g_tat = float(f"{g_tat * (1 + dao_ham):.3g}")  #= Có đường tắt: nhân với 1 + F'  #: Có đường tắt thì nhân với {round(1 + dao_ham, 2)}, còn {g_tat}.
        thuong.append(round(log10(max(abs(g_thuong), 1e-30)), 2))
        tat.append(round(log10(max(abs(g_tat), 1e-30)), 2))
    return g_thuong, g_tat  #: Về tới lớp đầu: mạng thường còn {g_thuong}, có đường tắt còn {g_tat}.
:::

Mẫu cuối cho thấy đường tắt không phải phép màu: nhánh quá mạnh thì vẫn nổ. Vì vậy phải khởi tạo nhánh nhỏ và có chuẩn hóa.

# 5. Tự code: chồng khối residual
> Lượt ngược cũng chỉ thêm một dấu cộng.

:::code residual
:::

# 6. Trong AI: mạng 40 lớp, có và không có dấu cộng
> Cùng khởi tạo, cùng số bước, chỉ khác một chỗ.

:::chay mang_40_lop.py
import numpy as np
def train(tat, L=40, n=24, buoc=200):  #: `tat` là có đường tắt hay không.
    r = np.random.default_rng(0)
    X = r.normal(size=(128, n))
    y = np.sin(2 * X[:, :1]) + X[:, 1:2] * X[:, 2:3]
    A = [r.normal(0, (2 / n) ** 0.5, (n, n)) for _ in range(L)]  #: Mỗi khối là `A`, ReLU, rồi `B`.
    co = 1 / L ** 0.5 if tat else 1  #: Có đường tắt thì khởi tạo nhánh nhỏ lại, để tổng 40 nhánh không quá to.
    B = [r.normal(0, (1 / n) ** 0.5 * co, (n, n)) for _ in range(L)]
    v = r.normal(0, 0.1, (n, 1))
    loss = []
    for _ in range(buoc):
        h, nho = X, []
        for a, b in zip(A, B):
            z = h @ a
            k = np.maximum(z, 0)
            nho.append((h, z, k))
            h = k @ b + (h if tat else 0)  #: Khác biệt duy nhất lúc xuôi: có cộng `h` hay không.
        e = h @ v - y
        loss.append((e ** 2).mean())
        G = 2 * e / len(X)
        gv = h.T @ G
        G = G @ v.T
        g0 = np.abs(G).mean()  #: Cỡ gradient ở lớp cuối, để lát nữa so.
        for i in reversed(range(L)):
            vao, z, k = nho[i]
            gB = k.T @ G
            D = (G @ B[i].T) * (z > 0)
            gA = vao.T @ D
            G = D @ A[i].T + (G if tat else 0)  #: Lúc ngược cũng vậy: gradient đi thẳng qua, cộng thêm phần đi qua nhánh.
            A[i] -= 0.01 * np.clip(gA, -1, 1)  #: Cắt bớt gradient quá lớn cho ổn định.
            B[i] -= 0.01 * np.clip(gB, -1, 1)
        v -= 0.01 * np.clip(gv, -1, 1)
        if len(loss) == 1:
            print(f"  gradient lớp đầu / lớp cuối: {np.abs(G).mean() / g0:.1e}")
    return loss
for tat in (False, True):
    print("có đường tắt" if tat else "không có đường tắt")
    l = train(tat)
    print(f"  loss {l[0]:.2f} → {l[-1]:.3f}")
:::

# 7. Lỗi hay gặp
> Dấu cộng đặt sai chỗ thì mất tác dụng mà không báo lỗi.

:::hoi loi-1 tay
Viết `x = relu(x + F(x))` cho 100 khối. Còn tốt như `x = x + F(x)` không?
- [ ] Như nhau :: ReLU nằm trên đường chính.
- [x] Kém hơn: đường chính bị ReLU cắt mất phần âm ở mọi khối :: Đường chính càng ít bị đụng vào càng tốt. ResNet bản 2016 đã dời ReLU vào trong nhánh vì lý do này.
- [ ] Tốt hơn, vì thêm được một phép phi tuyến ở mỗi khối mà không tốn tham số :: Trong F đã có phi tuyến rồi.
:::

:::hoi loi-2
Cộng tại chỗ làm hỏng bản gốc. In ra gì?
```
import numpy as np
x = np.array([1.0, 2.0])
goc = x
x += 10
print(goc)
```
- [ ] [1. 2.] :: `goc` và `x` là hai tên của cùng một mảng.
- [x] [11. 12.] :: `+=` sửa thẳng vào mảng cũ. Trong mạng residual, lượt ngược cần `x` ban đầu, nên hãy viết `x = x + F(x)`.
- [ ] [10. 10.] :: Là cộng, không phải gán.
:::

# 8. Bài tập
> Bài đầu cho thấy vì sao mạng residual giống một đám đông mạng nông.

:::baitap dem-duong-di duong-tat-doi-shape drop-path
:::

# 9. Kiểm tra
> Nhớ cách ghi chú bên lề.

:::giaithich giai-thich
Vì sao thêm phép cộng `x + F(x)` lại giúp train được mạng rất sâu?
- Đạo hàm của khối là 1 cộng với đạo hàm của F, nên gradient không bị teo khi F' nhỏ.
- Khối không cần làm gì thì chỉ việc cho F bằng 0, dễ hơn nhiều so với học phép giữ nguyên.
- Mỗi khối chỉ học phần cần sửa thêm.
- Có lối đi thẳng từ loss về mọi lớp.
:::

:::hoi kt-1 tay
Khối residual có x shape (64, 32, 32), F(x) ra (128, 16, 16). Cộng được không?
- [ ] Được, NumPy và PyTorch tự broadcast khi hai shape khác nhau :: 64 và 128 không broadcast được.
- [x] Không, đường tắt cần conv 1 × 1 ra 128 kênh, bước 2 :: ResNet làm đúng như vậy ở mỗi lần giảm kích thước.
- [ ] Được nếu cắt bớt kênh :: Cắt bớt thì mất thông tin.
:::
