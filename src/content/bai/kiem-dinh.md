---
title: Kiểm định giả thuyết và p-value
phase: 4
order: 15
summary: Khác biệt này là thật hay do may rủi? Xáo trộn nhãn, đếm lại, và biết p-value không nói điều gì.
pattern: giả sử không có gì, rồi xem dữ liệu có lạ không
needs: [lay-mau]
mainTask: kiem-dinh-hoan-vi
lab:
  id: kiem-dinh
  title: Kiểm định bằng cách xáo nhãn
  text: Xáo tên hai nhóm nhiều lần, đếm xem may rủi tạo ra chênh lệch lớn tới đâu.
videos:
  - "0oc49DyA3hU | Hypothesis Testing and The Null Hypothesis, Clearly Explained!!! | StatQuest with Josh Starmer | Cả video | Giả thuyết không là gì, vì sao ta chỉ bác bỏ chứ không chứng minh. | \"Không bác bỏ được\" khác \"đã chứng minh là bằng nhau\" thế nào?"
  - "vemZtEM63GY | p-values: What they are and how to interpret them | StatQuest with Josh Starmer | Cả video | Cách đọc p-value và hai kiểu sai lầm. | p = 0,03 có nghĩa là khả năng giả thuyết sai là 97% không?"
sources:
  - "The ASA Statement on p-Values | https://www.tandfonline.com/doi/full/10.1080/00031305.2016.1154108 | Hội thống kê Mỹ nói rõ p-value không phải là gì"
---

# 1. Bà uống trà
> Một bà nói chỉ nếm là biết sữa hay trà được rót trước.

:::hoi doan-1 tay
Cho bà thử 8 tách, 4 tách mỗi loại, bà đoán đúng hết. Nếu bà chỉ đoán bừa thì khả năng đúng hết là 1/70. Kết luận hợp lý?
- [ ] Chắc chắn bà nếm được :: Đoán bừa vẫn có cơ hội 1/70.
- [x] Đoán bừa mà đúng hết thì hiếm lắm, nên nghiêng về việc bà nếm được thật :: Đây là kiểm định đầu tiên trong lịch sử, năm 1935. Lập luận: giả sử không có tài năng gì, rồi hỏi kết quả này lạ tới mức nào.
- [ ] Không kết luận được gì cả, vì chỉ có 8 tách trà, và chuyện hiếm tới đâu thì vẫn luôn có thể xảy ra :: Ta không chắc 100%, nhưng có cơ sở để nghiêng.
:::

:::hoi nhac-1 tay
Nhắc bài Lấy mẫu. Khoảng 95% của chênh lệch là [-1%, +6%]. Nghĩa là gì?
- [x] Chênh lệch thật có thể bằng 0, chưa đủ cơ sở nói bên nào hơn :: Khoảng có chứa 0.
- [ ] Bên mới chắc chắn hơn 2,5%, vì đó là điểm nằm chính giữa của khoảng :: Đó chỉ là điểm giữa của khoảng.
- [ ] Bên mới kém hơn :: Khoảng nghiêng về phía dương, nhưng chưa loại được 0.
:::

# 2. Suy đoán vô tội
> Tòa án bắt đầu bằng "bị cáo vô tội", rồi xem bằng chứng có khó tin không.

**Giả thuyết không ($H_0$)** là "không có gì xảy ra": hai prompt như nhau, thuốc không có tác dụng, bà uống trà đoán bừa.

Ta không chứng minh $H_0$ sai. Ta chỉ hỏi: **nếu $H_0$ đúng, dữ liệu như thế này có hiếm không?** Hiếm quá thì không tin $H_0$ nữa. Không hiếm thì... chưa đủ bằng chứng, chứ không phải $H_0$ đúng.

# 3. p-value
> Một câu định nghĩa, và ba câu hay hiểu sai.

## Tính tay một lần: bà uống trà

Một bà nói mình phân biệt được trà đổ sữa trước hay sau. Cho bà 8 tách, 4 tách mỗi loại, bà đoán đúng cả 8.

Giả thuyết không: bà đoán bừa. Có bao nhiêu cách chọn 4 tách trong 8? Là 70 cách. Chỉ **một** cách đúng hết. Vậy nếu đoán bừa, xác suất đúng hết là 1/70 ≈ **1,4%**.

Con số 1,4% đó chính là **p-value**. Nó nhỏ, nên hoặc bà có tài thật, hoặc vừa xảy ra một chuyện khá hiếm. Đa số người chọn tin cách giải thích thứ nhất.

Ba bước này là khuôn chung của mọi kiểm định:
1. Giả sử không có gì đặc biệt.
2. Tính xem dưới giả sử đó, kết quả như đã thấy **hoặc lệch hơn** dễ xảy ra tới đâu.
3. Quá hiếm thì bỏ giả sử.

**Thử nhiều lần thì phải cẩn thận.** Thử 20 prompt chẳng khác gì nhau với mức 5%, trung bình sẽ có **một** cái "có ý nghĩa thống kê" chỉ nhờ may rủi. Cách sửa đơn giản nhất (*Bonferroni*): thử m lần thì đòi p nhỏ hơn 0,05/m.


> **p-value** là xác suất thấy kết quả lệch **ít nhất bằng** thế này, nếu giả thuyết không là đúng.

$$
p = P(\text{lệch ít nhất như đã thấy} \mid H_0)
$$

Để ý dấu gạch đứng: nó là xác suất của **dữ liệu** khi biết giả thuyết. Bài Bayes đã cảnh báo về việc đảo ngược hai vế này.

p-value **không** phải là:

- xác suất $H_0$ đúng,
- xác suất kết quả do may rủi,
- độ lớn của khác biệt. Với một triệu mẫu, khác biệt 0,01% vô nghĩa vẫn có p rất nhỏ.

**Hai kiểu sai.** Báo có trong khi không có (dương tính giả, tỉ lệ $\alpha$, thường chọn 5%). Báo không trong khi có (âm tính giả). Mẫu càng ít thì kiểu thứ hai càng nhiều.

:::hoi vi-sao tay
Thử 20 prompt, mỗi prompt so với bản gốc ở mức 5%. Không prompt nào thật sự tốt hơn. Khả năng có ít nhất một cái "có ý nghĩa thống kê"?
- [ ] 5% :: Đó là cho một lần so.
- [x] 64% :: 1 - 0,95²⁰. Thử đủ nhiều thì thế nào cũng "tìm thấy" gì đó. Gọi là p-hacking khi cố tình, và là lỗi phổ biến khi vô tình.
- [ ] 100% :: Vẫn còn 36% không cái nào trúng.
:::

# 4. Xáo nhãn
> Nếu hai nhóm như nhau, đổi tên cho nhau cũng chẳng sao.

:::thuat khoa=kiem-dinh-hoan-vi
## Kiểm định hoán vị
goi: kiem(a, b, lan)
nhap: a = [7, 8, 6, 9, 8] :: Nhóm A
nhap: b = [5, 6, 4, 7, 5] :: Nhóm B
nhap: lan = 40 :: Số lần xáo
mau: Không khác gì mấy | a=[6, 7, 5, 8, 6] | b=[5, 8, 6, 7, 6]
mau: Rất ít dữ liệu | a=[9, 8] | b=[4, 5]
kiem: 2 <= len(a) <= 8 and 2 <= len(b) <= 8 and 5 <= lan <= 60 :: Mỗi nhóm 2 tới 8 số, từ 5 tới 60 lần xáo.
ve: day tat | vung=(0, len(a) - 1) | ten=Các ô sáng đang được gọi là nhóm A
ve: cot cot | sang=[o] if o is not None else [] | vung=(moc, 11) | ten=Đếm chênh lệch sau mỗi lần xáo. Vùng sáng: lệch ít nhất như thật
bien: that, d, hon, p
---
import random
#%%
def kiem(a, b, lan):
    r, tat, cot, o, d, hon, p = random.Random(0), a + b, [0] * 12, None, None, 0, None
    lech = lambda x: abs(round(sum(x[:len(a)]) / len(a) - sum(x[len(a):]) / len(b), 3))
    that = lech(tat)
    rong = max(that * 1.25, 0.5) / 12
    moc = min(11, int(that / rong + 1e-9))  #= Đo chênh lệch thật giữa hai nhóm  #: Chênh lệch thật là {that}. Nếu hai nhóm như nhau thì tên nhóm chỉ là nhãn dán, xáo cũng không sao.
    for t in range(lan):  #= Lặp lại nhiều lần
        r.shuffle(tat)  #= Xáo trộn, chia lại thành hai nhóm
        d = lech(tat)
        o = min(11, int(d / rong + 1e-9))
        cot[o] += 1
        hon += d >= that - 1e-9  #= Đếm nếu lệch ít nhất như thật  #: Lần {t + 1}: chênh lệch {d}, {"ít nhất bằng thật, đếm thêm một." if d >= that - 1e-9 else "nhỏ hơn thật."}
    p = round((hon + 1) / (lan + 1), 3)  #= Tỉ lệ đó là p-value  #: {hon} trên {lan} lần may rủi tạo ra chênh lệch lớn như vậy. p ≈ {p}.
    return p
:::

Vì sao cộng 1 ở cả tử và mẫu? Vì cách chia thật cũng là một trong các cách xáo. Nhờ vậy p không bao giờ bằng đúng 0.

# 5. Tự code: kiểm định hoán vị
> Không cần bảng tra, không cần giả định hình chuông.

:::code kiem-dinh-hoan-vi
:::

# 6. Trong AI: hai mô hình trên cùng bộ test
> Chỉ những câu hai mô hình trả lời khác nhau mới cho biết điều gì.

:::chay mcnemar.py
from math import comb  #: `comb(n, i)` là số cách chọn i thứ trong n thứ.

def mcnemar(chi_a, chi_b):  #: Chỉ nhận những câu mà hai mô hình trả lời **khác nhau**.
    """chi_a: số câu chỉ A đúng. chi_b: số câu chỉ B đúng. Như nhau thì mỗi câu là một lần tung đồng xu."""
    n, k = chi_a + chi_b, min(chi_a, chi_b)  #: Tổng số câu khác nhau, và bên thắng ít hơn.
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)  #: Nếu hai mô hình ngang nhau thì mỗi câu khác nhau giống một lần tung đồng xu. Cộng xác suất mọi trường hợp lệch bằng hoặc hơn thế, nhân 2 vì lệch bên nào cũng tính. `min(1.0, ...)` vì nhân đôi có thể vượt 1.

for a, b in ((12, 15), (5, 22), (50, 77), (1, 2)):  #: 12 với 15 thì chưa nói lên gì. 5 với 22 thì rất khó là may rủi. 1 với 2 thì quá ít dữ liệu.
    print(f"chỉ A đúng {a:3}, chỉ B đúng {b:3}: p = {mcnemar(a, b):.4f}")
:::

Hai mô hình cùng đúng 900 câu thì 900 câu đó không giúp gì cho việc so sánh. Kiểm định McNemar chỉ nhìn vào phần khác nhau.

# 7. Lỗi hay gặp
> Có ý nghĩa thống kê khác với có ý nghĩa.

:::hoi loi-1 tay
"Mỗi tối xem p-value, khi nào dưới 0,05 thì dừng thí nghiệm và công bố." Vấn đề?
- [ ] Không sao, càng theo dõi sát càng tốt :: Mỗi lần xem là một lần tung xúc xắc.
- [x] Xem càng nhiều lần thì tỉ lệ báo nhầm vượt xa 5% :: p-value lên xuống liên tục, thế nào cũng có lúc chạm 0,05. Phải chốt cỡ mẫu trước, hoặc dùng cách kiểm định thiết kế riêng cho việc xem liên tục.
- [ ] Phải đợi dưới 0,01 :: Hạ ngưỡng chỉ làm chậm lại, không chữa gốc.
:::

:::hoi loi-2 tay
p = 0,4 khi so mô hình mới với cũ trên 50 câu. Báo cáo viết "hai mô hình tương đương". Sửa thế nào?
- [ ] Viết đúng rồi, p lớn hơn 0,05 chính là bằng chứng cho thấy hai mô hình bằng nhau :: Không tìm thấy khác với không có.
- [x] "Chưa đủ dữ liệu để kết luận", kèm khoảng tin cậy của chênh lệch :: 50 câu thì chỉ phát hiện được chênh lệch rất lớn. Khoảng tin cậy cho người đọc thấy ta đang mù mờ tới mức nào.
- [ ] "Mô hình cũ tốt hơn" :: Dữ liệu cũng không nói vậy.
:::

# 8. Bài tập
> Bài cuối là thứ mọi báo cáo so nhiều mô hình đều cần.

:::baitap doan-bua-hay-that mcnemar-tu-dap-an holm
:::

# 9. Kiểm tra
> Thử giải thích p-value mà không dùng chữ "may rủi".

:::giaithich giai-thich
p = 0,02 nghĩa chính xác là gì? Nó không cho biết điều gì?
- Nếu thật ra không có khác biệt, chỉ 2% trường hợp thấy lệch từ mức này trở lên.
- Nó không phải xác suất giả thuyết không là đúng.
- Nó không cho biết khác biệt lớn hay nhỏ.
- Nên báo cáo kèm độ lớn của chênh lệch và khoảng tin cậy.
:::

:::hoi kt-1 tay
Tăng cỡ mẫu lên rất lớn thì điều gì chắc chắn xảy ra?
- [ ] p-value luôn lớn lên theo số mẫu, nên càng khó kết luận hơn :: Ngược lại, nếu có khác biệt thật.
- [x] Khác biệt nhỏ xíu cũng thành "có ý nghĩa thống kê" :: Khi đó hãy hỏi câu quan trọng hơn: khác biệt đó có đáng tiền không?
- [ ] Mẫu hết bị lệch :: Lệch vì cách chọn thì vẫn lệch.
:::
