---
title: Feature engineering
phase: 5
order: 10
summary: Đổi dữ liệu thô thành con số mà mô hình dùng được. Thường đáng giá hơn đổi mô hình.
pattern: đưa hiểu biết của người vào con số
needs: [cross-validation]
mainTask: ma-hoa-muc-tieu
lab:
  id: ma-hoa-muc-tieu
  title: Đổi tên quận thành con số
  text: Target encoding tính theo thứ tự, mỗi dòng chỉ nhìn các dòng trước nó.
videos:
  - "589nCGeWG1w | One-Hot, Label, Target and K-Fold Target Encoding, Clearly Explained!!! | StatQuest with Josh Starmer | Cả video | Bốn cách biến chữ thành số, và cách nào làm lộ đáp án. | Target encoding làm rò rỉ dữ liệu ở chỗ nào?"
sources:
  - "scikit-learn, Preprocessing | https://scikit-learn.org/stable/modules/preprocessing.html | One-hot, target encoding, đổi thang"
  - "Feature Engineering and Selection | http://www.feat.engineering/ | Sách miễn phí về xử lý đặc trưng"
---

# 1. 23 giờ và 0 giờ
> Đoán số cuộc gọi xe theo giờ. Cột `gio` từ 0 tới 23.

:::hoi doan-1 tay
Với linear regression, cột `gio` để nguyên như vậy có vấn đề gì?
- [ ] Không vấn đề gì, đã là số rồi :: Là số, nhưng là số nói sai sự thật.
- [x] 23 giờ và 0 giờ chỉ cách nhau một tiếng, nhưng con số lại cách xa nhất :: Phải biểu diễn giờ như kim đồng hồ: `sin(2π·giờ/24)` và `cos(2π·giờ/24)`.
- [ ] Phải đổi sang phút :: Đổi sang phút thì 1439 với 0 vẫn xa như vậy.
:::

:::hoi nhac-1 tay
Nhắc bài Logistic regression. Vì sao nó không giải được XOR?
- [x] Nó chỉ cắt được một đường thẳng :: Nhưng nếu ta **thêm cột** x₁·x₂ thì lại cắt được. Đặc trưng tốt làm mô hình đơn giản thành đủ mạnh.
- [ ] Vì thiếu dữ liệu :: Bao nhiêu dữ liệu cũng không được.
- [ ] Vì sigmoid bị lỗi :: Không liên quan.
:::

# 2. Người đầu bếp thái sẵn
> Củ cà rốt nguyên và củ cà rốt thái lát là cùng một củ.

Mô hình đơn giản như người mới vào bếp: đưa củ nguyên thì lúng túng, đưa lát thái sẵn thì nấu ngon. Bạn biết gì về bài toán thì **thái sẵn** cho nó: tiền chia cho số người, ngày kể từ lần mua cuối, có phải cuối tuần không.

# 3. Túi dụng cụ
> Mỗi loại cột có vài cách xử lý quen thuộc.

**Số lệch hẳn** (tiền, lượt xem): lấy $\log(1 + x)$. **Số có vòng** (giờ, tháng, góc): sin và cos. **Số nhưng thật ra là loại** (mã bưu điện): coi là loại.

**Loại ít giá trị**: one-hot, mỗi giá trị một cột 0/1. **Loại có thứ tự** (kém, khá, giỏi): 0, 1, 2. **Loại hàng nghìn giá trị** (quận, sản phẩm): target encoding, thay mỗi loại bằng trung bình nhãn của nó, có kéo về trung bình chung:

$$
\text{mã}(c) = \frac{n_c \cdot \bar y_c + m \cdot \bar y}{n_c + m}
$$

$m$ là mức thận trọng: loại chỉ có 1 dòng thì đừng tin trung bình của nó.

**Kết hợp**: tỉ số (nợ / thu nhập), hiệu (giá hôm nay - hôm qua), tích, gộp theo nhóm (trung bình chi tiêu 30 ngày qua).

**Ngày tháng**: thứ, có phải ngày lễ, bao nhiêu ngày kể từ một mốc.

:::hoi vi-sao tay
Target encoding tính trung bình nhãn của **cả dòng đang xét**. Vì sao nguy hiểm?
- [ ] Tính chậm hơn :: Tốc độ như nhau.
- [x] Loại chỉ có một dòng thì mã chính là nhãn của dòng đó :: Mô hình đọc thẳng đáp án. Phải tính trên phần dữ liệu khác, hoặc chỉ dùng các dòng đứng trước.
- [ ] Mã sẽ là số lẻ :: Số lẻ không sao cả.
:::

# 4. Mã hóa theo thứ tự
> Mỗi dòng chỉ được nhìn các dòng phía trên nó.

:::thuat
## Target encoding không rò rỉ
goi: ma_hoa(loai, y, m)
nhap: loai = ["Q1", "Q3", "Q1", "Q1", "Q7", "Q3", "Q1"] :: Quận của từng căn
nhap: y = [5, 3, 6, 5, 9, 2, 6] :: Giá
nhap: m = 2 :: Mức thận trọng
mau: Không thận trọng | m=0.01
mau: Rất thận trọng | m=20
kiem: 2 <= len(loai) == len(y) <= 10 and m > 0 :: Hai dãy dài bằng nhau, từ 2 tới 10, m dương.
ve: day loai | tro=i | ten=Loại của từng dòng
ve: day y | vung=(0, i - 1) if i else None | ten=Vùng sáng: những nhãn được phép nhìn
ve: tu tich | sang=c | ten=Đã thấy: [tổng nhãn, số dòng] của từng loại
ve: day ma | ten=Mã của từng dòng
bien: chung
---
#%%
def ma_hoa(loai, y, m):
    tich, ma, i, c = {}, [], None, None
    chung = round(sum(y) / len(y), 2)  #= Trung bình chung (tính từ dữ liệu train)  #: Trung bình chung là {chung}. Loại chưa gặp bao giờ thì dùng con số này.
    for i, c in enumerate(loai):  #= Đi từ trên xuống
        tong, dem = tich.get(c, [0, 0])
        ma.append(round((tong + m * chung) / (dem + m), 2))  #= Mã = trung bình các dòng cùng loại đã thấy, kéo về trung bình chung  #: Dòng {i}, {c}: đã thấy {dem} dòng cùng loại, tổng {tong}. Mã = ({tong} + {m}·{chung}) / ({dem} + {m}) = {ma[-1]}.
        tich[c] = [tong + y[i], dem + 1]  #= Rồi mới ghi nhãn của dòng này vào sổ  #: Bây giờ mới ghi nhãn {y[i]} vào sổ của {c}.
    return ma
:::

# 5. Tự code: target encoding dùng được thật
> Có cả lúc train và lúc gặp dữ liệu mới.

:::code ma-hoa-muc-tieu
:::

# 6. Trong AI: đổi đặc trưng, không đổi mô hình
> Cùng một linear regression.

:::chay doi_dac_trung.py
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.model_selection import cross_val_score

r = np.random.default_rng(0)
n = 3000
gio, thu, mua = r.integers(0, 24, n), r.integers(0, 7, n), r.exponential(2, n)
don = 50 + 30 * np.cos(2 * np.pi * (gio - 19) / 24) + 20 * (thu >= 5) + 8 * np.log1p(mua) + r.normal(0, 5, n)

def cham(X): return cross_val_score(Ridge(), X, don, cv=5, scoring="neg_root_mean_squared_error").mean() * -1
print(f"đoán trung bình:                 {don.std():.1f}")
print(f"để nguyên giờ, thứ, mưa:         {cham(np.c_[gio, thu, mua]):.1f}")
vong = np.c_[np.sin(2 * np.pi * gio / 24), np.cos(2 * np.pi * gio / 24)]
print(f"giờ thành vòng tròn:             {cham(np.c_[vong, thu, mua]):.1f}")
print(f"thêm cuối tuần, log của mưa:     {cham(np.c_[vong, thu >= 5, np.log1p(mua)]):.1f}   (nhiễu thật là 5.0)")
:::

Đi từ gần như vô dụng tới sát mức nhiễu mà không đụng vào mô hình.

# 7. Lỗi hay gặp
> Lúc train có, lúc dùng thật thì không.

:::hoi loi-1 tay
One-hot trên train có 5 thành phố. Dữ liệu mới có thành phố thứ 6. Code sập. Phòng thế nào?
- [ ] Train lại mỗi lần gặp thành phố mới :: Không kịp, người dùng đang đợi.
- [x] Quyết định trước: loại lạ thành toàn 0, hoặc dồn vào cột "khác" :: `OneHotEncoder(handle_unknown="ignore")`. Danh sách cột phải được lưu cùng mô hình.
- [ ] Bỏ cột thành phố :: Mất thông tin có ích.
:::

:::hoi loi-2 tay
"Chi tiêu trung bình 30 ngày" lúc train tính bằng SQL trên kho dữ liệu, lúc chạy thật tính bằng code khác, lệch múi giờ. Hiện tượng gì?
- [ ] Không sao, lệch chút xíu :: Lệch này làm mô hình thấy một thế giới khác lúc học.
- [x] Training-serving skew: điểm trên máy đẹp, production tụt mà không có lỗi nào :: Dùng chung một đoạn code tính đặc trưng cho cả hai nơi, và so sánh phân phối giữa hai bên.
- [ ] Rò rỉ dữ liệu :: Gần giống, nhưng đây là hai cách tính khác nhau chứ không phải nhìn trộm đáp án.
:::

# 8. Bài tập
> Bài giữa gặp trong mọi bài toán có ngày giờ.

:::baitap mot-nong-la vong-tron cua-so-lich-su
:::

# 9. Kiểm tra
> Nghĩ về một bài toán trong đời bạn.

:::giaithich giai-thich
Feature engineering là gì? Cho hai ví dụ và nói vì sao chúng giúp ích.
- Là đổi dữ liệu thô thành con số thể hiện đúng điều quan trọng.
- Ví dụ giờ thành sin và cos để 23 giờ gần 0 giờ.
- Ví dụ tổng nợ chia thu nhập, vì cùng một khoản nợ nặng nhẹ khác nhau tùy người.
- Nó đưa hiểu biết của người vào, giúp mô hình đơn giản cũng học được.
:::

:::hoi kt-1 tay
Cột "số lượt xem" từ 0 tới 5 triệu, đa số dưới 100. Đưa vào linear regression thế nào?
- [ ] Để nguyên :: Vài video triệu lượt sẽ quyết định cả đường thẳng.
- [x] log(1 + x) :: Từ 10 lên 100 và từ 100 nghìn lên 1 triệu thành hai bước bằng nhau, đúng với cảm nhận "gấp 10".
- [ ] One-hot :: Hàng triệu cột.
:::
