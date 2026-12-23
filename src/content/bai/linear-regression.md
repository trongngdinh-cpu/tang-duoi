---
title: Linear regression
phase: 5
order: 4
summary: Đường thẳng ít sai nhất. Giải bằng công thức, giải bằng gradient descent, và đọc hệ số cho đúng.
pattern: cộng có trọng số các đặc trưng
needs: [chia-tap, khong-gian-hang, ham-loss]
mainTask: hoi-quy-tuyen-tinh
lab:
  id: linear-regression
  title: Xoay đường thẳng cho khớp
  text: Từng bước gradient descent xoay và dời đường thẳng, các đoạn sai số ngắn dần.
videos:
  - "nk2CQITm_eo | Linear Regression, Clearly Explained!!! | StatQuest with Josh Starmer | Cả video | Bình phương nhỏ nhất, R² và ý nghĩa của từng con số. | R² bằng 0 nghĩa là đường thẳng tốt ngang cái gì?"
sources:
  - "An Introduction to Statistical Learning | https://www.statlearning.com/ | Chương 3, hồi quy tuyến tính"
  - "scikit-learn, Linear Models | https://scikit-learn.org/stable/modules/linear_model.html | OLS, Ridge, Lasso"
---

# 1. Căn hộ 70 mét vuông
> 50 m² giá 2 tỉ, 100 m² giá 4 tỉ.

:::hoi doan-1 tay
Căn 70 m² khoảng bao nhiêu? Bạn vừa dùng mô hình gì trong đầu?
- [x] 2,8 tỉ. Một đường thẳng: giá = 0,04 × diện tích :: Hai điểm thì kẻ được đúng một đường thẳng. Có một nghìn căn nằm lộn xộn thì kẻ đường nào? Đó là linear regression.
- [ ] 3 tỉ. Lấy trung bình giá của mọi căn đã biết rồi làm tròn :: Trung bình bỏ qua chuyện căn này nhỏ hơn mức giữa.
- [ ] Không đoán được :: Bạn đoán được, chỉ là chưa chắc chắn.
:::

:::hoi nhac-1 tay
Nhắc bài Hàm loss. Dùng MSE là ngầm tin điều gì về sai số?
- [x] Sai số có hình chuông với độ rộng như nhau ở mọi chỗ :: Vì vậy vài căn biệt thự giá trên trời có thể kéo lệch cả đường thẳng.
- [ ] Mọi sai số đều bằng 0 nếu có đủ dữ liệu để train thật lâu :: Khi đó không cần loss.
- [ ] Sai số luôn dương :: Có căn đắt hơn dự đoán, có căn rẻ hơn.
:::

# 2. Căng dây thun
> Đóng đinh ở mỗi điểm dữ liệu, buộc dây thun từ đinh tới một thanh gỗ dài.

Thả tay ra, thanh gỗ tự xoay tới chỗ các dây kéo cân bằng nhau. Đinh nào ở rất xa thì kéo rất mạnh, vì lực tăng theo khoảng cách.

Chỗ đứng yên đó chính là đường thẳng bình phương nhỏ nhất.

# 3. Hai cách tìm
> Bài toán hiếm hoi có đáp án bằng công thức.

## Tính tay một lần

Ba căn nhà: 1, 2, 3 (chục mét vuông), giá 2, 4, 5 (tỉ). Đoán $\hat y = wx + b$.

Thử $w = 1{,}5$ và $b = 1$: đoán ra 2,5 rồi 4 rồi 5,5. Sai số: 0,5 và 0 và 0,5. Loss = (0,25 + 0 + 0,25)/3 ≈ **0,167**.

Thử $w = 2$ và $b = 0$: đoán 2, 4, 6. Sai số 0, 0, 1. Loss = 1/3 ≈ **0,333**. Trúng hai căn nhưng loss cao hơn, vì một lần sai to bị bình phương lên.

Công thức cho một đặc trưng: $w$ bằng tổng các tích độ lệch chia cho tổng bình phương độ lệch của $x$.

$$
w = \frac{\sum (x_i - \bar x)(y_i - \bar y)}{\sum (x_i - \bar x)^2} \qquad b = \bar y - w \bar x
$$

Ở đây $\bar x = 2$ và $\bar y = 3{,}67$. Tử là $(-1)(-1{,}67) + 0 + (1)(1{,}33) = 3$. Mẫu là $1 + 0 + 1 = 2$. Vậy $w = 1{,}5$ và $b = 0{,}67$. Đó là đường tốt nhất, với loss khoảng 0,056.

:::chay khop_ba_diem.py
import numpy as np
x, y = np.array([1.0, 2.0, 3.0]), np.array([2.0, 4.0, 5.0])
w = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()  #: Đúng công thức trên giấy, viết cho cả mảng.
b = y.mean() - w * x.mean()  #: Đường tốt nhất luôn đi qua điểm trung bình của dữ liệu.
print(w.round(2), b.round(2), "loss", ((w * x + b - y) ** 2).mean().round(3))
:::


$$
\hat y = w_1 x_1 + \dots + w_d x_d + b = Xw \qquad L(w) = \frac{1}{n} \|Xw - y\|^2
$$

$X$ là bảng dữ liệu: mỗi dòng một căn nhà, mỗi cột một đặc trưng. $w$ là các trọng số, $n$ là số dòng (thêm một cột toàn số 1 vào $X$ thì $b$ cũng thành một trọng số).

**Cách 1, công thức.** Đặt gradient bằng 0, ra **phương trình chuẩn**:

$$
X^\top X \, w = X^\top y
$$

Hình dung: $Xw$ chỉ tới được các điểm trong span của các cột. Điểm gần $y$ nhất là **bóng** của $y$ xuống span đó, nên phần dư phải vuông góc với mọi cột: $X^\top(y - Xw) = 0$. Bài Dot product đã làm đúng việc này với một vector.

**Cách 2, gradient descent.** Chậm hơn với bảng nhỏ, nhưng dùng được khi có hàng triệu cột hoặc dữ liệu không vừa bộ nhớ.

**Đọc hệ số**: $w_1 = 0{,}04$ nghĩa là thêm 1 m² thì giá tăng 0,04 tỉ, **khi giữ nguyên mọi cột khác**. Vế sau hay bị quên.

:::hoi vi-sao tay
Hai cột diện tích theo m² và theo feet vuông cùng có trong bảng. Hệ số sẽ thế nào?
- [ ] Mỗi cột chia đôi cho công bằng :: Có vô số cách chia mà loss như nhau.
- [x] Không xác định, có thể ra +500 và -499 :: Hai cột cùng hướng thì `XᵀX` không đảo ngược được. Dự đoán vẫn ổn nhưng hệ số vô nghĩa. Bỏ bớt một cột, hoặc thêm phạt L2.
- [ ] Báo lỗi ngay :: Thường chỉ ra số rất lớn, vì làm tròn che mất chỗ bằng 0.
:::

# 4. Xoay từng chút
> Các đoạn thẳng đứng là sai số. Loss là trung bình bình phương độ dài của chúng.

:::thuat
## Khớp đường thẳng
goi: khop(x, y, lr)
nhap: x = [1, 2, 3, 4, 5] :: x
nhap: y = [2, 3, 5, 4, 6] :: y
nhap: lr = 0.05 :: Learning rate
mau: Có một điểm lạc loài | y=[2, 3, 5, 4, 14]
mau: Bước quá dài | lr=0.09
mau: Đi xuống | y=[9, 7, 6, 3, 1]
kiem: 2 <= len(x) == len(y) <= 10 and max(map(abs, x)) <= 6 and max(map(abs, y)) <= 20 and 0 < lr <= 0.1 :: Từ 2 tới 10 điểm, x tới 6, y tới 20, learning rate tới 0,1.
ve: diem [[a, b] for a, b in zip(x, y)] | thang=[(w, b)] | doan=[[a, c, a, w * a + b] for a, c in zip(x, y)] | ten=Đường thẳng và các đoạn sai số
ve: duong {"loss": loss} | ten=Loss qua từng bước
bien: w, b
---
#%%
def khop(x, y, lr):
    w, b, n, loss = 0.0, 0.0, len(x), []
    for buoc in range(16):  #= Lặp lại nhiều lần
        e = [w * a + b - c for a, c in zip(x, y)]  #= Đo sai số từng điểm
        loss.append(round(sum(v * v for v in e) / n, 3))  #: Bước {buoc}: đường y = {w:.2f}x + {b:.2f}, loss {loss[-1]}.
        gw = 2 / n * sum(v * a for v, a in zip(e, x))
        gb = 2 / n * sum(e)  #= Tính độ dốc theo w và b
        w, b = round(w - lr * gw, 4), round(b - lr * gb, 4)  #= Xoay và dời đường thẳng ngược độ dốc
    return w, b
:::

Mẫu "Có một điểm lạc loài": một điểm duy nhất kéo cả đường lệch hẳn. Đó là cái giá của bình phương.

# 5. Tự code: hai cách, cùng một đáp án
> Theo khung `fit` và `predict`.

:::code hoi-quy-tuyen-tinh
:::

# 6. Trong AI: giá nhà có thêm vài cột
> So với baseline trước, rồi mới nhìn hệ số.

:::chay gia_nha.py
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
r = np.random.default_rng(0)
n = 400
dt = r.uniform(30, 150, n)  #: Diện tích từ 30 tới 150 m².
phong = np.clip((dt / 35 + r.normal(0, 0.6, n)).round(), 1, 6)  #: Số phòng **phụ thuộc** diện tích, có chút ngẫu nhiên. `clip` kẹp trong khoảng 1 tới 6.
xa = r.uniform(0, 20, n)  #: Cách trung tâm bao nhiêu km.
gia = 0.045 * dt + 0.10 * phong - 0.12 * xa + 1.5 + r.normal(0, 0.4, n)  #: Luật thật, cộng nhiễu. Ta giả vờ không biết dòng này.
X = np.c_[dt, phong, xa]
Xa, Xb, ya, yb = train_test_split(X, gia, random_state=0)
m = LinearRegression().fit(Xa, ya)
def rmse(a, b):  #: Căn của trung bình bình phương sai số, cùng đơn vị với giá.
    return float(np.sqrt(((a - b) ** 2).mean()))
print("luôn đoán giá trung bình:", round(rmse(yb, ya.mean()), 2), "tỉ")  #: Baseline: không nhìn gì cả.
print("linear regression:       ", round(rmse(yb, m.predict(Xb)), 2), "tỉ  (nhiễu thật là 0.40)")  #: Sát mức nhiễu, tức là đã hết cỡ.
print("hệ số:", dict(zip(["m2", "phòng", "km"], m.coef_.round(3).tolist())))  #: Rất gần luật thật ở trên.
m1 = LinearRegression().fit(Xa[:, [1]], ya)  #: Giờ chỉ đưa một cột số phòng.
print("chỉ dùng số phòng, hệ số:", m1.coef_.round(2))  #: Lớn gấp nhiều lần 0.10. Số phòng đang "nhận công" thay cho diện tích.
:::

Chỉ dùng số phòng thì hệ số lớn gấp nhiều lần. Vì nhà nhiều phòng thường rộng, số phòng "ăn theo" diện tích. Hệ số phụ thuộc vào **những cột khác có mặt trong bảng**.

# 7. Lỗi hay gặp
> Hệ số không phải là nguyên nhân.

:::hoi loi-1 tay
Hồi quy cho thấy số lính cứu hỏa càng đông thì thiệt hại càng lớn. Nên gửi ít lính hơn?
- [ ] Nên, dữ liệu đã nói vậy :: Dữ liệu chỉ nói hai thứ đi cùng nhau.
- [x] Không. Đám cháy lớn gây ra cả hai :: Biến ẩn. Hồi quy trên dữ liệu quan sát cho biết tương quan, muốn nói nguyên nhân thì cần thí nghiệm.
- [ ] Phải thêm dữ liệu mới biết :: Thêm bao nhiêu dữ liệu cùng kiểu cũng không đổi kết luận sai này.
:::

:::hoi loi-2 tay
Mô hình train trên căn từ 30 tới 150 m². Dùng nó đoán giá biệt thự 1 000 m². Có tin được không?
- [ ] Được, đường thẳng kéo dài vô tận :: Đường thẳng thì kéo dài được, thực tế thì chưa chắc.
- [x] Không, đây là ngoại suy ra ngoài vùng đã thấy :: Mô hình không biết gì về vùng đó và cũng không báo cho bạn. Hãy ghi lại khoảng dữ liệu đã train và cảnh báo khi vượt ra ngoài.
- [ ] Được nếu R² cao :: R² chỉ đo trong vùng dữ liệu đã có.
:::

# 8. Bài tập
> Bài đầu cho thấy "tuyến tính" không có nghĩa là đường thẳng.

:::baitap duong-cong phan-du ridge
:::

# 9. Kiểm tra
> Nhớ thanh gỗ và dây thun.

:::giaithich giai-thich
Linear regression tìm cái gì, và tìm bằng cách nào?
- Tìm trọng số để tổng có trọng số của các đặc trưng gần với nhãn nhất.
- Gần nhất theo nghĩa trung bình bình phương sai số nhỏ nhất.
- Có thể giải thẳng bằng phương trình chuẩn, hoặc đi dần bằng gradient descent.
- Mỗi hệ số là mức đổi của kết quả khi tăng một đơn vị và giữ nguyên các cột khác.
:::

:::hoi kt-1 tay
Phần dư (sai số) vẽ theo x có hình chữ U. Điều đó nói gì?
- [ ] Mô hình rất tốt, vì sai số nằm theo một hình đều đặn :: Phần dư của mô hình tốt trông như nhiễu, không có hình gì.
- [x] Quan hệ thật cong, đường thẳng chưa đủ :: Thêm cột x², hoặc dùng mô hình khác. Vẽ phần dư là cách rẻ nhất để biết mô hình còn thiếu gì.
- [ ] Cần thêm dữ liệu :: Thêm dữ liệu thì đường thẳng vẫn thẳng.
:::
