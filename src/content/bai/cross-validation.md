---
title: Cross-validation và chọn hyperparameter
phase: 5
order: 10
summary: Dữ liệu ít thì cho mọi phần thay nhau làm đề thi. Chọn cấu hình mà không tự lừa mình.
pattern: xoay vòng phần giữ lại
needs: [chia-tap, bias-variance]
mainTask: k-phan
lab:
  id: cross-validation
  title: Năm lượt thi, mỗi lượt một phần
  text: Từng phần dữ liệu lần lượt làm tập val, điểm cuối là trung bình.
videos:
  - "fSytzGwwBVw | Machine Learning Fundamentals, Cross Validation | StatQuest with Josh Starmer | Cả video, 6 phút | Vì sao để mọi phần dữ liệu đều được làm đề thi. | Mười phần thì phải train bao nhiêu lần?"
sources:
  - "scikit-learn, Cross-validation | https://scikit-learn.org/stable/modules/cross_validation.html | Các kiểu chia và khi nào dùng kiểu nào"
  - "Random Search for Hyper-Parameter Optimization | https://www.jmlr.org/papers/v13/bergstra12a.html | Vì sao tìm ngẫu nhiên thắng tìm theo lưới"
---

# 1. 100 bệnh nhân
> Chia 80 người để train, 20 người để đo.

:::hoi doan-1 tay
Đổi hạt giống ngẫu nhiên, điểm nhảy từ 70% lên 90%. Vì sao?
- [ ] Mô hình không ổn định, phải bỏ :: Có thể, nhưng có một lý do đơn giản hơn nhiều.
- [x] 20 người là quá ít, gặp người dễ hay khó là điểm đổi :: Sai số chuẩn với n = 20 cỡ 9 điểm phần trăm. Cần tận dụng cả 100 người làm đề thi.
- [ ] Hạt giống 90% là hạt giống tốt, dùng nó :: Đó là tự lừa mình.
:::

:::hoi nhac-1 tay
Nhắc bài Chia tập. Chuẩn hóa dữ liệu phải `fit` ở đâu?
- [x] Chỉ trên phần train :: Trong cross-validation, "phần train" đổi mỗi lượt, nên phải fit lại mỗi lượt.
- [ ] Trên toàn bộ dữ liệu :: Rò rỉ thông tin.
- [ ] Trên phần val :: Ngược.
:::

# 2. Năm bạn thay nhau ra đề
> Nhóm học năm người, mỗi buổi một người giữ đề, bốn người ôn.

Sau năm buổi, ai cũng từng là người ra đề. Điểm trung bình năm buổi đáng tin hơn điểm một buổi, và không ai được chấm bằng đề mà mình đã ôn.

# 3. K phần
> Mỗi mẫu được dùng để val đúng một lần, để train K - 1 lần.

## Vì sao một lần chia là chưa đủ

Có 200 dòng, chia 160/40. Chấm trên 40 dòng thì mỗi câu đáng 2,5 điểm phần trăm. Tình cờ rơi vào phần dễ là được 90%, rơi vào phần khó thì 78%. Bạn sẽ tưởng cấu hình này hơn cấu hình kia trong khi chỉ là hên xui.

:::chay hen_xui.py
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.tree import DecisionTreeClassifier
X, y = load_breast_cancer(return_X_y=True)
X, y = X[:200], y[:200]  #: Giả vờ chỉ có 200 dòng.
mot_lan = []
for hat in range(12):  #: Cùng model, cùng dữ liệu, chỉ đổi **cách xáo**.
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.2, random_state=hat)
    mot_lan.append(DecisionTreeClassifier(random_state=0).fit(Xa, ya).score(Xb, yb))
print("chia một lần, 12 kiểu xáo:", f"từ {min(mot_lan):.0%} tới {max(mot_lan):.0%}")  #: Chênh lệch này chỉ là may rủi.
cv = cross_val_score(DecisionTreeClassifier(random_state=0), X, y, cv=5)  #: Chia 5 phần, mỗi phần làm đề một lần.
print("5 phần:", cv.round(2), f"trung bình {cv.mean():.0%} ± {cv.std():.0%}")  #: Có cả con số dao động, để biết tin được tới đâu.
:::


Chia dữ liệu thành $K$ phần. Lượt $k$: train trên mọi phần trừ phần $k$, đo trên phần $k$. Báo cáo trung bình **và độ lệch chuẩn** của $K$ con số.

- $K = 5$ hoặc $10$ là thói quen tốt. $K = n$ (bỏ ra từng mẫu) thì tốn kém và dao động lạ.
- Lớp lệch thì dùng bản **stratified**. Nhiều dòng một người thì **theo nhóm**. Chuỗi thời gian thì train luôn đứng trước val.

**Hyperparameter** là thứ bạn chọn, không phải thứ mô hình học: learning rate, độ sâu cây, mức phạt. Cách chọn: với mỗi cấu hình, tính điểm cross-validation, lấy cấu hình tốt nhất.

**Lưới hay ngẫu nhiên?** Thường chỉ một hai hyperparameter thật sự quan trọng. Lưới 3 × 3 chỉ thử 3 giá trị của cái quan trọng. Chín điểm ngẫu nhiên thử được 9 giá trị khác nhau của nó.

**Nested CV**: điểm của cấu hình thắng cuộc luôn hơi cao vì đã được chọn. Muốn ước lượng thật thì phải giữ một tập test riêng, hoặc lồng thêm một vòng CV bên ngoài.

:::hoi vi-sao tay
Learning rate nên thử những giá trị nào?
- [ ] 0,01 0,02 0,03 0,04 0,05 :: Quá sát nhau, khoảng quan trọng có thể ở 0,0003.
- [x] 0,0001 0,001 0,01 0,1 :: Thử trên thang log vì điều quan trọng là gấp mấy lần, không phải cộng bao nhiêu.
- [ ] 1 2 3 4 5 :: Gần như chắc chắn nổ hết.
:::

# 4. Từng lượt một
> Ô sáng là phần đang làm đề thi.

:::thuat khoa=k-phan
## K-fold
goi: cv(y, K)
nhap: y = [3, 5, 4, 8, 6, 7, 5, 9, 4, 6] :: Nhãn của từng mẫu
nhap: K = 5 :: Số phần
mau: Ba phần, không chia hết | K=3
mau: Bỏ ra từng mẫu | y=[3, 5, 4, 8, 6] | K=5
kiem: 2 <= K <= len(y) <= 12 :: Tối đa 12 mẫu, số phần từ 2 tới số mẫu.
ve: day y | vung=(lo, hi - 1) if hi else None | ten=Vùng sáng là val, phần còn lại là train
ve: cot diem | ten=Sai số của từng lượt
bien: tb_train, TB, LECH
---
#%%
def cv(y, K):
    n, diem, lo, hi, tb_train, TB, LECH = len(y), [], 0, 0, None, None, None
    for k in range(K):  #= Lần lượt từng phần làm val
        co = n // K + (k < n % K)
        lo, hi = hi, hi + co  #= Lấy đoạn thứ k ra ngoài  #: Lượt {k + 1}: mẫu {lo} tới {hi - 1} làm val, {n - co} mẫu còn lại để train.
        train = y[:lo] + y[hi:]
        tb_train = round(sum(train) / len(train), 2)  #= Train trên phần còn lại (ở đây chỉ học trung bình)
        diem.append(round(sum(abs(v - tb_train) for v in y[lo:hi]) / co, 2))  #= Đo trên phần val  #: Mô hình đoán {tb_train} cho mọi mẫu, sai trung bình {diem[-1]}.
    lo = hi = 0
    TB = round(sum(diem) / K, 2)
    LECH = round((sum((d - TB) ** 2 for d in diem) / K) ** 0.5, 2)  #= Lấy trung bình và độ lệch của các lượt  #: Báo cáo: {TB} ± {LECH}. Độ lệch lớn nghĩa là một lần chia thì không tin được.
    return TB
:::

# 5. Tự code: K-fold cho mọi mô hình
> Bất kỳ thứ gì có `fit` và `predict` đều dùng được.

:::code k-phan
:::

# 6. Trong AI: chọn mức phạt cho đàng hoàng
> Pipeline giữ cho mọi bước học nằm trong từng lượt.

:::chay chon_cau_hinh.py
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
X, y = load_breast_cancer(return_X_y=True)
Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)  #: Cất tập test đi, chỉ mở ở dòng cuối cùng.
ong = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))  #: Chuẩn hóa nằm trong ống, nên mỗi lượt chỉ học trung bình từ phần train của lượt đó.
luoi = {"logisticregression__C": [0.001, 0.01, 0.1, 1, 10, 100]}  #: `C` nhỏ là phạt mạnh. Tên bước, hai dấu gạch dưới, rồi tên tham số.
tim = GridSearchCV(ong, luoi, cv=5).fit(Xa, ya)  #: Thử 6 giá trị, mỗi giá trị 5 lượt, tổng cộng 30 lần train.
kq = tim.cv_results_
for C, m, s in zip(kq["param_logisticregression__C"], kq["mean_test_score"], kq["std_test_score"]):
    dau = "   ←" if C == tim.best_params_["logisticregression__C"] else ""
    print(f"C={C:<7} {m:.3f} ± {s:.3f}{dau}")
print(f"điểm CV của cấu hình thắng: {tim.best_score_:.3f} | điểm test, mở một lần: {tim.score(Xb, yb):.3f}")  #: Sau khi chọn xong, `GridSearchCV` tự train lại cấu hình tốt nhất trên toàn bộ phần train.
:::

Các cấu hình đứng đầu chênh nhau ít hơn độ lệch chuẩn. Khi đó hãy chọn cái **đơn giản hơn**, tức là phạt mạnh hơn.

# 7. Lỗi hay gặp
> Hai lần tự lừa mình.

:::hoi loi-1 tay
Dữ liệu xếp sẵn theo lớp: 50 mẫu lớp A rồi 50 mẫu lớp B. K-fold với K = 2, không xáo. Điểm thế nào?
- [x] Rất tệ, gần 0% :: Lượt nào cũng train toàn lớp này rồi thi toàn lớp kia. Luôn xáo, hoặc dùng stratified.
- [ ] Bình thường :: Hai nửa không hề giống nhau.
- [ ] Rất cao :: Train chỉ thấy một lớp thì không thể đoán lớp còn lại.
:::

:::hoi loi-2 tay
Thử 500 cấu hình trên 100 mẫu, lấy cái có điểm CV cao nhất là 91% và báo cáo 91%. Vấn đề?
- [ ] Không có, CV chia dữ liệu nhiều lần nên điểm của nó luôn đáng tin :: Đáng tin cho **một** cấu hình định trước.
- [x] Con số cao nhất trong 500 con số dao động thì luôn đẹp hơn sự thật :: Cần tập test chưa đụng tới, hoặc nested CV.
- [ ] Phải thử 5 000 cấu hình :: Càng thử nhiều càng lạc quan hơn.
:::

# 8. Bài tập
> Bài thứ hai là cách tìm rẻ hơn lưới rất nhiều.

:::baitap stratified-k tim-ngau-nhien tv-cv-nhom tien-dan
:::

# 9. Kiểm tra
> Nhớ nhóm học năm người.

:::giaithich giai-thich
Cross-validation là gì, và hơn chia một lần ở chỗ nào?
- Chia dữ liệu thành K phần, lần lượt mỗi phần làm val, các phần khác để train.
- Mỗi mẫu được dùng để đo đúng một lần nên tận dụng hết dữ liệu.
- Có K con số nên biết cả trung bình lẫn mức dao động.
- Mọi bước học từ dữ liệu phải làm lại trong từng lượt để không rò rỉ.
:::

:::hoi kt-1 tay
K = 5, thử 6 cấu hình. Train tất cả bao nhiêu lần (kể cả lần train cuối trên toàn bộ train)?
- [ ] 11 :: Phải nhân chứ không cộng.
- [x] 31 :: 5 × 6 = 30, cộng 1 lần train lại cấu hình thắng trên toàn bộ dữ liệu train.
- [ ] 6 :: Mỗi cấu hình phải train 5 lần.
:::
