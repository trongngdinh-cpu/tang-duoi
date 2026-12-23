---
title: Logistic regression
phase: 5
order: 6
summary: Đường thẳng cộng một hàm bóp thành xác suất. Mô hình phân lớp đầu tiên nên thử, và là một neuron.
pattern: cộng có trọng số rồi bóp về 0 tới 1
needs: [linear-regression, chain-rule]
mainTask: logistic
lab:
  id: logistic-regression
  title: Đường ranh giới xoay dần
  text: Từng bước train, đường chia hai lớp xoay tới chỗ hợp lý.
videos:
  - "yIYKR4sgzI8 | StatQuest, Logistic Regression | StatQuest with Josh Starmer | Cả video | Vì sao không dùng đường thẳng để đoán xác suất. | Trục tung của đường cong chữ S là gì?"
sources:
  - "scikit-learn, Logistic regression | https://scikit-learn.org/stable/modules/linear_model.html | Hàm loss, phạt L2 mặc định, softmax nhiều lớp"
  - "An Introduction to Statistical Learning | https://www.statlearning.com/ | Chương 4"
---

# 1. Xác suất 130%
> Đoán "khách có mua không" bằng linear regression, nhãn là 0 và 1.

:::hoi doan-1 tay
Khách rất giàu, mô hình trả về 1,3. Khách khác ra -0,2. Vấn đề?
- [ ] Không sao, số nào trên 1 thì làm tròn về 1, số nào dưới 0 thì làm tròn về 0 :: Làm tròn thì được nhãn nhưng mất hẳn ý nghĩa xác suất.
- [x] Xác suất phải nằm từ 0 tới 1, đường thẳng thì chạy ra vô cùng :: Cần một hàm bóp mọi số về khoảng (0, 1). Đó là sigmoid.
- [ ] Cần thêm dữ liệu :: Đường thẳng nào cũng vượt ra ngoài nếu đi đủ xa.
:::

:::hoi nhac-1 tay
Nhắc bài Chain rule. Sigmoid ghép với cross-entropy thì gradient theo điểm số z rút gọn thành gì?
- [x] p - y :: Đoán bao nhiêu trừ đi đáp án. Đẹp ngang với linear regression.
- [ ] y - p :: Ngược dấu.
- [ ] p · (1 - p) :: Đó là đạo hàm riêng của sigmoid, chưa nhân với phần của cross-entropy.
:::

# 2. Cái cân và bóng đèn
> Mỗi đặc trưng là một quả cân đặt lên đĩa trái hoặc đĩa phải.

Tổng các quả cân cho biết nghiêng bên nào và nghiêng bao nhiêu. Bóng đèn đổi độ nghiêng thành độ sáng từ 0% tới 100%: nghiêng nhẹ quanh giữa thì đổi nhanh, nghiêng hẳn rồi thì thêm cân cũng chỉ sáng thêm chút xíu.

# 3. Sigmoid và log-odds
> Đường thẳng vẫn còn đó, chỉ là đoán một thứ khác.

## Tính tay một lần

Đoán đậu hay rớt từ số giờ học: $z = 1 \cdot \text{giờ} - 4$.

| Giờ học | $z$ | $p = \sigma(z)$ | Đọc là |
|---|---|---|---|
| 1 | −3 | 0,05 | gần như chắc rớt |
| 3 | −1 | 0,27 | nghiêng về rớt |
| 4 | 0 | 0,50 | năm ăn năm thua |
| 5 | 1 | 0,73 | nghiêng về đậu |
| 8 | 4 | 0,98 | gần như chắc đậu |

Từ 4 lên 5 giờ thì xác suất tăng 0,23. Từ 7 lên 8 giờ chỉ tăng khoảng 0,03. Cùng một giờ học mà tác dụng khác nhau, vì sigmoid dốc ở giữa và phẳng ở hai đầu.

**Vì sao không dùng thẳng linear regression?** Vì nó có thể đoán ra −0,3 hoặc 1,7, không đọc thành xác suất được. Và một người học 100 giờ sẽ kéo cả đường thẳng lệch đi, dù ai cũng biết người đó đậu.

**Loss của một mẫu** là $-\log(\text{xác suất gán cho đáp án đúng})$. Đoán 0,98 cho người đậu thật: phạt 0,02. Đoán 0,05 cho người đậu thật: phạt 3,0.


$$
z = w \cdot x + b \qquad p = \sigma(z) = \frac{1}{1 + e^{-z}}
$$

Đảo lại thì $z = \ln \dfrac{p}{1 - p}$, gọi là **log-odds**. Odds là "tỉ lệ ăn thua": $p = 0{,}8$ thì odds là 4 ăn 1.

Đọc hệ số: $w_1 = 0{,}7$ nghĩa là thêm 1 đơn vị $x_1$ thì odds **nhân** với $e^{0{,}7} \approx 2$. Không phải xác suất tăng 0,7.

**Ranh giới**: $p = 0{,}5$ đúng khi $z = 0$, tức là $w \cdot x + b = 0$, một đường thẳng. Vì vậy logistic regression chỉ chia được hai lớp bằng một nhát cắt thẳng.

**Train** bằng gradient descent trên cross-entropy, không có công thức giải thẳng:

$$
\nabla_w L = \frac{1}{n} X^\top (p - y)
$$

Y hệt linear regression, chỉ khác $p$ có thêm sigmoid.

Nhiều lớp thì thay sigmoid bằng **softmax**, mỗi lớp một bộ trọng số.

:::hoi vi-sao tay
Hai lớp tách rời hoàn toàn bằng một đường thẳng. Train mãi thì trọng số ra sao?
- [ ] Dừng ở một giá trị đẹp :: Loss luôn giảm được thêm chút nữa.
- [x] Lớn mãi không dừng :: Nhân w với 2 thì mọi xác suất đúng càng gần 1, loss càng nhỏ. Vì vậy scikit-learn mặc định có phạt L2 để kìm lại.
- [ ] Về 0 :: Khi đó mọi dự đoán là 50%, loss cao.
:::

# 4. Xoay ranh giới
> Hình tròn là lớp 0, hình vuông là lớp 1.

:::thuat khoa=logistic
## Train logistic regression
goi: train(diem, lr)
nhap: diem = [[1, 1, 0], [2, 1, 0], [1, 3, 0], [2, 2.5, 0], [4, 2, 1], [5, 3, 1], [4, 4, 1], [3, 4, 1]] :: Các điểm (x, y, lớp)
nhap: lr = 0.5 :: Learning rate
mau: Có một điểm lẫn | diem=[[1, 1, 0], [2, 1, 0], [4.5, 3, 0], [2, 2.5, 0], [4, 2, 1], [5, 3, 1], [4, 4, 1], [3, 4, 1]]
mau: Đường thẳng không chia nổi | diem=[[1, 1, 0], [4, 4, 0], [1, 4, 1], [4, 1, 1]]
kiem: 2 <= len(diem) <= 14 and all(len(d) == 3 and d[2] in (0, 1) and max(abs(d[0]), abs(d[1])) <= 6 for d in diem) and 0 < lr <= 2 :: Mỗi điểm 3 số, lớp là 0 hoặc 1, tọa độ tới 6, learning rate tới 2.
ve: diem [[a, b, c] for a, b, c in diem] | thang=[(-w[0] / w[1], -c0 / w[1])] if abs(w[1]) > 1e-6 else [] | sang=sai | khung=[0, 6, 0, 5] | ten=Đường cam là ranh giới 50%, viền cam là điểm đang đoán sai
ve: day P | ten=Xác suất là lớp 1 của từng điểm
bien: w, c0, loss
---
import math
#%%
def train(diem, lr):
    w, c0, n, P, sai, loss = [0.0, 0.01], 0.0, len(diem), [], [], None
    for buoc in range(1, 61):  #= Lặp lại nhiều lần
        P = [round(1 / (1 + math.exp(-max(-30, min(30, w[0] * a + w[1] * b + c0)))), 2) for a, b, _ in diem]  #= Tính xác suất từng điểm
        e = [p - c for p, (_, _, c) in zip(P, diem)]  #= Lấy xác suất trừ đáp án
        w = [round(w[k] - lr * sum(v * d[k] for v, d in zip(e, diem)) / n, 4) for k in (0, 1)]
        c0 = round(c0 - lr * sum(e) / n, 4)  #= Chỉnh trọng số ngược với sai lệch đó
        if buoc in (1, 2, 3, 5, 8, 12, 20, 30, 45, 60):
            P = [round(1 / (1 + math.exp(-max(-30, min(30, w[0] * a + w[1] * b + c0)))), 2) for a, b, _ in diem]
            sai = [i for i, (p, d) in enumerate(zip(P, diem)) if (p >= 0.5) != d[2]]
            loss = round(-sum(math.log(max(p if d[2] else 1 - p, 1e-3)) for p, d in zip(P, diem)) / n, 3)  #: Sau {buoc} bước: loss {loss}, đoán sai {len(sai)} điểm.
    return w, c0
:::

Mẫu cuối gọi là bài toán XOR. Không đường thẳng nào chia được. Phase 6 bắt đầu từ chính chỗ bế tắc này.

# 5. Tự code: logistic regression
> Bạn đã có đủ mảnh ghép từ Phase 4.

:::code logistic
:::

# 6. Trong AI: một neuron, và lớp cuối của mọi mạng phân lớp
> Đọc hệ số thành lời.

:::chay doc_he_so.py
import numpy as np
from sklearn.linear_model import LogisticRegression
r = np.random.default_rng(0)
n = 2000
gio = r.uniform(0, 10, n)  #: Số giờ học.
vang = r.integers(0, 8, n)  #: Số buổi vắng.
cu = r.integers(0, 2, n)  #: Đã từng học môn này chưa, 0 hoặc 1.
z = 0.6 * gio - 0.5 * vang + 0.8 * cu - 1.5  #: Luật thật mà ta giả vờ không biết.
y = r.random(n) < 1 / (1 + np.exp(-z))  #: Tung đồng xu lệch theo xác suất đó, nên người học nhiều vẫn có thể rớt.
m = LogisticRegression().fit(np.c_[gio, vang, cu], y)
for ten, w in zip(["thêm 1 giờ học", "thêm 1 buổi vắng", "từng học rồi"], m.coef_[0]):
    print(f"{ten:18} hệ số {w:+.2f}, odds đậu nhân với {np.exp(w):.2f}")  #: Hệ số âm thì `exp` ra số nhỏ hơn 1: mỗi buổi vắng làm odds đậu chỉ còn khoảng 0,6 lần.
x = np.array([[4, 2, 0], [5, 2, 0]])  #: Hai người chỉ khác nhau một giờ học.
print("xác suất đậu, 4 giờ và 5 giờ:", m.predict_proba(x)[:, 1].round(2))  #: `predict_proba` trả về hai cột: xác suất lớp 0 và lớp 1. Lấy cột thứ hai.
:::

# 7. Lỗi hay gặp
> Xác suất và nhãn là hai thứ khác nhau.

:::hoi loi-1
exp của số âm rất lớn. In ra gì?
```
import math
try:
    print(1 / (1 + math.exp(-(-1000))))
except OverflowError as e:
    print("OverflowError")
```
- [ ] 0.0 :: Về toán thì gần bằng 0, nhưng `exp(1000)` tính trước đã tràn.
- [x] OverflowError :: Với z âm thì dùng dạng khác: `exp(z) / (1 + exp(z))`. NumPy thì chỉ cảnh báo và trả về 0.
- [ ] 1.0 :: z = -1000 thì xác suất gần 0.
:::

:::hoi loi-2 tay
Bệnh hiếm 2%. Mô hình trả xác suất, bạn lấy ngưỡng 0,5 và nó không bao giờ báo bệnh. Mô hình hỏng à?
- [ ] Hỏng, mô hình tốt thì phải báo bệnh ít nhất một lần :: Xem xác suất trước đã, có thể người bệnh được 0,3 còn người khỏe 0,01.
- [x] Chưa chắc, ngưỡng 0,5 không hợp với lớp hiếm :: Mô hình cho **xác suất**, còn ngưỡng là quyết định của bạn, tùy cái giá của báo nhầm và bỏ sót. Bài sau học cách chọn.
- [ ] Hỏng, phải train lâu hơn :: Train lâu hơn không đổi chuyện lớp hiếm.
:::

# 8. Bài tập
> Bài cuối mở rộng ra nhiều lớp.

:::baitap sigmoid-an-toan odds tv-pipeline softmax-regression
:::

# 9. Kiểm tra
> Vẽ đường cong chữ S.

:::giaithich giai-thich
Logistic regression khác linear regression ở đâu? Vì sao vẫn gọi là mô hình tuyến tính?
- Nó cho ra xác suất từ 0 tới 1 nhờ hàm sigmoid.
- Nó dùng cross-entropy thay cho bình phương sai số.
- Bên trong vẫn là tổng có trọng số của các đặc trưng.
- Ranh giới giữa hai lớp là một đường thẳng hoặc mặt phẳng.
:::

:::hoi kt-1 tay
z = 0 thì xác suất bằng bao nhiêu?
- [ ] 0 :: Đó là khi z âm vô cùng.
- [x] 0,5 :: 1 / (1 + 1). Điểm nằm đúng trên ranh giới.
- [ ] 1 :: Đó là khi z dương vô cùng.
:::
