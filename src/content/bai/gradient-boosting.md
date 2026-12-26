---
title: Gradient boosting và XGBoost
phase: 5
order: 16
summary: Mỗi cây mới sửa lỗi của các cây trước. Thuật toán mạnh nhất cho dữ liệu bảng, và là gradient descent trá hình.
pattern: khớp phần còn sai, cộng dồn
needs: [random-forest, toi-uu]
mainTask: boosting
lab:
  id: gradient-boosting
  title: Sửa phần còn sai
  text: Từng gốc cây nhỏ khớp vào sai số còn lại, dự đoán gần dần tới dữ liệu.
videos:
  - "3CC4N4z3GJc | Gradient Boost Part 1 (of 4), Regression Main Ideas | StatQuest with Josh Starmer | Cả video | Từng cây nhỏ kéo dự đoán lại gần đáp án thêm một chút. | Vì sao phải nhân mỗi cây với learning rate?"
  - "OtD8wVaFm6E | XGBoost Part 1 (of 4), Regression | StatQuest with Josh Starmer | Xem sau khi làm xong bài 5 | Similarity score và gain, cách XGBoost chọn chỗ chia. | lambda lớn thì cây bị cắt tỉa nhiều hơn hay ít hơn?"
sources:
  - "XGBoost, A Scalable Tree Boosting System | https://arxiv.org/abs/1603.02754 | Công thức gain và trọng số lá"
  - "Introduction to Boosted Trees | https://xgboost.readthedocs.io/en/stable/tutorials/model.html | Giải thích từ hàm mục tiêu tới công thức"
---

# 1. Bài kiểm tra bị trả lại
> Bạn làm sai 3 câu. Học lại thế nào cho hiệu quả?

:::hoi doan-1 tay
Cách nào khá lên nhanh nhất?
- [ ] Học lại cả quyển sách từ đầu :: Phần lớn thời gian dành cho thứ đã biết.
- [x] Chỉ học đúng phần của 3 câu sai :: Mỗi lượt học nhắm vào chỗ còn yếu. Boosting làm đúng như vậy với các cây.
- [ ] Hỏi 100 người rồi bỏ phiếu :: Đó là random forest.
:::

:::hoi nhac-1 tay
Nhắc bài Random forest. Thêm cây giúp giảm cái gì?
- [x] Variance :: Boosting thì khác, thêm cây giảm **bias**. Vì vậy nó dùng cây rất nông, còn rừng dùng cây sâu.
- [ ] Bias :: Trung bình của các cây lệch thì vẫn lệch.
- [ ] Nhiễu của dữ liệu :: Không gì giảm được nhiễu.
:::

# 2. Đánh golf
> Cú đầu đánh về phía lỗ. Cú sau sửa phần còn thiếu của cú đầu.

Không ai đánh một cú vào lỗ. Mỗi cú chỉ cần **đúng hướng và nhẹ tay**. Cú nào cũng hết sức thì bóng bay qua bay lại hai bên lỗ mãi.

# 3. Gradient descent, nhưng mỗi bước là một cái cây
> Trước giờ ta chỉnh trọng số. Bây giờ ta chỉnh thẳng dự đoán.

## Tính tay một lần

Bốn điểm: $x = 1, 2, 3, 4$ và $y = 10, 12, 20, 22$. Learning rate 0,5.

**Bắt đầu:** đoán trung bình là 16 cho mọi điểm. Phần dư: −6, −4, 4, 6.

**Cây 1** hỏi "$x \le 2$?". Trái: trung bình phần dư là −5. Phải: 5. Cộng vào một **nửa**: dự đoán thành 13,5 / 13,5 / 18,5 / 18,5. Phần dư mới: −3,5 / −1,5 / 1,5 / 3,5.

**Cây 2** cũng hỏi "$x \le 2$?": trái −2,5, phải 2,5. Dự đoán: 12,25 / 12,25 / 19,75 / 19,75. Phần dư: −2,25 / −0,25 / 0,25 / 2,25.

Mỗi vòng phần dư nhỏ dần. Tới lúc nào đó câu "$x \le 1$?" sẽ có ích hơn, và cây tiếp theo chuyển sang sửa chi tiết nhỏ hơn.

So với random forest: rừng gồm những cây **to, độc lập, chạy song song**, lấy trung bình để giảm variance. Boosting gồm những cây **nhỏ, nối tiếp nhau**, cây sau sửa lỗi cây trước để giảm bias. Vì vậy thêm cây vào rừng thì không bao giờ hại, còn thêm quá nhiều cây vào boosting thì học vẹt.


$$
F_0(x) = \bar y \qquad F_{m}(x) = F_{m-1}(x) + \eta \, h_m(x)
$$

$F_m$ là cả mô hình sau khi đã có $m$ cây, bắt đầu từ $F_0$ là cứ đoán trung bình. $\eta$ là learning rate. $h_m$ là một cây nhỏ, train để đoán **phần dư** $r_i = y_i - F_{m-1}(x_i)$.

Vì sao gọi là gradient? Với loss $\frac{1}{2}(y - F)^2$, đạo hàm theo $F$ là $-(y - F)$. Phần dư chính là **ngược dấu gradient**. Đổi loss khác thì chỉ cần đổi công thức này: phân lớp thì khớp $y - p$.

**XGBoost** thêm ba thứ:

1. Dùng cả đạo hàm bậc hai $h$ để biết bước bao xa. Trọng số tốt nhất của một lá là $w^* = -\dfrac{\sum g_i}{\sum h_i + \lambda}$.
2. Phạt cây phức tạp ngay trong công thức chọn chỗ chia:

$$
\text{gain} = \frac{1}{2}\left[\frac{G_L^2}{H_L + \lambda} + \frac{G_R^2}{H_R + \lambda} - \frac{(G_L + G_R)^2}{H_L + H_R + \lambda}\right] - \gamma
$$

   $G$ và $H$ là tổng các $g_i$ và $h_i$ của những mẫu rơi sang trái ($L$) hoặc phải ($R$). $\lambda$ và $\gamma$ là hai mức phạt bạn tự đặt: lớn thì cây ngại chia thêm.
3. Kỹ thuật: gom giá trị thành các ngăn, tự học nhánh mặc định cho ô thiếu, chạy song song.

**Ba núm quan trọng**: learning rate nhỏ (0,03 tới 0,1), số cây chọn bằng early stopping, độ sâu 3 tới 8.

:::hoi vi-sao tay
Giảm learning rate 10 lần thì phải đổi gì theo?
- [x] Tăng số cây khoảng 10 lần :: Bước ngắn thì cần nhiều bước. Đổi lại kết quả thường tốt hơn một chút. Để early stopping tự tìm số cây.
- [ ] Giảm số cây xuống khoảng 10 lần cho cân :: Mô hình sẽ underfitting.
- [ ] Không cần đổi gì :: Cùng số cây thì mô hình mới đi được một phần mười đường.
:::

# 4. Sửa phần còn sai
> Mỗi vòng thêm một "cây" chỉ có một câu hỏi.

:::thuat
## Boosting bằng cây một câu hỏi
goi: boost(x, y, lr)
nhap: x = [1, 2, 3, 4, 5, 6, 7, 8] :: x
nhap: y = [2, 3, 3, 7, 8, 7, 4, 3] :: y
nhap: lr = 0.5 :: Learning rate
mau: Mạnh tay, sửa hết mỗi vòng | lr=1
mau: Nhẹ tay | lr=0.15
mau: Có điểm lạc loài | y=[2, 3, 3, 20, 8, 7, 4, 3]
kiem: 3 <= len(x) == len(y) <= 12 and list(x) == sorted(set(x)) and 0 < lr <= 1.5 :: Từ 3 tới 12 điểm, x tăng dần, learning rate tới 1,5.
ve: diem [[a, b] for a, b in zip(x, y)] | doan=[[x[k] - 0.5, F[k], x[k] + 0.5, F[k]] for k in range(len(F))] | ten=Bậc thang là dự đoán hiện tại
ve: cot du | sang=ben_trai | ten=Phần còn sai, cây mới phải khớp vào đây. Màu cam là nhánh trái
ve: duong {"loss": loss} | ten=Loss sau mỗi cây
bien: m, t, a, b
---
#%%
def boost(x, y, lr):
    n = len(x)
    F = [round(sum(y) / n, 2)] * n  #= Bắt đầu bằng trung bình  #: Dự đoán đầu tiên: ai cũng là trung bình {F[0]}.
    m, t, a, b, ben_trai, du = 0, None, None, None, [], [round(v - f, 2) for v, f in zip(y, F)]
    loss = [round(sum(e * e for e in du) / n, 2)]
    for m in range(1, 13):  #= Lặp: thêm từng cây
        ben_trai = []
        du = [round(v - f, 2) for v, f in zip(y, F)]  #= Tính phần còn sai  #: Vòng {m}: phần còn sai là {du}.
        def loi(k):
            p, q = sum(du[:k]) / k, sum(du[k:]) / (n - k)
            return sum((e - p) ** 2 for e in du[:k]) + sum((e - q) ** 2 for e in du[k:])
        k = min(range(1, n), key=loi)  #= Tìm câu hỏi khớp phần sai tốt nhất
        t, a, b = (x[k - 1] + x[k]) / 2, round(sum(du[:k]) / k, 2), round(sum(du[k:]) / (n - k), 2)
        ben_trai = list(range(k))
        F = [round(f + lr * (a if i < k else b), 2) for i, f in enumerate(F)]  #= Cộng thêm một phần của cây mới vào dự đoán
        loss.append(round(sum((v - f) ** 2 for v, f in zip(y, F)) / n, 2))  #: Cây {m}: "x ≤ {t}?" trái cộng {a}, phải cộng {b}, nhân {lr}. Loss còn {loss[-1]}.
    return F
:::

Mẫu "Có điểm lạc loài": các cây sau dồn sức cho đúng một điểm. Boosting nhạy với nhãn sai hơn random forest nhiều.

# 5. Tự code: gradient boosting
> Cây hồi quy một câu hỏi, cộng dồn hàng trăm lần.

:::code boosting
:::

# 6. Trong AI: vẫn thắng mạng neural trên dữ liệu bảng
> Dùng bản có sẵn trong scikit-learn, cùng họ với LightGBM.

:::chay hist_boosting.py
import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split
r = np.random.default_rng(0)
n = 4000
X = r.uniform(-1, 1, (n, 8))
y = 3 * np.sin(4 * X[:, 0]) * (X[:, 1] > 0)  #: Quy luật có đường cong **và** có điều kiện: cột 0 chỉ có tác dụng khi cột 1 dương. Model tuyến tính chịu thua kiểu này.
y += 2 * X[:, 2] * X[:, 3] + X[:, 4] ** 2 + r.normal(0, 0.3, n)
X[r.random(X.shape) < 0.05] = np.nan  #: Đục lỗ ngẫu nhiên 5% số ô, như dữ liệu thật.
Xa, Xb, ya, yb = train_test_split(X, y, random_state=0)
Xa0, Xb0 = np.nan_to_num(Xa), np.nan_to_num(Xb)  #: Ridge và rừng không nhận ô thiếu theo cách này, nên phải điền 0.
def rmse(p):
    return np.sqrt(((yb - p) ** 2).mean()).round(3)
print("đoán trung bình:  ", rmse(ya.mean()))
print("ridge:            ", rmse(Ridge().fit(Xa0, ya).predict(Xb0)))
print("random forest:    ", rmse(RandomForestRegressor(100, random_state=0).fit(Xa0, ya).predict(Xb0)))
gb = HistGradientBoostingRegressor(learning_rate=0.05, max_iter=2000, early_stopping=True, random_state=0).fit(Xa, ya)  #: Cho phép tới 2000 cây, nhưng `early_stopping` tự giữ riêng một phần dữ liệu để biết lúc nào nên dừng.
print("gradient boosting:", rmse(gb.predict(Xb)), f"dừng sau {gb.n_iter_} cây, tự xử lý ô thiếu")
:::

Muốn dùng XGBoost thật thì chạy trên máy hoặc Colab: `pip install xgboost`, rồi `XGBRegressor(...)`, khung `fit` và `predict` giống hệt.

# 7. Lỗi hay gặp
> Mạnh tay quá thì hỏng.

:::hoi loi-1 tay
Train 5 000 cây với learning rate 0,3, không early stopping. Loss train gần 0, val tăng dần. Vì sao khác random forest?
- [ ] Vì cây của boosting sâu hơn nhiều, mà cây càng sâu thì càng dễ học thuộc từng dòng dữ liệu :: Thường nông hơn.
- [x] Mỗi cây sửa lỗi của cây trước, tới lúc chỉ còn nhiễu để sửa thì nó học luôn nhiễu :: Thêm cây ở boosting là tăng độ phức tạp. Luôn dùng tập val và early stopping.
- [ ] Vì dữ liệu quá ít :: Nhiều dữ liệu thì chậm hỏng hơn, nhưng vẫn hỏng.
:::

:::hoi loi-2 tay
XGBoost cho xác suất, bạn đặt `scale_pos_weight=50` vì lớp hiếm. Xác suất 0,7 có nghĩa là 70% không?
- [ ] Có, đã là xác suất do mô hình trả ra thì đọc thẳng như vậy :: Trọng số đã làm lệch xác suất.
- [x] Không, đặt trọng số lớp làm xác suất bị đẩy lên :: Thứ hạng vẫn dùng được. Cần xác suất đúng thì đừng đặt trọng số mà chỉnh ngưỡng, hoặc hiệu chỉnh (calibration) lại sau.
- [ ] Có nếu AUC cao :: AUC chỉ nói về thứ hạng.
:::

# 8. Bài tập
> Bài thứ hai là trái tim của XGBoost.

:::baitap phan-du-loss gain-xgboost tv-dung-som boosting-phan-lop
:::

# 9. Kiểm tra
> Nhớ những cú đánh golf.

:::giaithich giai-thich
Gradient boosting khác random forest ở những điểm nào?
- Cây được train nối tiếp, mỗi cây khớp vào phần còn sai của các cây trước.
- Dùng cây nông, giảm bias, còn rừng dùng cây sâu và giảm variance.
- Thêm quá nhiều cây thì overfitting, nên cần learning rate nhỏ và early stopping.
- Thường chính xác hơn trên dữ liệu bảng nhưng phải chỉnh nhiều hơn.
:::

:::hoi kt-1 tay
Loss là bình phương. Cây tiếp theo được train để đoán cái gì?
- [ ] y :: Đó là cây của random forest.
- [x] y trừ dự đoán hiện tại :: Chính là phần còn sai, cũng là ngược dấu gradient.
- [ ] Trung bình của các cây trước :: Không dùng để làm gì.
:::
