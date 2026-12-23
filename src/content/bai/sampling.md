---
title: Sampling, chọn từ tiếp theo
phase: 7
order: 11
summary: Cùng một model, đổi vài con số thì từ máy móc thành sáng tạo, rồi thành nói nhảm. Temperature, top-k, top-p.
pattern: bóp méo phân phối, cắt đuôi, rồi rút
needs: [mini-gpt]
mainTask: lay-mau-llm
lab:
  id: sampling
  title: Bóp phân phối
  text: Kéo nhiệt độ và ngưỡng, xem cột nào cao lên, cột nào biến mất.
sources:
  - "The Curious Case of Neural Text Degeneration | https://arxiv.org/abs/1904.09751 | Bài báo top-p, vì sao luôn chọn cao nhất thì dở"
  - "Hierarchical Neural Story Generation | https://arxiv.org/abs/1805.04833 | Top-k sampling"
---

# 1. Luôn chọn từ hay nhất
> Nghe hợp lý. Kết quả thì không.

:::hoi doan-1 tay
Bảo LLM kể chuyện, mỗi bước lấy đúng từ có xác suất cao nhất. Kết quả thường thế nào?
- [ ] Câu chuyện hay nhất có thể, vì từ nào cũng là từ tốt nhất ở vị trí đó :: Con người không viết như vậy.
- [x] Nhạt, và sau vài câu thì lặp đi lặp lại một đoạn :: Người viết thật thường xuyên chọn từ ít ngờ tới. Lúc nào cũng chọn từ dễ đoán nhất thì ra văn không ai muốn đọc.
- [ ] Nói nhảm :: Nói nhảm là khi rút quá ngẫu nhiên.
:::

:::hoi nhac-1 tay
Nhắc bài Hàm loss. Nhân mọi logits với 2 rồi mới softmax thì phân phối thay đổi thế nào?
- [x] Nhọn hơn: lớp cao càng cao :: Chia cho nhiệt độ 0,5 chính là nhân với 2.
- [ ] Không đổi :: Cộng hằng số mới không đổi, nhân thì đổi.
- [ ] Phẳng hơn: các lớp thấp được kéo lên gần lớp cao :: Phẳng hơn là khi chia nhỏ đi.
:::

# 2. Chọn món ở quán quen
> Gọi mãi một món thì chán. Nhắm mắt chỉ bừa thì có ngày gặp món sầu riêng xào mực.

Cách khôn ngoan: gạch bỏ những món chắc chắn không ăn nổi, rồi chọn ngẫu nhiên trong số còn lại, món thích hơn thì có cơ hội nhiều hơn.

Thử với mô hình thật. Kéo nhiệt độ về 0,1, viết tiếp vài dòng, rồi kéo lên 2:

:::khung KieuSinh
:::

# 3. Ba núm vặn
> Áp dụng theo đúng thứ tự này.

## Tính tay một lần

Model đưa điểm cho ba token: A = 2, B = 1, C = 0.

| Nhiệt độ | Điểm chia nhiệt độ | A | B | C |
|---|---|---|---|---|
| 0,5 | 4 / 2 / 0 | 87% | 12% | 2% |
| 1 | 2 / 1 / 0 | 67% | 24% | 9% |
| 2 | 1 / 0,5 / 0 | 51% | 31% | 19% |

Nhiệt độ thấp thì kẻ dẫn đầu ăn gần hết. Nhiệt độ cao thì san đều.

**Top-p = 0,9 ở nhiệt độ 1:** xếp từ cao xuống, cộng dồn: A là 67%, chưa đủ. Thêm B là 91%, đủ 90%, dừng. Bỏ C. Chuẩn hóa lại: A còn 73%, B còn 27%.

Lấy luôn token cao nhất gọi là **greedy**. Nghe hợp lý nhưng văn bản viết ra hay bị lặp đi lặp lại, vì một khi đã lặp thì việc lặp tiếp càng có xác suất cao.


**1. Nhiệt độ** $\tau$:

$$
p_i = \frac{e^{z_i / \tau}}{\sum_j e^{z_j / \tau}}
$$

$z_i$ là điểm thô (logit) của token thứ $i$, $p_i$ là xác suất được chọn. $\tau \to 0$ là luôn lấy cao nhất. $\tau = 1$ là đúng những gì model nghĩ. $\tau > 1$ là liều hơn.

**2. Top-k**: chỉ giữ $k$ token cao nhất. Vấn đề: sau "Thủ đô của Pháp là" thì $k = 50$ quá rộng, sau "Tôi thích" thì $k = 50$ quá hẹp.

**3. Top-p** (nucleus): giữ nhóm nhỏ nhất có tổng xác suất đạt $p$. Model chắc chắn thì nhóm co lại còn một từ, phân vân thì nhóm nở ra.

**Vì sao phải cắt đuôi?** Bảng 100 nghìn token, mỗi token vô lý chỉ có xác suất một phần triệu, nhưng cộng lại thành 5 tới 10%. Viết 100 từ thì gần như chắc chắn trượt chân vài lần, và mỗi lần trượt kéo cả đoạn sau đi theo.

**Đặt bao nhiêu?**

| Việc | Nhiệt độ | Top-p |
| --- | --- | --- |
| Trích xuất, phân loại, code | 0 tới 0,3 | 1 |
| Trả lời câu hỏi | 0,3 tới 0,7 | 0,9 |
| Viết sáng tạo | 0,8 tới 1,1 | 0,95 |

Đây là điểm bắt đầu, không phải chân lý. Một số API mới còn không cho chỉnh nữa. Hãy đo trên việc của bạn.

:::hoi vi-sao tay
Đặt nhiệt độ bằng 0, gọi API hai lần với cùng prompt, vẫn ra hai câu hơi khác nhau. Vì sao?
- [ ] API cố tình thêm ngẫu nhiên :: Không phải.
- [x] Phép cộng số thực song song trên GPU cho kết quả lệch ở chữ số cuối, hai token gần bằng điểm thì đổi chỗ :: Thêm nữa, yêu cầu của bạn được gộp batch với người khác nên thứ tự cộng mỗi lần một khác. Đừng xây hệ thống dựa trên giả định "nhiệt độ 0 thì luôn giống nhau".
- [ ] Model học thêm một chút từ lần gọi thứ nhất, nên tới lần gọi thứ hai thì các xác suất đã hơi khác đi so với lúc trước :: Trọng số không đổi khi chạy.
:::

# 4. Bóp, cắt, chuẩn hóa lại
> Bảy token ứng viên với điểm số cho trước.

:::thuat khoa=lay-mau-llm
## Nhiệt độ rồi top-p
goi: chon(z, nhiet, top_p)
nhap: z = [4, 3.2, 2.5, 1, 0.5, 0, -1] :: Logits
nhap: nhiet = 1 :: Nhiệt độ
nhap: top_p = 0.9 :: Ngưỡng top-p
mau: Lạnh | nhiet=0.4
mau: Nóng | nhiet=2.5
mau: Model rất chắc chắn | z=[9, 2, 1.5, 1, 0.5, 0, -1]
kiem: 2 <= len(z) <= 10 and max(map(abs, z)) <= 20 and 0.1 <= nhiet <= 5 and 0 < top_p <= 1 :: 2 tới 10 logits, nhiệt độ 0,1 tới 5, top-p tới 1.
ve: cot [round(100 * v, 1) for v in p] | sang=[i] if i is not None else [] | xong=giu | bo=[k for k in range(len(p)) if cat and k not in giu] | ten=Xác suất (%), đã xếp giảm dần
bien: i, tong
---
from math import exp
#%%
def chon(z, nhiet, top_p):
    p, giu, i, tong, cat = [0] * len(z), [], None, 0, False
    z = sorted(z, reverse=True)
    s = [v / nhiet for v in z]
    e = [exp(v - max(s)) for v in s]
    p = [round(v / sum(e), 4) for v in e]  #= Chia cho nhiệt độ rồi softmax  #: Nhiệt độ {nhiet}: token đầu được {p[0]:.0%}.
    for i in range(len(p)):  #= Đi từ token cao nhất xuống
        giu.append(i)
        tong = round(tong + p[i], 4)
        if tong >= top_p:  #= Cộng dồn tới khi đủ ngưỡng thì dừng  #: Giữ token {i}, tổng {tong:.0%}. || Đã đủ {top_p:.0%}, cắt hết phần sau. || Chưa đủ, giữ thêm.
            break
    i, cat = None, True
    p = [round(v / tong, 4) if k in giu else 0 for k, v in enumerate(p)]  #= Chia lại cho tổng bằng 1, rồi mới rút ngẫu nhiên  #: Còn {len(giu)} ứng viên trên {len(z)}. Xác suất được chia lại.
    return p
:::

# 5. Tự code: hàm sampling đầy đủ
> Đúng thứ tự các bước như trong thư viện thật.

:::code lay-mau-llm
:::

# 6. Trong AI: cái đuôi nguy hiểm tới mức nào
> Mô phỏng: mỗi bước có một chút rủi ro, viết dài thì sao?

:::chay cai_duoi.py
import numpy as np
r = np.random.default_rng(0)
V = 50_000
z = np.concatenate([[8, 7, 6.5, 6, 5.5, 5], r.normal(-5, 1, V - 6)])  #: 6 từ hợp lý có điểm cao, 49 994 từ vô lý có điểm rất thấp.
def pp(z, nhiet=1.0, k=V, p=1.0):  #: Từ điểm thô ra xác suất, qua ba núm vặn.
    s = z / nhiet
    e = np.exp(s - s.max())
    q = e / e.sum()
    thu_tu = np.argsort(-q)[:k]  #: Top-k: chỉ giữ `k` token cao nhất.
    don = np.cumsum(q[thu_tu])
    thu_tu = thu_tu[:np.searchsorted(don, p) + 1]  #: Top-p: cắt ngay khi tổng cộng dồn chạm `p`.
    ra = np.zeros(V)
    ra[thu_tu] = q[thu_tu]
    return ra / ra.sum()  #: Chia lại cho tổng bằng 1.
cach = {
    "rút thẳng": {},
    "nhiệt độ 1.3": dict(nhiet=1.3),
    "nhiệt độ 0.7": dict(nhiet=0.7),
    "top-k 50": dict(k=50),
    "top-p 0.9": dict(p=0.9),
}
for ten, kw in cach.items():
    q = pp(z, **kw)
    xau = q[6:].sum()  #: Tổng xác suất của mọi từ vô lý. Từng từ thì rất nhỏ, nhưng có gần 50 nghìn từ.
    H = -(q[q > 0] * np.log2(q[q > 0])).sum()  #: Entropy. `2 ** H` đọc là "phân vân như giữa mấy từ".
    dinh = 1 - (1 - xau) ** 200  #: Viết 200 từ thì xác suất dính ít nhất một từ vô lý.
    print(f"{ten:13} mỗi bước {xau:6.2%} ra từ vô lý, viết 200 từ thì {dinh:6.1%} dính ít nhất một, đa dạng {2 ** H:6.1f} từ")
:::

# 7. Lỗi hay gặp
> Tham số nào cũng vặn cùng lúc thì không biết cái nào có tác dụng.

:::hoi loi-1
Nhiệt độ 0. In ra gì?
```
import math
z = [2.0, 1.0]
try:
    print([math.exp(v / 0) for v in z])
except ZeroDivisionError:
    print("lỗi")
```
- [x] lỗi :: Nhiệt độ 0 phải viết riêng thành argmax. Với NumPy thì tệ hơn: nó ra inf rồi nan, không báo lỗi.
- [ ] [1.0, 0.0] :: Đó là điều ta mong muốn, nhưng phải tự viết.
- [ ] [inf, inf] :: Python báo lỗi khi chia cho 0.
:::

:::hoi loi-2 tay
Dùng LLM trích xuất số tiền trong hóa đơn, nhiệt độ 1,2. Đôi lúc nó ra số không có trong hóa đơn. Sửa gì trước?
- [ ] Đổi sang model lớn hơn :: Có thể cần, nhưng chưa phải bước đầu.
- [x] Hạ nhiệt độ về gần 0 :: Việc có một đáp án đúng thì không cần sáng tạo. Sau đó mới tới ràng buộc đầu ra và kiểm tra lại với văn bản gốc.
- [ ] Tăng top-p :: Càng cho phép nhiều lựa chọn xấu hơn.
:::

# 8. Bài tập
> Bài cuối là beam search, dùng nhiều trong dịch máy.

:::baitap phat-lap min-p beam-search
:::

# 9. Kiểm tra
> Nhớ cách chọn món ở quán quen.

:::giaithich giai-thich
Temperature và top-p làm gì với phân phối của token tiếp theo? Khi nào nên để thấp?
- Temperature chia logits trước softmax: thấp thì nhọn, gần như luôn chọn từ cao nhất; cao thì phẳng.
- Top-p giữ nhóm từ nhỏ nhất có tổng xác suất đạt ngưỡng, bỏ cái đuôi vô lý.
- Sau khi cắt thì chia lại cho tổng bằng 1 rồi rút ngẫu nhiên.
- Việc có một đáp án đúng như trích xuất hay code thì để thấp, viết sáng tạo thì để cao hơn.
:::

:::hoi kt-1 tay
Xác suất 0,5 0,3 0,15 0,05, top-p 0,75. Giữ mấy token?
- [ ] 1 :: 0,5 chưa đủ 0,75.
- [x] 2 :: 0,5 + 0,3 = 0,8, vừa vượt ngưỡng thì dừng.
- [ ] 3 :: Đã đủ từ token thứ hai.
:::
