---
title: Đo mô hình hồi quy và baseline
phase: 5
order: 5
summary: MAE, RMSE, R², MAPE nói những chuyện khác nhau. Không có baseline thì con số nào cũng vô nghĩa.
pattern: chọn thước đo theo hậu quả của sai số
needs: [linear-regression]
mainTask: thuoc-do-hoi-quy
lab:
  id: do-hoi-quy
  title: Sai số của từng điểm
  text: Cùng một dãy dự đoán, xem MAE và RMSE phản ứng khác nhau với một lần sai lớn.
videos:
  - "2AQKmw14mHM | R-squared, Clearly Explained!!! | StatQuest with Josh Starmer | Cả video | R² là phần dao động mà mô hình giải thích được so với đường trung bình. | R² có thể âm không?"
sources:
  - "scikit-learn, Regression metrics | https://scikit-learn.org/stable/modules/model_evaluation.html | Định nghĩa từng thước đo"
  - "DummyRegressor | https://scikit-learn.org/stable/modules/generated/sklearn.dummy.DummyRegressor.html | Baseline có sẵn trong scikit-learn"
---

# 1. Sai 5 độ
> Mô hình dự báo nhiệt độ sai trung bình 2 độ.

:::hoi doan-1 tay
Con số "2 độ" tốt hay xấu?
- [ ] Tốt, vì chỉ sai 2 độ thì chẳng ai cảm thấy khác biệt gì :: Ít so với cái gì?
- [x] Chưa biết, phải so với một cách đoán đơn giản :: Đoán "mai giống hôm nay" cũng chỉ sai khoảng 2 độ ở nhiều nơi. Nếu vậy mô hình của bạn không thêm được gì.
- [ ] Xấu, phải sai 0 độ :: Thời tiết luôn có phần không đoán được.
:::

:::hoi nhac-1 tay
Nhắc bài Linear regression. Phần dư là gì?
- [x] Giá trị thật trừ giá trị đoán, cho từng điểm :: Mọi thước đo hôm nay chỉ là các cách tóm tắt dãy phần dư thành một con số.
- [ ] Phần dữ liệu không dùng để train :: Đó là tập test.
- [ ] Trọng số nhỏ :: Không liên quan.
:::

# 2. Đi làm muộn
> Ngày nào cũng muộn 10 phút, hay 9 ngày đúng giờ rồi một ngày muộn 100 phút?

Trung bình đều là 10 phút. Sếp sẽ phản ứng rất khác nhau.

Nếu mười lần 10 phút tệ bằng một lần 100 phút, dùng **MAE**. Nếu một lần 100 phút là thảm họa, dùng **RMSE**, vì bình phương làm sai số lớn nổi bật lên. Chọn thước đo là chọn **điều gì làm bạn đau**.

# 3. Bốn thước đo
> Gọi $e_i = y_i - \hat y_i$.

## Tính tay một lần

Thật: 10, 20, 30, 40. Đoán: 12, 18, 30, 50. Lấy thật trừ đoán, được các sai số $e$: −2, 2, 0, −10.

- **MAE**, lệch trung bình khi bỏ dấu: (2 + 2 + 0 + 10)/4 = **3,5**
- **RMSE**, bình phương lên, lấy trung bình, rồi khai căn: $\sqrt{(4 + 4 + 0 + 100)/4} = \sqrt{27} \approx$ **5,2**
- **$R^2$**, đã giải thích được bao nhiêu phần so với việc luôn đoán trung bình. Trung bình thật là 25, tổng bình phương quanh nó là 225 + 25 + 25 + 225 = 500. Mô hình còn sai 108. Vậy $R^2 = 1 - 108/500 =$ **0,784**

RMSE lớn hơn MAE khá nhiều, báo hiệu có một lần sai to hẳn. Đúng là lần cuối, lệch 10.

## Công thức

$$
\text{MAE} = \frac{1}{n}\sum |e_i| \qquad \text{RMSE} = \sqrt{\frac{1}{n}\sum e_i^2}
$$

$$
\text{MAPE} = \frac{1}{n}\sum \left|\frac{e_i}{y_i}\right| \qquad R^2 = 1 - \frac{\sum e_i^2}{\sum (y_i - \bar y)^2}
$$

$y_i$ là giá trị thật thứ $i$, $\hat y_i$ (đọc là "y mũ") là giá trị đoán, $\bar y$ là trung bình các giá trị thật, $n$ là số mẫu.

- MAE và RMSE cùng đơn vị với nhãn. RMSE luôn lớn hơn hoặc bằng MAE, hai số càng xa nhau thì càng có những lần sai rất lớn.
- MAPE là phần trăm, dễ kể cho người khác nghe, nhưng nổ tung khi $y$ gần 0 và thiên vị mô hình đoán thấp.
- $R^2$ so với cách đoán ngây thơ nhất là luôn đoán trung bình. Bằng 1 là hoàn hảo, bằng 0 là ngang đoán trung bình, **âm** là còn tệ hơn đoán trung bình.

**Baseline** nên có, theo thứ tự: luôn đoán trung bình (hoặc trung vị), giống lần trước (với chuỗi thời gian), một luật đơn giản của người trong nghề, rồi mới tới linear regression.

:::hoi vi-sao tay
Muốn một con số đoán làm MAE nhỏ nhất thì chọn gì? RMSE nhỏ nhất thì chọn gì?
- [ ] Cả hai đều chọn trung bình, vì đó là điểm giữa :: Chỉ đúng với RMSE.
- [x] MAE: trung vị. RMSE: trung bình :: Vì vậy mô hình train bằng MAE đoán "ngôi nhà điển hình", train bằng MSE đoán "giá trung bình". Với dữ liệu đuôi dài hai cái cách nhau rất xa.
- [ ] Đều là trung vị :: Bình phương phạt điểm xa nên bị kéo về trung bình.
:::

**Lệch trung bình** (*bias*) là trung bình của $e$ có giữ dấu. Ở ví dụ trên: (−2 + 2 + 0 − 10)/4 = −2,5. Khác 0 nhiều nghĩa là model **luôn** đoán cao hoặc luôn đoán thấp. MAE và RMSE không cho thấy điều này, nên hãy in thêm nó.

# 4. Một lần sai lớn
> Nhìn hai con số tách nhau ra ở điểm cuối.

:::thuat khoa=thuoc-do-hoi-quy
## Cộng dồn sai số
goi: do(that, du_doan)
nhap: that = [10, 12, 9, 14, 11, 30] :: Giá trị thật
nhap: du_doan = [11, 11, 10, 13, 12, 14] :: Mô hình đoán
mau: Sai đều đều | that=[10, 12, 9, 14, 11] | du_doan=[12, 10, 11, 12, 13]
mau: Tệ hơn đoán trung bình | that=[1, 2, 3, 4] | du_doan=[4, 3, 2, 1]
kiem: 2 <= len(that) == len(du_doan) <= 12 and len(set(that)) > 1 :: Hai dãy dài bằng nhau, từ 2 tới 12 số, giá trị thật không được bằng nhau hết.
ve: cot loi | sang=[i] if i is not None else [] | ten=Sai số tuyệt đối của từng điểm
ve: duong {"MAE": mae_qua, "RMSE": rmse_qua} | ten=Hai thước đo sau mỗi điểm
bien: mae, rmse, R2
---
#%%
def do(that, du_doan):
    n = len(that)
    loi, mae_qua, rmse_qua, i, mae, rmse, R2 = [], [], [], None, None, None, None
    for i in range(n):  #= Với từng điểm, tính sai số
        loi.append(abs(that[i] - du_doan[i]))
        mae = round(sum(loi) / len(loi), 3)
        rmse = round((sum(e * e for e in loi) / len(loi)) ** 0.5, 3)
        mae_qua.append(mae)
        rmse_qua.append(rmse)  #= Cập nhật trung bình và căn trung bình bình phương  #: Điểm {i}: thật {that[i]}, đoán {du_doan[i]}, sai {loi[i]}. MAE {mae}, RMSE {rmse}.
    i = None
    tb = sum(that) / n
    R2 = round(1 - sum(e * e for e in loi) / sum((y - tb) ** 2 for y in that), 3)  #= So với cách luôn đoán trung bình  #: R² = {R2}. {"Tệ hơn cả luôn đoán trung bình!" if R2 < 0 else "Giải thích được " + str(round(R2 * 100)) + "% dao động của dữ liệu."}
    return mae, rmse, R2
:::

# 5. Tự code: bảng báo cáo
> Một hàm bạn sẽ gọi sau mỗi lần train.

:::code thuoc-do-hoi-quy
:::

# 6. Trong AI: mô hình thua một dòng code
> Dữ liệu có tính mùa theo tuần.

:::chay so_voi_ngay_tho.py
import numpy as np
r = np.random.default_rng(0)
ngay = np.arange(400)
cuoi_tuan = np.isin(ngay % 7, [5, 6])  #: Ngày thứ 5 và 6 của mỗi chu kỳ 7 ngày.
troi = np.cumsum(r.normal(0, 2, 400))  #: Cộng dồn các bước ngẫu nhiên: mức nền trôi lên trôi xuống chậm chậm.
don = 200 + 60 * cuoi_tuan + troi + r.normal(0, 8, 400)  #: Số đơn mỗi ngày: nền, cộng cuối tuần đông hơn, cộng nhiễu.
train, test = ngay[:300], ngay[300:]  #: Chia theo **thời gian**: học quá khứ, đoán tương lai. Không xáo.
def rmse(d):
    return round(float(np.sqrt(((don[test] - d) ** 2).mean())), 1)
def A(t):  #: Bảng hai cột: ngày thứ mấy, và cột số 1.
    return np.c_[t, np.ones(len(t))]
w = np.linalg.lstsq(A(train), don[train], rcond=None)[0]
print("linear regression theo ngày:", rmse(A(test) @ w))  #: Kéo dài một đường thẳng ra tương lai. Không biết gì về cuối tuần.
print("luôn đoán trung bình:       ", rmse(don[train].mean()))
print("giống hôm qua:              ", rmse(don[test - 1]))  #: Sai nặng ở thứ bảy và thứ hai.
print("giống cùng thứ tuần trước:  ", rmse(don[test - 7]))  #: Một dòng code, không train gì, thắng tất cả.
:::

"Giống tuần trước" không cần train gì mà thắng xa. Mô hình nào không thắng nổi dòng cuối thì chưa đáng đưa lên production.

# 7. Lỗi hay gặp
> Thước đo cũng có điểm mù.

:::hoi loi-1
MAPE khi giá trị thật gần 0. In ra gì?
```
that, du_doan = [100, 0.1], [101, 1.1]
print(round(sum(abs((t - d) / t) for t, d in zip(that, du_doan)) / 2 * 100), "%")
```
- [ ] 1 % :: Đó chỉ là của điểm thứ nhất.
- [x] 500 % :: Hai điểm cùng sai 1 đơn vị, nhưng điểm có y = 0,1 bị tính là sai 1000%. Dữ liệu có số gần 0 thì tránh MAPE.
- [ ] 5 % :: Chưa nhân 100 cho phần lớn nhất.
:::

:::hoi loi-2 tay
Mô hình đoán log(giá). RMSE trên log là 0,1. Báo cáo với sếp "sai trung bình 0,1 tỉ". Đúng không?
- [ ] Đúng, vì RMSE luôn có cùng đơn vị với thứ đang được đoán :: 0,1 là sai số của log, không phải của tỉ đồng.
- [x] Sai. 0,1 trên thang log nghĩa là lệch khoảng 10% :: Muốn nói bằng tiền thì đổi dự đoán về bằng exp trước, rồi mới tính sai số.
- [ ] Đúng nếu giá dưới 1 tỉ :: Không có trường hợp nào đúng.
:::

# 8. Bài tập
> Bài giữa là lý do người ta đoán theo phân vị.

:::baitap doan-hang-so loss-phan-vi co-that-su-hon
:::

# 9. Kiểm tra
> Nhớ chuyện đi làm muộn.

:::giaithich giai-thich
MAE và RMSE khác nhau thế nào? Chọn cái nào cho dự báo số xe cứu thương cần trực?
- MAE coi mọi đơn vị sai số như nhau, RMSE phạt nặng các lần sai lớn.
- Thiếu xe trầm trọng một lần là thảm họa, nên RMSE hợp hơn MAE.
- Tốt hơn nữa là phạt thiếu nặng hơn thừa, vì hai chiều sai không như nhau.
- Dù chọn gì cũng phải so với một baseline đơn giản.
:::

:::hoi kt-1 tay
R² trên train là 0,95, trên test là -0,3. Kết luận?
- [ ] Tính nhầm ở đâu đó, vì R² là một số bình phương nên không thể nào âm được :: Trên dữ liệu mới thì âm được.
- [x] Mô hình học thuộc train, trên dữ liệu mới còn tệ hơn đoán trung bình :: Overfitting nặng. Bài Bias và variance sẽ mổ xẻ chuyện này.
- [ ] Mô hình khá tốt :: Chỉ điểm trên dữ liệu mới mới đáng kể.
:::
