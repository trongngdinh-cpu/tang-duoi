---
title: Train, validation, test và data leakage
phase: 5
order: 4
summary: Vì sao phải giấu bớt dữ liệu, và những cách thông tin lén lút rò từ đề thi vào sách học.
pattern: chia trước, học sau
needs: [pandas-du-lieu]
mainTask: chia-theo-nhom
lab:
  id: chia-tap
  title: Chia dữ liệu theo nhóm
  text: So chia theo dòng với chia theo người, xem ai có mặt ở cả hai bên.
sources:
  - "scikit-learn, Common pitfalls | https://scikit-learn.org/stable/common_pitfalls.html | Data leakage và cách dùng Pipeline để tránh"
  - "Leakage and the Reproducibility Crisis in ML-based Science | https://arxiv.org/abs/2207.07048 | Khảo sát các kiểu leakage trong hàng trăm bài báo"
---

# 1. Mô hình 99,8% và cuộc gọi lúc 2 giờ sáng
> Trên máy bạn đúng 99,8%. Lên production đúng 61%.

:::hoi doan-1 tay
Mô hình đoán bệnh nhân có phải nhập viện không. Trong các cột có `so_phong_benh`. Chuyện gì đã xảy ra?
- [ ] Production chạy phiên bản Python khác :: Không giải thích được mức chênh này.
- [x] Chỉ người đã nhập viện mới có số phòng :: Cột này là đáp án trá hình. Lúc cần đoán thì nó còn trống. Đó là **data leakage**.
- [ ] Mô hình quá nhỏ :: Mô hình quá nhỏ không đạt 99,8%.
:::

:::hoi nhac-1 tay
Nhắc bài ML là gì. Vì sao điểm trên dữ liệu train không đáng tin?
- [x] Mô hình học thuộc cũng đạt 100% trên đó :: Nên phải giữ riêng một phần dữ liệu mà mô hình chưa bao giờ thấy.
- [ ] Vì lúc train và lúc chạy thật dùng hai máy khác nhau :: Không liên quan.
- [ ] Vì dữ liệu train luôn bẩn :: Bẩn hay sạch thì vấn đề vẫn vậy.
:::

# 2. Sách, đề thi thử, đề thi thật
> Ba tập, ba vai.

- **Train** là sách bài tập: làm thoải mái, xem đáp án thoải mái.
- **Validation** là đề thi thử: làm xong xem điểm, đổi cách học, làm lại.
- **Test** là đề thi thật: mở **một lần**, sau khi đã quyết định hết.

Sửa bài theo điểm thi thử nhiều lần thì bạn dần quen đề thi thử. Vì vậy cần thêm đề thi thật.

# 3. Chia thế nào mới đúng
> Câu hỏi quyết định: lúc dùng thật, mô hình sẽ gặp cái gì?

## Vì sao điểm trên train không đáng tin

Tưởng tượng một "model" chỉ làm một việc: cất hết bảng train, gặp dòng nào có sẵn thì đọc đáp án ra. Trên train nó đúng **100%**. Gặp dòng mới thì đoán bừa. Điểm train không phân biệt được **hiểu** với **thuộc lòng**, nên phải có dữ liệu mà model chưa từng thấy.

**Rò rỉ dữ liệu** (*data leakage*) là khi thông tin của đáp án lọt vào lúc train bằng một đường mà lúc dùng thật sẽ không có. Hậu quả luôn giống nhau: điểm lúc thử rất đẹp, đưa ra dùng thì sập.

Câu hỏi để bắt rò rỉ, hỏi cho **từng cột**: *vào đúng thời điểm phải đưa ra dự đoán, tôi đã có con số này chưa?* Đoán khách sắp hủy dịch vụ mà có cột "ngày hủy" thì hỏng ngay.

Tỉ lệ hay dùng: 70/15/15 hoặc 80/10/10. Dữ liệu hàng triệu dòng thì 1% để test cũng đã đủ.


- **Ngẫu nhiên**: khi các dòng độc lập với nhau.
- **Giữ tỉ lệ lớp (stratified)**: khi có lớp hiếm.
- **Theo nhóm**: khi một người, một bệnh nhân, một tài liệu có nhiều dòng. Cả nhóm phải nằm trọn một bên.
- **Theo thời gian**: khi đoán tương lai. Train trên quá khứ, test trên giai đoạn sau. Không bao giờ xáo.

**Các đường rò hay gặp:**

1. Cột chỉ có **sau** khi biết kết quả (số phòng bệnh, ngày hủy đơn).
2. Tính trung bình, chuẩn hóa, chọn đặc trưng trên **toàn bộ** dữ liệu rồi mới chia.
3. Dòng trùng, hoặc cùng một người ở cả hai bên.
4. Dùng tập test nhiều lần để chọn mô hình.
5. Với LLM: câu hỏi của benchmark đã nằm sẵn trong dữ liệu train.

:::hoi vi-sao tay
Đoán giá nhà tuần tới từ dữ liệu 5 năm. Chia ngẫu nhiên thì sai ở đâu?
- [ ] Không sai, chia ngẫu nhiên lúc nào cũng công bằng :: Mô hình được xem giá hôm thứ ba để đoán giá hôm thứ hai cùng tuần.
- [x] Mô hình được xem tương lai trong lúc train :: Điểm sẽ đẹp giả tạo. Phải train trên các năm đầu, test trên đoạn cuối.
- [ ] Dữ liệu 5 năm là quá ít :: Ít hay nhiều không phải là vấn đề ở đây.
:::

# 4. Ai đang có mặt ở cả hai bên
> Mỗi người có vài ảnh chụp X-quang. Màu cam là người bị rò.

:::thuat khoa=chia-theo-nhom
## Chia theo dòng và theo người
goi: chia(nguoi, ti_le, theo_nguoi)
nhap: nguoi = ["an", "an", "an", "chi", "chi", "dũng", "em", "em"] :: Mỗi dòng là ảnh của ai
nhap: ti_le = 0.4 :: Tỉ lệ dành cho test
nhap: theo_nguoi = 0 :: 0 là chia theo dòng, 1 là chia theo người
mau: Chia theo người | theo_nguoi=1
mau: Mỗi người một ảnh | nguoi=["an", "chi", "dũng", "em", "giang"]
kiem: 2 <= len(nguoi) <= 12 and 0 < ti_le < 1 and theo_nguoi in (0, 1) :: 2 tới 12 dòng, tỉ lệ giữa 0 và 1.
ve: day nguoi | sang=ro_dong | ten=Người trong mỗi dòng
ve: day tap | ten=Dòng đó vào tập nào
bien: can, ro
---
import random
#%%
def chia(nguoi, ti_le, theo_nguoi):
    n = len(nguoi)
    r, tap, ro_dong, ro = random.Random(4), ["train"] * n, [], None
    can = max(1, round(n * ti_le))  #= Cần bao nhiêu dòng cho test  #: Có {n} dòng, cần khoảng {can} dòng cho test.
    if theo_nguoi:  #= Chọn theo dòng hay theo người
        ten = sorted(set(nguoi))
        r.shuffle(ten)
        for t in ten:  #= Đưa trọn từng người vào test cho tới khi đủ
            if tap.count("test") >= can:
                break
            tap = ["test" if x == t else k for x, k in zip(nguoi, tap)]  #: Đưa hết ảnh của {t} sang test. Test có {tap.count("test")} dòng.
    else:
        for i in r.sample(range(n), can):  #= Bốc từng dòng bất kỳ sang test
            tap[i] = "test"  #: Đưa dòng {i} (ảnh của {nguoi[i]}) sang test.
    ro = sorted({x for x, k in zip(nguoi, tap) if k == "test"} & {x for x, k in zip(nguoi, tap) if k == "train"})
    ro_dong = [i for i, x in enumerate(nguoi) if x in ro]  #= Kiểm tra ai có mặt ở cả hai bên  #: {"Rò: " + ", ".join(ro) + " có mặt ở cả hai bên. Mô hình chỉ cần nhớ mặt người." if ro else "Không ai có mặt ở cả hai bên."}
    return tap
:::

# 5. Tự code: chia theo nhóm
> Viết một lần, dùng cả đời.

:::code chia-theo-nhom
:::

# 6. Trong AI: tự tạo ra một mô hình "giỏi" từ rác
> Dữ liệu hoàn toàn ngẫu nhiên. Không có gì để học.

:::chay ro_ri.py
import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
r = np.random.default_rng(0)
X = r.normal(size=(80, 5000))  #: 80 người, 5000 cột toàn số ngẫu nhiên.
y = r.integers(0, 2, 80)  #: Nhãn cũng tung đồng xu. Chắc chắn **không có gì để học**.
chon = SelectKBest(f_classif, k=20)  #: Chọn ra 20 cột "liên quan" tới nhãn nhất.
X_da_chon = chon.fit_transform(X, y)  #: **Sai ở đây**: lúc chọn cột đã nhìn thấy nhãn của mọi người, kể cả những người sắp dùng để chấm.
sai = cross_val_score(LogisticRegression(), X_da_chon, y, cv=5).mean()  #: Chấm điểm bằng cách chia 5 phần, thay nhau làm đề.
ong = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression())  #: **Đúng**: gói việc chọn cột vào pipeline, để mỗi lượt nó chỉ được chọn dựa trên phần train của lượt đó.
dung = cross_val_score(ong, X, y, cv=5).mean()
print(f"chọn đặc trưng trước khi chia: {sai:.0%}")  #: Điểm rất cao trên dữ liệu rác. Nếu không biết nó là rác, bạn đã tin rồi.
print(f"chọn đặc trưng bên trong pipeline: {dung:.0%}   (đúng ra phải quanh 50%)")
:::

Trong 5 000 cột rác, thế nào cũng có vài cột tình cờ khớp với nhãn. Đã có những bài báo y khoa phải rút lại vì đúng lỗi này.

# 7. Lỗi hay gặp
> Rò rỉ không báo lỗi, chỉ làm bạn vui.

:::hoi loi-1 tay
`StandardScaler().fit_transform(X)` rồi mới `train_test_split`. Sửa thế nào?
- [ ] Bỏ chuẩn hóa đi :: Nhiều mô hình cần chuẩn hóa.
- [ ] Gọi `fit_transform` riêng cho train và riêng cho test :: Khi đó hai tập bị đo bằng hai cây thước khác nhau.
- [x] Chia trước, `fit` trên train, rồi `transform` cả hai bằng con số của train :: Gói trong `Pipeline` thì tự đúng, kể cả khi cross-validation.
:::

:::hoi loi-2 tay
Bạn thử 200 mô hình, chọn cái có điểm **test** cao nhất là 84%, và báo cáo 84%. Con số này thế nào?
- [ ] Chính xác :: Nó là số lớn nhất trong 200 lần đo có dao động.
- [x] Cao hơn thực tế :: Bạn đã dùng test làm validation. Bài Kiểm định đã chỉ ra: thử đủ nhiều thì thế nào cũng có cái may mắn. Chọn bằng validation, mở test một lần.
- [ ] Thấp hơn thực tế :: Chọn cái lớn nhất thì chỉ có thể lệch lên.
:::

# 8. Bài tập
> Bài cuối là cách bắt rò rỉ rất hiệu quả.

:::baitap chia-theo-thoi-gian chuan-hoa-dung tv-chia-tap cot-dang-ngo
:::

# 9. Kiểm tra
> Nghĩ về sách, đề thi thử, đề thi thật.

:::giaithich giai-thich
Data leakage là gì? Cho một ví dụ và cách phòng.
- Lúc train, mô hình được dùng thông tin mà lúc dự đoán thật sẽ không có.
- Ví dụ chuẩn hóa trên toàn bộ dữ liệu trước khi chia, hoặc cột chỉ có sau khi biết kết quả.
- Hậu quả là điểm rất đẹp trên máy và tụt mạnh khi dùng thật.
- Chia trước, đặt mọi bước học từ dữ liệu vào pipeline, và hỏi từng cột: lúc dự đoán đã có nó chưa.
:::

:::hoi kt-1 tay
1 000 đoạn chat của 50 khách hàng. Muốn biết mô hình có hiểu **khách mới** không, chia thế nào?
- [ ] Ngẫu nhiên theo từng đoạn chat, 800 đoạn train và 200 đoạn test :: Khách nào cũng có mặt ở cả hai bên.
- [x] Theo khách: 40 người vào train, 10 người vào test :: Lúc dùng thật là gặp người lạ, nên test cũng phải là người lạ.
- [ ] Không cần chia :: Luôn cần.
:::
