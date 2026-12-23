---
title: Precision, recall, F1, ROC-AUC
phase: 5
order: 7
summary: Đúng 99% mà vẫn vô dụng. Bốn ô của confusion matrix và cách chọn ngưỡng theo hậu quả.
pattern: nhìn riêng từng kiểu sai
needs: [logistic-regression, xac-suat]
mainTask: roc-auc
lab:
  id: roc-auc
  title: Kéo ngưỡng, vẽ đường ROC
  text: Hạ ngưỡng dần, mỗi mẫu làm đường đi lên hoặc sang phải.
videos:
  - "Kdsp6soqA7o | Machine Learning Fundamentals, The Confusion Matrix | StatQuest with Josh Starmer | Cả video | Bốn ô và cách đọc nhanh. | Đường chéo chính cho biết điều gì?"
  - "4jRBRDbJemM | ROC and AUC, Clearly Explained! | StatQuest with Josh Starmer | Cả video | Từng ngưỡng cho một điểm trên đường ROC. | AUC = 0,5 nghĩa là gì?"
sources:
  - "scikit-learn, Classification metrics | https://scikit-learn.org/stable/modules/model_evaluation.html | Định nghĩa, cách lấy trung bình macro và micro"
  - "The Precision-Recall Plot Is More Informative than the ROC Plot | https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118432 | Vì sao lớp hiếm nên dùng đường precision-recall"
---

# 1. Đúng 99,9%
> Hệ thống bắt gian lận thẻ, 1 trong 1 000 giao dịch là gian lận.

:::hoi doan-1 tay
`def gian_lan(gd): return False`. Hàm này đúng bao nhiêu phần trăm?
- [ ] 0% :: Nó đúng với mọi giao dịch bình thường.
- [x] 99,9% :: Và không bắt được vụ nào. Lớp càng lệch thì độ chính xác càng vô nghĩa.
- [ ] 50% :: Hai lớp không đều nhau.
:::

:::hoi nhac-1 tay
Nhắc bài Bayes. "Trong số người dương tính, bao nhiêu người bệnh thật" là xác suất nào?
- [x] P(bệnh | dương tính) :: Hôm nay nó có tên là **precision**.
- [ ] P(dương tính | bệnh) :: Cái đó tên là **recall**.
- [ ] P(bệnh) :: Đó là tỉ lệ bệnh chung.
:::

# 2. Người gác cổng
> Dễ tính thì lọt kẻ trộm. Khó tính thì chặn nhầm khách.

- **Recall**: trong số kẻ trộm, chặn được bao nhiêu phần. Dễ đạt 100%: chặn tất cả mọi người.
- **Precision**: trong số người bị chặn, bao nhiêu là trộm thật. Dễ đạt 100%: chỉ chặn đúng một kẻ đeo mặt nạ.

Mỗi cái một mình đều gian được. Phải nhìn cả đôi, và kéo **ngưỡng** để đổi cái này lấy cái kia.

# 3. Bốn ô
> Mọi thước đo phân lớp chỉ là các cách chia bốn con số này.

## Tính tay một lần

100 email, trong đó 10 thư rác. Bộ lọc báo rác 12 cái, đúng 8 cái. Xếp vào bốn ô:

| | Đoán có rác | Đoán không |
|---|---|---|
| **Thật là rác** | TP = 8, bắt đúng | FN = 2, bỏ sót |
| **Thật không** | FP = 4, báo nhầm | TN = 86, đúng là không |

- **Precision**: trong 12 cái đã báo, đúng 8. Ra 8/12 ≈ **0,67**.
- **Recall**: trong 10 thư rác thật, bắt được 8. Ra 8/10 = **0,8**.
- **Độ chính xác** (*accuracy*): (8 + 86)/100 = 94%. Nghe hay, nhưng một bộ lọc **không bao giờ báo gì** cũng được 90%. Lớp càng hiếm thì accuracy càng vô nghĩa.

**Mẹo nhớ:** precision có chữ P như **P**hán (trong những cái mình đã phán). Recall là **gọi lại** (gọi về được bao nhiêu trong những cái cần gọi).

## Công thức

$$
\text{precision} = \frac{TP}{TP + FP} \qquad \text{recall} = \frac{TP}{TP + FN} \qquad F_1 = \frac{2 \cdot P \cdot R}{P + R}
$$

Chữ đầu T là đoán đúng, F là đoán sai. Chữ sau P là máy báo "có", N là máy báo "không".

$F_1$ gộp precision ($P$) và recall ($R$) thành một số. Với bộ lọc ở trên: $2 \times 0{,}67 \times 0{,}8 / 1{,}47 \approx 0{,}73$. $F_1$ là trung bình điều hòa: một cái thấp là kéo cả hai xuống. $P = 1, R = 0{,}01$ thì $F_1$ chỉ khoảng 0,02, trong khi trung bình cộng là 0,5.

**ROC**: hạ ngưỡng từ 1 về 0, vẽ tỉ lệ bắt đúng $\frac{TP}{TP+FN}$ theo tỉ lệ báo nhầm $\frac{FP}{FP+TN}$. **AUC** là diện tích bên dưới, và có một nghĩa rất đẹp:

> AUC là xác suất một mẫu có được chấm điểm cao hơn một mẫu không, khi bốc ngẫu nhiên mỗi loại một mẫu.

Lớp rất hiếm thì ROC nhìn đẹp giả tạo, hãy xem đường **precision-recall**.

:::hoi vi-sao tay
Sàng lọc ung thư bước đầu, ai dương tính sẽ được khám kỹ lại. Ưu tiên cái nào?
- [x] Recall :: Bỏ sót thì mất mạng, báo nhầm thì chỉ tốn thêm một lần khám.
- [ ] Precision :: Hợp hơn cho việc chặn email: đưa nhầm thư quan trọng vào thư rác thì rất đau.
- [ ] Độ chính xác :: Bệnh hiếm thì con số này vô nghĩa.
:::

## Chọn cái nào quan trọng hơn

Hãy hỏi: *sai kiểu nào đau hơn?* Lọc ung thư: bỏ sót đau hơn, cần recall. Chặn tài khoản khách hàng: chặn nhầm đau hơn, cần precision.

# 4. Hạ ngưỡng từng chút
> Gặp mẫu "có" thì đi lên. Gặp mẫu "không" thì sang phải.

:::thuat khoa=roc-auc
## Vẽ ROC
goi: roc(diem, y)
nhap: diem = [0.9, 0.8, 0.7, 0.6, 0.4, 0.3, 0.2] :: Điểm mô hình chấm, cao xuống thấp
nhap: y = [1, 1, 0, 1, 0, 1, 0] :: Đáp án thật
mau: Hoàn hảo | y=[1, 1, 1, 0, 0, 0, 0]
mau: Ngược hoàn toàn | y=[0, 0, 0, 0, 1, 1, 1]
mau: Lớp hiếm | y=[0, 1, 0, 0, 0, 0, 0]
kiem: 2 <= len(diem) == len(y) <= 14 and set(y) == {0, 1} and list(diem) == sorted(diem, reverse=True) and len(set(diem)) == len(diem) :: Hai dãy dài bằng nhau, điểm giảm dần và khác nhau, có đủ cả hai lớp.
ve: day y | tro=i | vung=(0, i) if i is not None else None | ten=Vùng sáng: đang bị báo là "có"
ve: duong {"ROC": len_} | x=sang_phai | ten=Tỉ lệ bắt đúng theo tỉ lệ báo nhầm
ve: bang [[TP, P - TP], [FP, N - FP]] | hang=["thật có", "thật không"] | cot=["báo có", "báo không"]
bien: precision, recall, AUC
---
#%%
def roc(diem, y):
    P, N = sum(y), len(y) - sum(y)
    TP, FP, AUC, i, precision, recall = 0, 0, 0, None, None, 0
    len_, sang_phai = [0], [0]
    for i in range(len(y)):  #= Hạ ngưỡng xuống dưới từng mẫu
        if y[i]:  #= Mẫu "có" thì đi lên
            TP += 1
        else:  #= Mẫu "không" thì sang phải, cộng thêm diện tích cột vừa đi qua
            FP += 1
            AUC = round(AUC + TP / P / N, 4)
        precision, recall = round(TP / (TP + FP), 2), round(TP / P, 2)
        len_.append(round(TP / P, 3))
        sang_phai.append(round(FP / N, 3))  #: Ngưỡng {diem[i]}: mẫu này {"có, đi lên" if y[i] else "không, sang phải"}. Precision {precision}, recall {recall}.
    i = None
    return AUC  #: AUC = {AUC}. Bốc một mẫu có và một mẫu không, {AUC:.0%} khả năng mẫu có được điểm cao hơn.
:::

# 5. Tự code: ROC-AUC
> Có điểm trùng nhau mới là chỗ khó.

:::code roc-auc
:::

# 6. Trong AI: chọn ngưỡng theo yêu cầu
> "Recall phải từ 90%, còn lại precision càng cao càng tốt."

:::chay chon_nguong.py
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, precision_recall_curve, roc_auc_score
from sklearn.model_selection import train_test_split
r = np.random.default_rng(0)
n = 20_000
y = r.random(n) < 0.02  #: Lớp hiếm: chỉ 2% là "có", như gian lận thẻ.
X = r.normal(size=(n, 5)) + y[:, None] * [1.5, 1.0, 0.8, 0, 0]  #: Người thuộc lớp "có" bị đẩy lệch ở 3 cột đầu, hai cột sau vô dụng.
Xa, Xb, ya, yb = train_test_split(X, y, stratify=y, random_state=0)
p = LogisticRegression().fit(Xa, ya).predict_proba(Xb)[:, 1]  #: Lấy **xác suất**, chưa vội quyết định.
print(f"đúng {((p > 0.5) == yb).mean():.1%} (luôn đoán không: {1 - yb.mean():.1%})")  #: Accuracy gần như không hơn gì việc luôn đoán "không".
print(f"ROC-AUC {roc_auc_score(yb, p):.3f}, nhưng PR-AUC chỉ {average_precision_score(yb, p):.3f}")
P, R, T = precision_recall_curve(yb, p)  #: Precision và recall ở **mọi** ngưỡng có thể.
i = np.flatnonzero(R[:-1] >= 0.9)[-1]  #: Trong các ngưỡng còn giữ recall từ 90%, lấy ngưỡng cao nhất, vì precision thường tăng theo ngưỡng.
print(f"ngưỡng {T[i]:.3f}: recall {R[i]:.0%}, precision {P[i]:.0%}. Cứ {1 / P[i]:.0f} lần báo thì có 1 lần đúng")  #: Dịch ra ngôn ngữ của người trực ca. Câu này có ích hơn mọi con số AUC.
:::

ROC-AUC trên 0,9 nghe rất hay, nhưng muốn bắt 90% vụ thì phần lớn báo động là nhầm. Với lớp hiếm, hãy luôn dịch ra câu cuối cùng này.

# 7. Lỗi hay gặp
> Trung bình kiểu nào?

:::hoi loi-1 tay
Bài toán 3 lớp, lớp C rất hiếm và mô hình không đoán trúng lần nào. F1 kiểu micro là 0,95. Báo cáo sao cho thật?
- [ ] 0,95 là đủ :: Micro tính gộp mọi mẫu nên lớp đông lấn át.
- [x] Báo thêm F1 macro và F1 của từng lớp :: Macro lấy trung bình đều các lớp nên lớp C kéo điểm xuống rõ rệt. Người đọc thấy ngay có một lớp đang bằng 0.
- [ ] Bỏ lớp C ra khỏi báo cáo :: Đó là giấu lỗi.
:::

:::hoi loi-2
Không có dự đoán "có" nào. In ra gì?
```
TP, FP = 0, 0
try:
    print(TP / (TP + FP))
except ZeroDivisionError:
    print("lỗi chia 0")
```
- [ ] 0.0 :: 0 chia 0 trong Python là lỗi.
- [x] lỗi chia 0 :: Precision không xác định khi chưa báo lần nào. scikit-learn quy ước là 0 kèm một cảnh báo. Hàm của bạn phải chọn rõ một cách.
- [ ] 1.0 :: Có thể lập luận "chưa sai lần nào", nhưng máy không tự làm vậy.
:::

# 8. Bài tập
> Bài đầu là công thức, hai bài sau là quyết định.

:::baitap bon-o f1-nhieu-lop tv-bao-cao nguong-dat-recall
:::

# 9. Kiểm tra
> Dùng người gác cổng để giải thích.

:::giaithich giai-thich
Precision và recall khác nhau thế nào? Vì sao tăng cái này thường làm giảm cái kia?
- Recall: trong những cái thật sự có, bắt được bao nhiêu.
- Precision: trong những cái đã báo, đúng bao nhiêu.
- Hạ ngưỡng thì báo nhiều hơn, bắt được thêm nhưng cũng báo nhầm thêm.
- Chọn ngưỡng theo cái giá của bỏ sót so với báo nhầm.
:::

:::hoi kt-1 tay
TP = 30, FP = 10, FN = 20. Precision và recall?
- [x] 0,75 và 0,6 :: 30/40 và 30/50.
- [ ] 0,6 và 0,75 :: Đổi chỗ rồi. Mẫu số của precision là số lần đã báo.
- [ ] 0,5 và 0,5 :: Tính lại từng mẫu số.
:::
