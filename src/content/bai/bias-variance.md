---
title: Overfitting, underfitting, bias và variance
phase: 5
order: 9
summary: Học quá ít, học thuộc lòng, và cách đọc hai đường loss để biết mình đang ở bên nào.
pattern: so sai số train với sai số val
needs: [do-hoi-quy, toi-uu]
mainTask: chan-doan
lab:
  id: overfitting
  title: Đường cong ngày càng ngoằn ngoèo
  text: Tăng bậc đa thức, sai số train giảm mãi còn sai số val giảm rồi tăng.
videos:
  - "EuBBz3bI-aA | Machine Learning Fundamentals, Bias and Variance | StatQuest with Josh Starmer | Cả video, 6 phút | Đường thẳng và đường ngoằn ngoèo, ai đoán chuột mới giỏi hơn. | Mô hình nào có variance cao, nhìn vào đâu mà biết?"
sources:
  - "An Introduction to Statistical Learning | https://www.statlearning.com/ | Mục 2.2, đánh đổi bias và variance"
  - "Reconciling modern machine learning practice and the bias-variance trade-off | https://arxiv.org/abs/1812.11118 | Double descent, khi mô hình lớn hơn nữa lại tốt lên"
---

# 1. Học sinh nào thi điểm cao
> Ba bạn cùng ôn một bộ 20 đề có đáp án.

:::hoi doan-1 tay
Bạn A chỉ nhớ "đáp án C hay đúng". Bạn B thuộc lòng cả 20 đề. Bạn C hiểu cách làm nhưng vẫn sai vài câu trong 20 đề đó. Gặp đề mới, ai cao điểm nhất?
- [ ] B, vì đúng hết 20 đề cũ :: Thuộc lòng thì gặp số khác là chịu. Đó là **overfitting**.
- [x] C :: Sai một chút ở đề cũ nhưng nắm được quy luật.
- [ ] A :: Quy luật quá đơn giản, sai cả đề cũ lẫn đề mới. Đó là **underfitting**.
:::

:::hoi nhac-1 tay
Nhắc bài Tối ưu. Phạt L2 làm gì?
- [x] Kéo trọng số nhỏ lại, giúp mô hình bớt chạy theo nhiễu :: Hôm nay sẽ thấy nó là một cái núm chỉnh giữa hai cực underfitting và overfitting.
- [ ] Làm train nhanh hơn, vì trọng số nhỏ thì phép nhân chạy nhanh hơn :: Không phải mục đích chính.
- [ ] Xóa bớt dữ liệu :: Dữ liệu giữ nguyên.
:::

# 2. Bắn cung
> Bốn bia tập, mỗi bia hai mươi mũi tên.

- Tên **chụm** nhưng lệch hẳn sang trái: **bias** cao. Có bắn thêm nghìn mũi cũng vẫn lệch.
- Tên **tản** khắp bia, trung bình thì đúng tâm: **variance** cao. Đổi bộ dữ liệu là kết quả đổi hẳn.

Mỗi "mũi tên" là một mô hình train trên một bộ dữ liệu khác nhau. Mô hình đơn giản thì lệch nhưng ổn định. Mô hình phức tạp thì trúng tâm về trung bình nhưng mỗi lần một khác.

# 3. Ba phần của sai số
> Phần thứ ba thì không ai làm gì được.

## Hai từ quan trọng nhất của cả phase

- **Underfitting** (*học chưa tới*): model quá đơn giản, hoặc train chưa đủ. Sai ngay trên bài đã học. Giống học sinh chỉ thuộc mỗi bảng cửu chương mà đi thi tích phân.
- **Overfitting** (*học vẹt*): model nhớ cả nhiễu. Bài cũ đúng hết, bài mới sai bét. Giống học sinh thuộc đáp án từng câu trong đề cương.

**Dung lượng** (*capacity*) là model uốn éo được tới mức nào. Đa thức bậc 1 chỉ là đường thẳng. Bậc 9 thì uốn được chín khúc. Dung lượng tăng thì bias giảm nhưng variance tăng, và ở đâu đó giữa chừng là chỗ tốt nhất.

**Regularization** là mọi cách ghìm model lại mà không phải đổi sang model nhỏ hơn: phạt trọng số lớn, dừng sớm, dropout, thêm dữ liệu biến đổi.


$$
\underbrace{E\big[(y - \hat f(x))^2\big]}_{\text{sai số trên dữ liệu mới}} = \underbrace{\big(E[\hat f(x)] - f(x)\big)^2}_{\text{bias}^2} + \underbrace{\text{Var}\big(\hat f(x)\big)}_{\text{variance}} + \underbrace{\sigma^2}_{\text{nhiễu}}
$$

Đọc từng chữ: $f(x)$ là quy luật thật mà không ai biết, $\hat f(x)$ là mô hình bạn train được, $y$ là đáp án quan sát được (có nhiễu). $E$ là lấy trung bình khi train lại rất nhiều lần, mỗi lần một bộ dữ liệu khác. Bias là trung bình các mô hình lệch khỏi quy luật bao xa. Variance là các mô hình khác nhau tới đâu.

**Chẩn đoán bằng hai con số:**

| Sai số train | Sai số val | Bệnh | Thuốc |
|---|---|---|---|
| Cao | Cao, gần bằng train | Underfitting | Mô hình lớn hơn, thêm đặc trưng, bớt phạt, train lâu hơn |
| Thấp | Cao hơn nhiều | Overfitting | Thêm dữ liệu, tăng phạt, mô hình nhỏ hơn, dừng sớm |
| Thấp | Thấp | Khỏe | Dừng tay, đi đo trên test |

"Cao" so với cái gì? So với baseline, và với mức sai của **người làm giỏi**. Người còn sai 5% thì đừng đòi mô hình 0%.

:::hoi vi-sao tay
Mô hình underfitting. Đi mua thêm gấp 10 dữ liệu thì sao?
- [ ] Sẽ khá hơn hẳn :: Thêm dữ liệu chữa variance, không chữa bias.
- [x] Gần như không đổi :: Đường thẳng vẫn là đường thẳng. Phải tăng sức của mô hình trước. Chẩn đoán trước khi tiêu tiền.
- [ ] Tệ đi :: Thường không tệ đi, chỉ phí tiền.
:::

# 4. Tăng bậc của đường cong
> Hình tròn là điểm train, hình vuông là điểm val.

:::thuat
## Đa thức bậc tăng dần
goi: thu(nhieu, lam)
nhap: nhieu = 0.35 :: Độ nhiễu của dữ liệu
nhap: lam = 0 :: Mức phạt L2
mau: Có phạt | lam=0.05
mau: Dữ liệu sạch | nhieu=0.02
kiem: 0 <= nhieu <= 1 and 0 <= lam <= 10 :: Nhiễu từ 0 tới 1, mức phạt từ 0 tới 10.
ve: diem [[a, b, "train"] for a, b in zip(xt, yt)] + [[a, b, "val"] for a, b in zip(xv, yv)] | doan=cong | khung=[-0.05, 1.05, -2.2, 2.2] | ten=Đường cong đã khớp
ve: duong {"train": st, "val": sv} | x=bac_qua | ten=Sai số theo bậc
bien: bac, sai_train, sai_val
---
import numpy as np
#%%
def thu(nhieu, lam):
    r = np.random.default_rng(3)
    xt, xv = np.linspace(0, 1, 11).round(3), np.linspace(0.05, 0.95, 10).round(3)
    yt = (np.sin(2 * np.pi * xt) + nhieu * r.normal(size=11)).round(3)
    yv = (np.sin(2 * np.pi * xv) + nhieu * r.normal(size=10)).round(3)
    st, sv, bac_qua, cong, sai_train, sai_val, bac = [], [], [], [], None, None, None
    luoi = np.linspace(0, 1, 61)
    for bac in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9):  #= Tăng dần bậc của đa thức
        A = lambda x: (2 * x[:, None] - 1) ** np.arange(bac + 1)
        w = np.linalg.solve(A(xt).T @ A(xt) + (lam + 1e-9) * np.eye(bac + 1), A(xt).T @ yt)  #= Khớp trên train
        ys = A(luoi) @ w
        cong = [[round(float(a), 3), round(float(np.clip(b, -9, 9)), 3), round(float(c), 3), round(float(np.clip(d, -9, 9)), 3)] for a, b, c, d in zip(luoi, ys, luoi[1:], ys[1:])]
        sai_train = round(float(((A(xt) @ w - yt) ** 2).mean()), 3)
        sai_val = round(float(((A(xv) @ w - yv) ** 2).mean()), 3)  #= Đo sai số trên cả train và val
        bac_qua.append(bac)
        st.append(sai_train)
        sv.append(min(sai_val, 1.2))  #: Bậc {bac}: sai số train {sai_train}, val {sai_val}.
    return bac_qua[int(np.argmin(sv))]  #: Val thấp nhất ở bậc {bac_qua[int(np.argmin(sv))]}. Train thì cứ giảm mãi, nên không dùng train để chọn.
:::

# 5. Tự code: máy chẩn đoán
> Đưa hai con số, trả về bệnh và thuốc.

:::code chan-doan
:::

# 6. Trong AI: learning curve trước khi mua dữ liệu
> Câu hỏi đáng tiền: thêm dữ liệu có giúp không?

:::chay learning_curve.py
import numpy as np
r = np.random.default_rng(0)
def f(x):  #: Quy luật thật, là một đường cong.
    return np.sin(3 * x) + 0.5 * x
def sinh(n):  #: Tạo `n` mẫu, có nhiễu độ lệch 0.3.
    x = r.uniform(-2, 2, n)
    return x, f(x) + r.normal(0, 0.3, n)
xv, yv = sinh(5000)  #: Tập val rất lớn, để con số đo được ổn định.
def khop(bac, n, lan=40):
    a, b = [], []
    def bang(t):  #: Các cột 1, x, x², ... tới bậc cần dùng. Chia 2 để số mũ cao không quá lớn.
        return (t[:, None] / 2) ** np.arange(bac + 1)
    for _ in range(lan):  #: Lặp 40 lần với 40 bộ train khác nhau, vì một lần thì may rủi quá.
        x, y = sinh(n)
        w = np.linalg.lstsq(bang(x), y, rcond=None)[0]
        a.append(((bang(x) @ w - y) ** 2).mean())
        b.append(((bang(xv) @ w - yv) ** 2).mean())
    return np.median(a), np.median(b)  #: Lấy trung vị, để một lần nổ không làm hỏng cả bảng.
for bac in (1, 9):  #: Một model quá đơn giản, một model linh hoạt.
    print(f"bậc {bac}:")
    for n in (15, 40, 200, 2000):
        a, b = khop(bac, n)
        print(f"   {n:5} mẫu: train {a:.3f}, val {b:.3f}")  #: Đọc theo hai câu hỏi: hai số có gần nhau chưa, và chúng gặp nhau ở mức cao hay thấp.
print("nhiễu không thể khử: 0.09")  #: 0.3 bình phương.
:::

Bậc 1: hai số gặp nhau ở mức cao, thêm dữ liệu vô ích. Bậc 9: val tụt mạnh khi thêm dữ liệu, tới sát mức nhiễu.

# 7. Lỗi hay gặp
> Dừng sớm cũng là một cách chọn mô hình.

:::hoi loi-1 tay
Loss train giảm đều, loss val giảm tới epoch 8 rồi tăng lại. Bạn train 50 epoch. Nên lấy mô hình nào?
- [ ] Epoch 50, vì train thấp nhất :: Đó là mô hình thuộc lòng nhất.
- [x] Epoch 8 :: Gọi là **early stopping**: lưu checkpoint tốt nhất theo val, dừng khi val không khá hơn sau vài epoch.
- [ ] Trung bình của 50 epoch :: Có kỹ thuật trung bình trọng số, nhưng không phải kiểu này.
:::

:::hoi loi-2 tay
Sai số val **thấp hơn** train. Điều gì có thể xảy ra?
- [ ] Không thể xảy ra, sai số val lúc nào cũng phải cao hơn train. Chắc chắn code có lỗi :: Có, và khá thường gặp.
- [x] Dropout hoặc phạt chỉ tính lúc train, hoặc val dễ hơn, hoặc có rò rỉ :: Kiểm tra lần lượt: loss train có cộng phần phạt không, hai tập có cùng độ khó không, có dòng nào của val nằm trong train không.
- [ ] Mô hình xuất sắc :: Đừng vội mừng, hãy tìm lý do trước.
:::

# 8. Bài tập
> Bài giữa là vòng lặp có trong mọi code train.

:::baitap bias-var-do dung-train-som duong-hoc
:::

# 9. Kiểm tra
> Nhớ ba bạn học sinh.

:::giaithich giai-thich
Làm sao biết mô hình đang overfitting hay underfitting, và chữa thế nào?
- So sai số train với sai số val, và với mức sai của người hoặc baseline.
- Train thấp mà val cao hơn nhiều là overfitting: thêm dữ liệu, tăng phạt, giảm mô hình, dừng sớm.
- Cả hai cùng cao là underfitting: tăng mô hình, thêm đặc trưng, bớt phạt.
- Thêm dữ liệu chỉ giúp khi đang overfitting.
:::

:::hoi kt-1 tay
Train 2%, val 14%, người giỏi sai 1%. Việc nên làm trước?
- [ ] Đổi sang mô hình to hơn để sai số train về 0 :: Train đã sát mức người, sức mô hình không thiếu.
- [x] Thêm dữ liệu hoặc tăng regularization :: Khoảng cách 12% giữa train và val là vấn đề lớn nhất.
- [ ] Train lâu hơn :: Khoảng cách sẽ còn rộng thêm.
:::
