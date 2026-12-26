---
title: Support Vector Machine
phase: 5
order: 17
summary: Trong mọi đường thẳng chia được hai lớp, chọn đường cách xa hai bên nhất. Và mẹo kernel để chia đường cong.
pattern: để lề rộng nhất, chỉ các điểm sát lề quyết định
needs: [logistic-regression, dot-product]
mainTask: svm-hinge
lab:
  id: svm
  title: Nới lề cho rộng
  text: Đường ranh giới và hai lề dịch dần, chỉ các điểm sát lề có tiếng nói.
videos:
  - "efR1C6CvhmE | Support Vector Machines Part 1 (of 3), Main Ideas!!! | StatQuest with Josh Starmer | Cả video | Lề, lề mềm, và ý tưởng nâng dữ liệu lên chiều cao hơn. | Vì sao cho phép vài điểm sai lại tốt hơn?"
sources:
  - "scikit-learn, Support Vector Machines | https://scikit-learn.org/stable/modules/svm.html | Công thức, kernel, lời khuyên khi dùng"
---

# 1. Con đường giữa hai làng
> Hai làng không ưa nhau. Bạn kẻ một con đường chia đôi.

:::hoi doan-1 tay
Có rất nhiều đường thẳng chia được hai làng. Kẻ đường nào?
- [ ] Sát làng bên trái, để làng bên phải còn nhiều đất trống mà xây thêm nhà :: Nhà nào mới xây hơi lệch là nằm sai bên.
- [x] Chính giữa, cách nhà gần nhất của mỗi làng xa nhất có thể :: Khoảng trống hai bên gọi là **lề (margin)**. Lề rộng thì nhà mới xây lệch chút vẫn đúng bên.
- [ ] Đường nào cũng như nhau :: Trên các nhà đã có thì như nhau, với nhà mới thì khác.
:::

:::hoi nhac-1 tay
Nhắc bài Logistic regression. Điểm nằm rất xa ranh giới và đã đúng thì ảnh hưởng tới train ra sao?
- [x] Vẫn kéo một chút, vì xác suất không bao giờ đúng bằng 1 :: SVM khác ở chỗ này: điểm đã đúng và đủ xa thì hoàn toàn không ảnh hưởng.
- [ ] Không ảnh hưởng :: Loss của nó rất nhỏ nhưng khác 0.
- [ ] Ảnh hưởng nhiều nhất, vì nó cách ranh giới xa nhất :: Điểm sát ranh giới hoặc sai mới kéo mạnh.
:::

# 2. Bơm phồng quả bóng dài
> Đặt một quả bóng dài giữa hai làng rồi bơm cho phồng hết cỡ.

Nó phồng tới khi chạm vào vài ngôi nhà ở hai bên thì dừng. Chỉ **những nhà bị chạm** quyết định con đường nằm ở đâu. Phá hết các nhà khác thì đường vẫn vậy. Những nhà bị chạm gọi là **support vector**.

# 3. Lề và hinge loss
> Nhãn viết là -1 và +1.

## Tính tay một lần

Ranh giới $z = x - 3$ (một đặc trưng), nhãn là +1 hoặc −1. Hinge loss của một điểm là $\max(0, 1 - y \cdot z)$.

| Điểm | Nhãn | $z$ | $y \cdot z$ | Loss | Nghĩa |
|---|---|---|---|---|---|
| $x = 6$ | +1 | 3 | 3 | 0 | Đúng, cách xa: không quan tâm |
| $x = 3{,}5$ | +1 | 0,5 | 0,5 | 0,5 | Đúng nhưng **sát quá**, vẫn bị phạt |
| $x = 4$ | −1 | 1 | −1 | 2 | Sai |
| $x = 1$ | −1 | −2 | 2 | 0 | Đúng, cách xa |

Dòng thứ hai là điểm khác biệt với cách đếm đúng sai: SVM đòi đúng **có khoảng cách an toàn**. So với logistic regression: log loss không bao giờ về đúng 0, nên điểm nào cũng còn kéo chút ít. Hinge loss về hẳn 0, nên các điểm ở xa hoàn toàn không có tiếng nói.

Vì sao lề rộng thì tốt? Dữ liệu mới sẽ hơi khác dữ liệu cũ. Đường nằm sát một bên thì lệch chút là sang nhầm phía. Đường nằm chính giữa chịu được độ lệch lớn nhất về cả hai phía.


Muốn mọi điểm nằm ngoài lề: $y_i (w \cdot x_i + b) \ge 1$. Bề rộng của lề là $2 / \|w\|$, nên nới lề là làm $\|w\|$ nhỏ lại. Cho phép vài điểm phạm lề, ta được:

$$
L = \frac{\lambda}{2} \|w\|^2 + \frac{1}{n} \sum_i \max\big(0,\; 1 - y_i(w \cdot x_i + b)\big)
$$

$y_i$ là nhãn, viết bằng 1 và -1 thay cho 1 và 0. $\lambda$ cho biết ta quý lề rộng tới đâu so với việc phân đúng. Phần thứ hai là **hinge loss**: đúng và cách ranh giới từ 1 trở lên thì phạt đúng bằng 0.

**Mẹo kernel.** Dữ liệu vòng tròn không chia được bằng đường thẳng, nhưng thêm cột $x^2 + y^2$ thì chia được. Nâng lên nhiều chiều thì tốn, nhưng SVM chỉ cần **dot product** giữa các điểm, và có những hàm tính thẳng dot product ở chiều cao mà không phải đi lên đó:

$$
K(a, b) = e^{-\gamma \|a - b\|^2}
$$

Kernel RBF này ứng với vô hạn chiều. Hãy đọc nó là "hai điểm giống nhau tới mức nào".

**Ngày nay** SVM ít dùng cho dữ liệu lớn (chi phí tăng theo $n^2$ trở lên), nhưng hinge loss, ý tưởng lề và kernel xuất hiện khắp nơi: contrastive learning, reward model đều có "lề".

:::hoi vi-sao tay
Tham số C lớn (tức là λ nhỏ) thì SVM hành xử thế nào?
- [x] Cố không để điểm nào sai, chấp nhận lề hẹp :: Dễ overfitting. C nhỏ thì lề rộng, chịu vài điểm sai.
- [ ] Lề rộng ra, chấp nhận cho nhiều điểm nằm sai phía hơn :: Ngược lại.
- [ ] Không ảnh hưởng :: Đây là núm quan trọng nhất.
:::

# 4. Nới dần
> Đường liền là ranh giới, hai đường mờ là lề. Viền cam là các điểm đang có tiếng nói.

:::thuat khoa=svm-hinge
## Train bằng hinge loss
goi: train(diem, lam)
nhap: diem = [[1, 1, -1], [2, 1, -1], [1, 2.5, -1], [2.2, 2, -1], [4, 3, 1], [5, 2, 1], [4.5, 4.5, 1], [5.5, 3.5, 1]] :: Các điểm (x, y, nhãn -1 hoặc 1)
nhap: lam = 0.02 :: Mức phạt, nhỏ thì cố không sai
mau: Có điểm lấn sang | diem=[[1, 1, -1], [2, 1, -1], [1, 2.5, -1], [3.8, 3.2, -1], [4, 3, 1], [5, 2, 1], [4.5, 4.5, 1], [5.5, 3.5, 1]]
mau: Phạt nặng, lề rất rộng | lam=0.3
kiem: 2 <= len(diem) <= 12 and all(len(d) == 3 and d[2] in (-1, 1) and max(abs(d[0]), abs(d[1])) <= 6 for d in diem) and 0 < lam <= 1 :: Mỗi điểm 3 số, nhãn -1 hoặc 1, tọa độ tới 6, mức phạt tới 1.
ve: diem [list(d) for d in diem] | thang=[(-w[0] / w[1], (c - b) / w[1]) for c in (0, 1, -1)] if abs(w[1]) > 1e-3 else [] | sang=sat | khung=[0, 6.5, 0, 5.5] | ten=Ranh giới và hai lề
bien: buoc, le, sai
---
#%%
def train(diem, lam):
    w, b, n, sat, le, sai, buoc = [0.0, 0.01], 0.0, len(diem), [], None, None, 0
    for buoc in range(1, 1501):  #= Lặp lại nhiều lần
        lr = 1 / (lam * (buoc + 60))
        sat = [i for i, (x, y, c) in enumerate(diem) if c * (w[0] * x + w[1] * y + b) < 1]  #= Tìm các điểm nằm trong lề hoặc sai bên
        w = [round(w[k] * (1 - lr * lam) + lr / n * sum(diem[i][2] * diem[i][k] for i in sat), 5) for k in (0, 1)]  #= Co w lại một chút, rồi để các điểm đó kéo
        b = round(b + min(lr, 0.5) / n * sum(diem[i][2] for i in sat), 5)
        if buoc in (1, 3, 8, 20, 50, 120, 300, 700, 1500):
            sat = [i for i, (x, y, c) in enumerate(diem) if c * (w[0] * x + w[1] * y + b) < 1.02]
            le = round(2 / max((w[0] ** 2 + w[1] ** 2) ** 0.5, 1e-6), 2)
            sai = sum(c * (w[0] * x + w[1] * y + b) <= 0 for x, y, c in diem)  #: Sau {buoc} bước: lề rộng {le}, {len(sat)} điểm trong hoặc sát lề đang quyết định ranh giới, {sai} điểm sai bên.
    return w, b
:::

# 5. Tự code: SVM tuyến tính
> Hinge loss và gradient descent, không cần thư viện tối ưu.

:::code svm-hinge
:::

# 6. Trong AI: kernel làm được gì
> Hai vòng tròn lồng nhau.

:::chay kernel.py
import numpy as np
from sklearn.svm import SVC
r = np.random.default_rng(0)
g = r.uniform(0, 2 * np.pi, 400)  #: Góc ngẫu nhiên quanh vòng tròn.
R = np.repeat([1.0, 2.5], 200) + r.normal(0, 0.25, 400)  #: 200 điểm trên vòng trong, 200 điểm trên vòng ngoài.
X = np.c_[R * np.cos(g), R * np.sin(g)]
y = np.repeat([0, 1], 200)
i = r.permutation(400)
a, b = i[:250], i[250:]
print("đường thẳng:       ", SVC(kernel="linear").fit(X[a], y[a]).score(X[b], y[b]))  #: Gần như tung đồng xu. Không đường thẳng nào tách được vòng trong khỏi vòng ngoài.
Z = np.c_[X, (X ** 2).sum(axis=1)]  #: Thêm cột bình phương khoảng cách tới tâm. Vòng ngoài được "nâng" lên cao, và một mặt phẳng cắt ngang là tách được.
print("tự thêm cột x²+y²: ", SVC(kernel="linear").fit(Z[a], y[a]).score(Z[b], y[b]))
for gm in (0.01, 1, 300):  #: Kernel RBF tự làm việc nâng chiều đó. `gamma` là tầm nhìn của mỗi điểm.
    m = SVC(kernel="rbf", gamma=gm).fit(X[a], y[a])
    print(f"RBF gamma={gm:<6}: train {m.score(X[a], y[a]):.0%}, mới {m.score(X[b], y[b]):.0%}, {m.n_support_.sum()} support vector")
:::

`gamma` quá lớn: mỗi điểm chỉ thấy chính nó, học thuộc. Quá nhỏ: ai cũng giống ai, thành đường thẳng.

# 7. Lỗi hay gặp
> SVM sống bằng khoảng cách.

:::hoi loi-1 tay
SVM chạy rất lâu và chỉ đúng 55%. Dữ liệu có cột từ 0 tới 1 và cột từ 0 tới 1 triệu. Làm gì trước?
- [ ] Tăng C :: Chưa đụng tới gốc của vấn đề.
- [x] Chuẩn hóa các cột :: Cột triệu nuốt hết khoảng cách. Đây là lý do số một làm SVM kém.
- [ ] Đổi sang kernel khác :: Kernel nào cũng dựa trên khoảng cách hoặc dot product.
:::

:::hoi loi-2 tay
Dùng `decision_function` của SVM ra 2,3 và gọi đó là "xác suất 2,3". Sai ở đâu?
- [ ] Phải chia cho 100 mới thành phần trăm, nên đúng ra là 0,023, tức là 2,3% :: Không có cách chia đơn giản nào.
- [x] Đó là khoảng cách có dấu tới ranh giới, không phải xác suất :: Muốn xác suất thì phải khớp thêm một hàm sigmoid lên con số đó (Platt scaling), hoặc dùng logistic regression.
- [ ] Phải lấy trị tuyệt đối :: Dấu cho biết thuộc lớp nào.
:::

# 8. Bài tập
> Bài cuối nối kernel với attention.

:::baitap hinge support-vector kernel-rbf
:::

# 9. Kiểm tra
> Nhớ quả bóng dài giữa hai làng.

:::giaithich giai-thich
SVM chọn ranh giới thế nào? Support vector là gì?
- Chọn đường chia hai lớp có lề rộng nhất.
- Lề là khoảng cách từ ranh giới tới các điểm gần nhất.
- Support vector là các điểm nằm sát hoặc trong lề, chỉ chúng quyết định ranh giới.
- Kernel cho phép ranh giới cong bằng cách tính dot product ở không gian nhiều chiều hơn.
:::

:::hoi kt-1 tay
Xóa một điểm nằm rất xa lề rồi train lại. Ranh giới đổi thế nào?
- [x] Không đổi :: Hinge loss và gradient của điểm đó bằng 0.
- [ ] Đổi nhiều :: Chỉ khi xóa support vector.
- [ ] Đổi một chút :: Logistic regression thì đổi một chút, SVM thì không.
:::
