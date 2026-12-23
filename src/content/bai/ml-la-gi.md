---
title: Machine Learning là gì
phase: 5
order: 1
summary: Thay vì viết luật, ta cho máy xem ví dụ rồi để nó tự tìm luật. Tự viết một máy học nhỏ nhất có thể.
pattern: chọn dạng hàm, đo sai, tìm tham số ít sai nhất
needs: [numpy-co-ban, gradient-descent]
mainTask: may-hoc-mot-nguong
lab:
  id: may-hoc
  title: Máy học nhỏ nhất
  text: Máy thử từng ngưỡng, đếm số lần sai rồi giữ ngưỡng tốt nhất.
videos:
  - "Gv9_4yMHFhI | A Gentle Introduction to Machine Learning | StatQuest with Josh Starmer | Cả video | Vì sao phải đo trên dữ liệu chưa thấy, kể bằng ví dụ rất nhẹ nhàng. | Đường cong khớp hết mọi điểm vì sao lại dự đoán kém hơn?"
sources:
  - "scikit-learn, Getting Started | https://scikit-learn.org/stable/getting_started.html | Khung fit và predict dùng cho mọi mô hình"
  - "An Introduction to Statistical Learning | https://www.statlearning.com/ | Chương 1 và 2, sách miễn phí có bản Python"
---

# 1. Viết luật hay cho ví dụ
> Bạn cần một chương trình nhận ra thư rác.

:::hoi doan-1 tay
Viết `if "trúng thưởng" in thu` và 200 luật tương tự. Sau một tháng điều gì xảy ra?
- [ ] Chạy tốt mãi, vì 200 luật là đủ cho mọi kiểu thư rác :: Người gửi thư rác đọc được phản ứng và đổi cách viết.
- [x] Phải thêm luật liên tục, các luật chồng chéo và mâu thuẫn nhau :: Vấn đề không phải là thiếu luật. Vấn đề là **người** phải ngồi tìm luật. Machine learning giao việc tìm luật cho máy.
- [ ] Chương trình chạy chậm dần :: Có thể, nhưng đó không phải chuyện chính.
:::

:::hoi nhac-1 tay
Nhắc bài Gradient descent. Train một mô hình tuyến tính là làm gì?
- [x] Tìm bộ trọng số làm loss nhỏ nhất :: Hôm nay là đúng ý đó, nhưng đơn giản tới mức thử hết mọi khả năng cũng được.
- [ ] Viết thêm luật vào chương trình :: Không có luật nào do người viết.
- [ ] Sắp xếp dữ liệu :: Đó là một bước chuẩn bị, không phải học.
:::

# 2. Dạy trẻ con nhận ra con mèo
> Không ai định nghĩa con mèo bằng luật.

Bạn chỉ vào từng con: "mèo", "không phải mèo". Đứa trẻ tự nhận ra điều chung. Gặp con mèo **chưa từng thấy**, nó vẫn gọi đúng.

Chữ quan trọng là *chưa từng thấy*. Thuộc lòng ảnh cũ thì chỉ là trí nhớ. Học là đoán đúng cái mới.

# 3. Ba thứ làm nên một máy học
> Mọi thuật toán trong phase này khác nhau ở ba lựa chọn dưới đây.

1. **Dạng hàm** $\hat y = f_\theta(x)$: đường thẳng, cái cây, mạng neural.
2. **Thước đo sai** $L$: MSE, cross-entropy, số lần đoán sai.
3. **Cách tìm** $\theta$: thử hết, công thức, gradient descent.

Vài từ sẽ gặp hoài:

- **Feature** (đặc trưng) là thứ đưa vào, **label** (nhãn) là đáp án.
- **Training** là lúc tìm $\theta$. **Inference** là lúc dùng $\theta$ đã tìm để đoán cái mới.
- **Supervised**: có nhãn (thư rác, giá nhà). **Unsupervised**: không nhãn, tìm cấu trúc (gom khách hàng thành nhóm). **Reinforcement**: học từ thưởng phạt khi hành động (chơi cờ, RLHF).
- Nhãn là số thì gọi là **regression**, nhãn là loại thì gọi là **classification**.

:::hoi vi-sao tay
Bài toán nào **không** nên dùng machine learning?
- [ ] Nhận ra chữ viết tay :: Không ai viết nổi luật cho việc này. Rất hợp với ML.
- [x] Tính thuế theo bảng thuế có sẵn :: Luật đã rõ ràng và phải đúng 100%. Viết code thường vừa rẻ vừa chắc.
- [ ] Đoán khách hàng nào sắp bỏ đi :: Có nhiều dữ liệu cũ và không ai biết luật. Hợp với ML.
:::

## Khác lập trình thường ở chỗ nào

| | Lập trình thường | Machine learning |
|---|---|---|
| Bạn đưa vào | Dữ liệu và **luật** | Dữ liệu và **đáp án** |
| Máy đưa ra | Đáp án | **Luật** |
| Sai thì sửa gì | Sửa luật | Thêm dữ liệu, đổi dạng hàm, đổi cách train |
| Dùng khi | Luật viết ra được | Không ai viết nổi luật |

Tính thuế thì viết luật. Nhận ra khuôn mặt thì không ai viết nổi luật, nhưng ai cũng đưa ra được nghìn ví dụ.

## Quy trình của mọi dự án

1. **Gom dữ liệu** thành một bảng: mỗi dòng một ví dụ, mỗi cột một đặc trưng. Bảng đặc trưng gọi là $X$, cột đáp án gọi là $y$.
2. **Giấu đi một phần**, thường 20 tới 30%. Phần này không ai được đụng vào.
3. **Train** trên phần còn lại: máy tìm $\theta$ làm loss nhỏ nhất.
4. **Đo** trên phần đã giấu. Đây là lần đầu tiên máy gặp chúng, nên con số này mới nói lên khả năng thật.

$\theta$ (đọc là "theta") chỉ là tên chung cho mọi con số mà máy phải tìm: trọng số, ngưỡng, độ lệch. Dấu mũ trong $\hat y$ nghĩa là "do máy đoán", để phân biệt với $y$ là đáp án thật.

# 4. Máy tìm ngưỡng
> Một đặc trưng, hai lớp. Máy phải tự tìm ra con số để chia.

:::thuat khoa=may-hoc-mot-nguong
## Học một ngưỡng
goi: hoc(x, y)
nhap: x = [2, 3, 5, 6, 8, 9] :: Số dấu chấm than trong thư
nhap: y = [0, 0, 0, 1, 1, 1] :: 1 là thư rác
mau: Có một thư khó | x=[1, 2, 4, 5, 6, 7, 9] | y=[0, 0, 1, 0, 1, 1, 1]
mau: Không liên quan gì | x=[1, 2, 3, 4, 5, 6] | y=[1, 0, 1, 0, 1, 0]
kiem: 2 <= len(x) == len(y) <= 10 and set(y) <= {0, 1} and len(set(x)) == len(x) :: 2 tới 10 thư, x không trùng, nhãn chỉ có 0 hoặc 1.
ve: day x | sang=[k for k in range(len(x)) if du_doan and du_doan[k] != y[k]] | ten=Đặc trưng của từng thư, ô cam là đang đoán sai
ve: day y | ten=Nhãn thật
ve: tu sai | sang=t | ten=Số lần sai của từng ngưỡng
bien: t, tot, it_sai
---
#%%
def hoc(x, y):
    sai, du_doan, t, tot, it_sai = {}, None, None, None, len(y) + 1
    for t in sorted(x):  #= Thử từng ngưỡng
        du_doan = [1 if v >= t else 0 for v in x]  #= Đoán: từ ngưỡng trở lên là thư rác
        sai[t] = sum(a != b for a, b in zip(du_doan, y))  #= Đếm số lần sai  #: Ngưỡng {t}: đoán {du_doan}, sai {sai[t]} thư.
        if sai[t] < it_sai:  #= Ít sai hơn thì giữ lại
            tot, it_sai = t, sai[t]  #: Ít sai nhất tới giờ, giữ ngưỡng {t}.
    t, du_doan = tot, [1 if v >= tot else 0 for v in x]  #: Học xong: thư có từ {tot} dấu chấm than là thư rác, sai {it_sai} trên {len(y)}.
    return tot
:::

Dạng hàm: một ngưỡng. Thước đo: số lần sai. Cách tìm: thử hết. Đủ cả ba, vậy là một máy học thật sự, tên là **decision stump**. Ghép vài trăm cái lại thì thành gradient boosting, vẫn đang thắng nhiều cuộc thi.

# 5. Tự code: máy học của bạn
> Theo khung `fit` và `predict` mà cả thế giới dùng.

:::code may-hoc-mot-nguong
:::

# 6. Trong AI: cùng một khung cho mọi mô hình
> Đổi một dòng là đổi thuật toán.

:::chay fit_predict.py
from sklearn.datasets import load_breast_cancer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
X, y = load_breast_cancer(return_X_y=True)  #: Bảng có sẵn: 569 ca khối u, mỗi ca 30 chỉ số. `y` là lành hay ác.
Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)  #: Giấu đi 30%. `stratify=y` giữ tỉ lệ lành, ác như nhau ở hai phần. `random_state` cố định cách xáo để lần sau ra kết quả giống.
cac_model = [  #: Ba model, từ ngây thơ tới khá hơn.
    ("luôn đoán lớp đông nhất", DummyClassifier()),
    ("một ngưỡng", DecisionTreeClassifier(max_depth=1)),
    ("logistic regression", make_pipeline(StandardScaler(), LogisticRegression())),  #: `make_pipeline` nối hai bước: chuẩn hóa rồi mới tới model. Hai bước đi liền nên không quên được.
]
for ten, m in cac_model:
    m.fit(Xa, ya)  #: Bước **train**. Mọi model của scikit-learn đều có `fit`.
    print(f"{ten:24} đúng trên dữ liệu mới: {m.score(Xb, yb):.1%}")  #: `score` đoán trên phần đã giấu rồi đếm tỉ lệ đúng.
:::

Chỉ **một ngưỡng** đã hơn 85%. Luôn thử thứ đơn giản nhất trước, để biết mô hình phức tạp có đáng công không.

# 7. Lỗi hay gặp
> Học thuộc không phải là học.

:::hoi loi-1
Một "máy học" chỉ nhớ dữ liệu. In ra gì?
```
nho = {(1, 2): "mèo", (5, 1): "chó"}
hoc_thuoc = lambda x: nho.get(x, "không biết")
print(hoc_thuoc((1, 2)), hoc_thuoc((1, 3)))
```
- [ ] mèo mèo :: Nó không có khái niệm "gần giống".
- [x] mèo không biết :: 100% đúng trên dữ liệu cũ, vô dụng với dữ liệu mới. Vì vậy điểm trên dữ liệu train không nói lên điều gì.
- [ ] mèo chó :: Không có quy tắc nào dẫn tới chó.
:::

:::hoi loi-2 tay
Mô hình đoán bệnh phổi từ ảnh X-quang đúng 98%, đem sang bệnh viện khác còn 60%. Hóa ra ảnh ca bệnh đều chụp bằng máy có chữ "PORTABLE" ở góc. Máy đã học gì?
- [ ] Học bệnh phổi, chỉ là máy chụp khác nhau :: Nếu học đúng bệnh thì không tụt xuống 60%.
- [x] Học đọc chữ ở góc ảnh :: Máy tìm con đường **ngắn nhất** để ít sai, không quan tâm con đường đó có nghĩa hay không. Phải soi xem nó dựa vào đâu.
- [ ] Không học được gì :: Nó học rất tốt, nhưng học nhầm thứ.
:::

# 8. Bài tập
> Bài đầu là thứ phải làm trước mọi mô hình.

:::baitap mo-hinh-ngo-ngan loai-bai-toan nguong-theo-chi-phi
:::

# 9. Kiểm tra
> Kể tên ba thứ làm nên một máy học.

:::giaithich giai-thich
Viết luật bằng tay và machine learning khác nhau thế nào? Khi nào dùng cái nào?
- Viết luật: người nghĩ ra luật, máy làm theo.
- Machine learning: người đưa ví dụ và cách đo sai, máy tìm luật.
- Luật rõ ràng, cần đúng tuyệt đối thì viết code thường.
- Không viết nổi luật nhưng có nhiều ví dụ thì dùng machine learning, và phải đo trên dữ liệu mới.
:::

:::hoi kt-1 tay
Đoán ngày mai mưa bao nhiêu milimét là bài toán gì?
- [x] Regression :: Đáp án là một con số liên tục.
- [ ] Classification :: Chỉ khi hỏi "có mưa hay không".
- [ ] Unsupervised :: Ta có đáp án của những ngày đã qua.
:::
