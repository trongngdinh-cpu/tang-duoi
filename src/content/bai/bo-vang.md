---
title: Bộ dữ liệu vàng
phase: 11
order: 3
summary: Bộ câu hỏi có đáp án đáng giá hơn mọi prompt hay. Lấy từ đâu, bao nhiêu câu, ai gán nhãn, và giữ nó sạch thế nào.
pattern: lấy từ thật, chia theo tầng, hai người gán, có phiên bản
needs: [test-tich-hop, chia-tap]
mainTask: chia-tang
lab:
  id: bo-vang
  title: Lấy mẫu đều hay lấy theo tầng
  text: Loại câu hỏi hiếm mà quan trọng sẽ biến mất nếu bốc thăm đều.
videos:
  - "GL0XhAj5LPE | LLM Evals: Common Mistakes | Hamel Husain | Cả video | Hai người dạy evals kể những lỗi hay gặp nhất. | Vì sao họ khuyên chấm đúng hoặc sai thay vì thang 1 tới 5?"
sources:
  - "Your AI Product Needs Evals | https://hamel.dev/blog/posts/evals/ | Bắt đầu từ việc đọc dữ liệu thật"
  - "Dawid and Skene, 1979 | https://www.jstor.org/stable/2346806 | Gộp nhãn của nhiều người chấm không đều tay"
---

# 1. Đề thi thử
> Lớp ôn thi có bộ đề thi thử rất dễ. Ai cũng 9 điểm. Vào phòng thi thật thì 5.

:::hoi doan-1 tay
Bạn tự ngồi nghĩ ra 50 câu hỏi để đánh giá chatbot. Thiếu gì?
- [ ] Không thiếu, 50 câu là nhiều :: Số lượng không phải vấn đề đầu tiên.
- [x] Đó là câu hỏi của **người làm ra nó**: đủ dấu, đủ chủ ngữ, đúng từ trong tài liệu :: Người thật gõ "hp cntt bn z ad". Bộ đề phải lấy từ log thật.
- [ ] Thiếu câu tiếng Anh :: Có thể, tùy sản phẩm.
:::

:::hoi nhac-1 tay
Nhắc bài Chia tập. Sửa prompt 40 lần, lần nào cũng nhìn điểm trên cùng một bộ. Chuyện gì xảy ra?
- [x] Prompt học thuộc bộ đó: điểm tăng mà ngoài đời không tăng :: Cần một phần **để dành**, chỉ mở khi sắp phát hành.
- [ ] Prompt không học được nên không sao :: Người sửa prompt thì học được.
- [ ] Điểm sẽ giảm dần :: Trên bộ đó thì tăng.
:::

# 2. Bác sĩ thử thuốc
> Thử trên 1 000 sinh viên khỏe mạnh rồi bán cho người già có bệnh nền.

Bộ đánh giá phải giống **người sẽ dùng**. Nhưng giống hoàn toàn thì loại hiếm (1% câu hỏi về dị ứng thuốc) chỉ có vài câu, không đủ để kết luận gì, mà lại là loại nguy hiểm nhất.

Cách giải: lấy **nhiều hơn tỉ lệ thật** ở nhóm hiếm và quan trọng, rồi khi tính điểm chung thì **cân lại** theo tỉ lệ thật.

# 3. Quy trình
> Bắt đầu nhỏ, lớn dần từ lỗi thật.

1. **Đọc 100 cuộc trò chuyện thật.** Ghi lại các kiểu câu hỏi, các kiểu lỗi. Chưa có người dùng thì nhờ 5 người lạ hỏi thử.
2. **Chia tầng** theo kiểu câu hỏi, độ khó, ngôn ngữ, có đáp án hay không.
3. **Lấy mẫu**: mỗi tầng ít nhất vài chục, tầng nguy hiểm nhiều hơn.
4. **Viết đáp án** hoặc tiêu chí chấm. Hai người làm độc lập, chỗ khác nhau thì ngồi lại viết rõ thêm quy tắc.
5. **Mỗi lỗi thật ngoài đời thành một câu mới.** Đây là cách bộ vàng lớn lên.

**Điểm chung có cân lại**, với $W_h$ là tỉ lệ thật của tầng $h$:

$$
\hat{p} = \sum_h W_h \, \hat{p}_h
$$

**Đo độ đồng thuận** giữa hai người gán bằng Cohen's kappa, vì đồng ý 90% có thể chỉ do may: nếu 90% câu là "đạt" thì hai người bấm bừa "đạt" cũng trùng nhau 81%.

$$
\kappa = \frac{p_o - p_e}{1 - p_e}
$$

Dưới 0,6 thì vấn đề nằm ở **tiêu chí mơ hồ**, không phải ở người gán. Mà người còn không đồng ý với nhau thì đừng mong model chấm được.

**Có phiên bản.** Đổi một đáp án là đổi thước đo. So điểm hôm nay với điểm tháng trước trên hai phiên bản khác nhau là vô nghĩa.

:::hoi vi-sao tay
Bao nhiêu câu là đủ để **bắt đầu**?
- [ ] 1 000 :: Chờ đủ 1 000 thì không bao giờ bắt đầu.
- [x] 20 tới 50 câu thật, đọc kỹ từng câu :: Lúc đầu mỗi thay đổi thường gây khác biệt lớn, vài chục câu là thấy. Hệ thống tốt dần thì cần nhiều câu hơn mới phân biệt nổi.
- [ ] 5 :: Mỗi câu là 20 điểm phần trăm.
:::

# 4. Bốc đều và bốc theo tầng
> 100 câu trong log. Nhóm "khẩn cấp" chỉ có 3.

:::thuat khoa=chia-tang
## Chọn 12 câu
goi: chon(cach, n)
nhap: cach = "đều" :: "đều" hoặc "tầng"
nhap: n = 12 :: Số câu lấy ra
mau: Theo tầng | cach="tầng"
mau: Theo tầng, ít câu | cach="tầng" | n=6
kiem: cach in ("đều", "tầng") and 3 <= n <= 30 :: Cách là đều hoặc tầng, từ 3 tới 30 câu.
ve: bang [[t, KHO[t], lay.get(t, 0), nhan.get(t, "")] for t in KHO] | cot=["nhóm", "trong log", "lấy ra", "nói được gì"] | tu=[(list(KHO).index(t), c) for c in range(4)] if t else [] | ten=Bộ vàng
ve: tu {"điểm không cân lại": tho, "điểm cân lại": can} | ten=Điểm chung
---
KHO = {"hỏi học phí": 60, "hỏi lịch thi": 37, "khẩn cấp": 3}
DUNG = {"hỏi học phí": 0.9, "hỏi lịch thi": 0.8, "khẩn cấp": 0.4}
#%%
def chon(cach, n):
    lay, nhan, tho, can, t = {}, {}, "?", "?", None
    for t in KHO:
        lay[t] = round(n * KHO[t] / 100) if cach == "đều" else max(1, n // len(KHO))
        lay[t] = min(lay[t], KHO[t])  #= Quyết định lấy mấy câu ở nhóm này  #: "{t}" chiếm {KHO[t]}% log, lấy {lay[t]} câu.
        nhan[t] = "không biết gì" if lay[t] == 0 else "rất mờ" if lay[t] < 3 else "tạm được"  #= Chừng đó câu thì kết luận được gì  #: {'KHÔNG CÓ CÂU NÀO. Nhóm nguy hiểm nhất bị bỏ trắng mà điểm chung vẫn đẹp.' if lay[t] == 0 else 'Nhóm này: ' + nhan[t] + '.'}
    t = None
    tong = sum(lay.values())
    tho = round(sum(lay[t] * DUNG[t] for t in KHO) / tong, 2)
    t = None
    can = round(sum(KHO[x] / 100 * DUNG[x] for x in KHO if lay[x]), 2)  #= Tính điểm chung hai cách  #: Trung bình thẳng: {tho}. Cân theo tỉ lệ thật: {can}.
    return lay  #: {'Lấy theo tầng thì phải cân lại, không thì điểm chung bị kéo lệch về nhóm hiếm.' if cach == 'tầng' else 'Bốc đều thì điểm chung đúng, nhưng mù ở nhóm hiếm.'}
:::

# 5. Tự code: lấy mẫu theo tầng có cân lại
> Chọn câu, kèm trọng số để tính điểm chung không lệch.

:::code chia-tang
:::

# 6. Trong AI: người chấm không đều tay
> Ba người gán nhãn, một người rất ẩu. Bỏ phiếu đều hay tin người giỏi hơn?

:::chay ba_nguoi_cham.py
import random
from collections import Counter

r = random.Random(0); n = 400; that = [r.random() < .5 for _ in range(n)]
def nguoi(p): return [t if r.random() < p else not t for t in that]
def dung(x): return sum(a == b for a, b in zip(x, that)) / n
def bau(ds): return [Counter(x).most_common(1)[0][0] for x in zip(*ds)]
def em(ds, vong=20):                                         # đoán nhãn, từ đó đoán ai giỏi, từ đó đoán lại nhãn
    p = [sum(x) / len(x) for x in zip(*ds)]
    for _ in range(vong):
        gioi = [sum(pi if v else 1 - pi for v, pi in zip(d, p)) / n for d in ds]; q = []
        for x in zip(*ds):
            a = b = 1.0
            for v, g in zip(x, gioi): a *= g if v else 1 - g; b *= 1 - g if v else g
            q.append(a / (a + b))
        p = q
    return [x > .5 for x in p], gioi
for ten, ps in (("ba người như nhau", (.8, .8, .8)), ("một giỏi, hai ẩu", (.95, .6, .6)), ("bốn ẩu, một giỏi", (.55, .55, .55, .55, .92))):
    ds = [nguoi(p) for p in ps]; nh, g = em(ds); print(f"{ten:20} bỏ phiếu đều {dung(bau(ds)):.0%}   cân theo độ giỏi {dung(nh):.0%}   máy đoán độ giỏi: {', '.join(f'{x:.0%}' for x in g)}")
:::

Không cần đáp án đúng, chỉ từ việc ai hay đồng ý với ai, máy đoán ra người nào đáng tin. Bài tập cuối là bản đầy đủ của ý này.

# 7. Lỗi hay gặp
> Thước đo bị cong mà không ai biết.

:::hoi loi-1 tay
Đáp án vàng do chính model đang được đánh giá viết ra, "cho nhanh". Vấn đề?
- [x] Model được chấm bằng chính ý kiến của nó, lỗi của nó thành đáp án đúng :: Dùng model để viết **nháp** thì được, rồi người phải đọc và sửa từng câu.
- [ ] Không có vấn đề :: Điểm sẽ rất cao, và vô nghĩa.
- [ ] Đáp án sẽ quá dài :: Chuyện nhỏ.
:::

:::hoi loi-2
Đồng ý 90% mà kappa bằng bao nhiêu? In ra gì?
```
a = [1] * 90 + [0] * 5 + [1] * 5
b = [1] * 90 + [1] * 5 + [0] * 5
po = sum(x == y for x, y in zip(a, b)) / 100
pe = (0.95 * 0.95) + (0.05 * 0.05)
print(po, round((po - pe) / (1 - pe), 2))
```
- [ ] 0.9 0.9 :: Kappa trừ đi phần trùng do may.
- [x] 0.9 -0.05 :: Tệ hơn cả bấm bừa! Hai người **không bao giờ** đồng ý về câu nào là "không đạt". Con số 90% che mất điều đó.
- [ ] 0.9 0.5 :: Tính lại: pe là 0,905.
:::

# 8. Bài tập
> Bài cuối là thuật toán từ 1979, vẫn dùng tới hôm nay.

:::baitap kappa phien-ban-bo dawid-skene
:::

# 9. Kiểm tra
> Nhớ đề thi thử quá dễ.

:::giaithich giai-thich
Bạn dựng bộ câu hỏi đánh giá cho một chatbot thế nào để tin được vào điểm số của nó?
- Lấy câu hỏi từ log thật, không tự nghĩ ra, và có cả câu phải từ chối.
- Chia tầng, lấy thêm ở nhóm hiếm mà quan trọng, rồi cân lại khi tính điểm chung.
- Hai người gán nhãn độc lập, đo kappa, thấp thì sửa tiêu chí chấm.
- Có phiên bản, có phần để dành không nhìn khi sửa prompt, và thêm mỗi lỗi thật thành một câu mới.
:::

:::hoi kt-1 tay
Phát hiện 3 đáp án vàng bị sai. Làm gì?
- [ ] Sửa im lặng :: Tuần sau điểm tăng 2% và cả nhóm tưởng prompt mới có tác dụng.
- [x] Sửa, tăng phiên bản, và chạy lại **cả hệ thống cũ** trên bộ mới :: Chỉ so điểm trong cùng một phiên bản.
- [ ] Để nguyên cho nhất quán :: Nhất quán trong cái sai.
:::
