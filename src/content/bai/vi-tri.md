---
title: Dạy attention biết thứ tự
phase: 7
order: 7
summary: Attention không biết từ nào đứng trước. Từ sóng sin tới RoPE, cách mọi LLM ngày nay đánh số chỗ ngồi.
pattern: đưa vị trí vào vector, sao cho khoảng cách dễ đọc ra
needs: [multi-head, bien-doi]
mainTask: rope
lab:
  id: vi-tri
  title: Xoay vector theo vị trí
  text: Hai từ cách nhau bao xa thì góc lệch bấy nhiêu, đứng ở đâu cũng vậy.
videos:
  - "o29P0Kpobz0 | Rotary Positional Embeddings: Combining Absolute and Relative | Efficient NLP | Cả video | Hình xoay vector làm RoPE dễ thấy hơn công thức. | Dịch cả câu đi 5 vị trí thì tích vô hướng giữa hai từ có đổi không?"
sources:
  - "RoFormer, Rotary Position Embedding | https://arxiv.org/abs/2104.09864 | Bài báo RoPE"
  - "Attention Is All You Need | https://arxiv.org/abs/1706.03762 | Mục 3.5, mã hóa vị trí bằng sin và cos"
---

# 1. Chó cắn người, người cắn chó
> Cùng ba từ, hai tin tức rất khác nhau.

:::hoi doan-1
Attention không có gì về vị trí. In ra gì?
```
import numpy as np
def attn(X):
    e = np.exp(X @ X.T); return e / e.sum(1, keepdims=True) @ X
cho, can, nguoi = np.eye(3)
a = attn(np.array([cho, can, nguoi]))
b = attn(np.array([nguoi, can, cho]))
print(np.allclose(a[0], b[2]))
```
- [x] True :: Vector mới của "chó" y hệt nhau dù nó đứng đầu hay cuối. Với attention thuần, câu chỉ là một **túi từ**.
- [ ] False :: Tổng có trọng số không quan tâm thứ tự các số hạng.
- [ ] Báo lỗi :: Shape khớp hết.
:::

:::hoi nhac-1 tay
Nhắc bài Biến đổi. Xoay cả hai vector cùng một góc thì dot product của chúng đổi không?
- [x] Không :: Góc giữa hai vector giữ nguyên. RoPE xây trên đúng sự thật này.
- [ ] Có, tăng gấp đôi :: Xoay không đổi độ dài, cũng không đổi góc giữa chúng.
- [ ] Chỉ đổi dấu :: Không đổi gì cả.
:::

# 2. Kim giờ, kim phút, kim giây
> Nhìn ba cây kim là biết thời điểm, dù mỗi kim chỉ quay vòng vòng.

Kim giây quay nhanh, phân biệt được những lúc rất gần nhau. Kim giờ quay chậm, phân biệt được sáng với chiều. Ghép lại thì mỗi thời điểm trong ngày có một hình riêng.

Mã hóa vị trí dùng đúng ý đó: nhiều "kim" quay với tốc độ khác nhau, mỗi vị trí trong câu là một thời điểm.

Hay hơn nữa: muốn biết hai thời điểm cách nhau bao lâu thì chỉ cần nhìn **góc lệch** giữa hai mặt đồng hồ, không cần biết là mấy giờ.

# 3. Ba thế hệ
> Cộng vào, học lấy, rồi xoay.

## Vấn đề

Attention là trung bình có trọng số, mà trung bình thì **không biết thứ tự**. "Chó cắn người" và "người cắn chó" đưa vào đúng ba vector giống nhau, chỉ đổi chỗ, nên mỗi từ nhận về kết quả y hệt. Mặt nạ nhân quả có giúp chút ít, nhưng vẫn không phân biệt được "ngay trước tôi" với "trước tôi 5 chỗ".

Phải nhét thông tin vị trí vào đâu đó. Sao không cộng thẳng số thứ tự 1, 2, 3...? Vì câu dài 1000 thì số 1000 to hơn mọi con số khác trong vector, làm lu mờ nghĩa của từ.

## Tính tay một lần: xoay

Lấy vector $(1, 0)$, và mỗi vị trí xoay thêm 30°:

| Vị trí | Góc | Sau khi xoay |
|---|---|---|
| 0 | 0° | (1; 0) |
| 1 | 30° | (0,87; 0,5) |
| 2 | 60° | (0,5; 0,87) |
| 3 | 90° | (0; 1) |

Dot product giữa vị trí 0 và 1: 0,87. Giữa vị trí 2 và 3: $0{,}5 \times 0 + 0{,}87 \times 1 = 0{,}87$. **Bằng nhau**, vì cả hai cặp đều cách nhau một bước. Giữa 0 và 2, cách hai bước: 0,5.

Vậy điểm số chỉ phụ thuộc vào khoảng cách, đúng thứ ta cần.


**1. Sóng sin** (Transformer gốc 2017), cộng vào embedding:

$$
P_{t, 2i} = \sin(t \cdot \omega_i) \qquad P_{t, 2i+1} = \cos(t \cdot \omega_i) \qquad \omega_i = 10000^{-2i/d}
$$

$t$ là vị trí của token trong câu, $i$ là số thứ tự của cặp số trong vector, $d$ là chiều dài vector. $\omega_i$ (đọc là "omega") là tốc độ quay của cặp thứ $i$: cặp đầu quay nhanh như kim giây, cặp sau chậm dần như kim giờ.

**2. Học lấy** (GPT-2): một bảng embedding thứ hai, mỗi vị trí một hàng. Đơn giản, nhưng vị trí 1 025 thì không có hàng nào.

**3. RoPE**, dùng trong hầu hết LLM ngày nay: không cộng gì cả, mà **xoay** query và key. Chia vector thành từng cặp số, cặp thứ $i$ xoay góc $t \cdot \omega_i$:

$$
\begin{bmatrix} q_1' \\ q_2' \end{bmatrix} = \begin{bmatrix} \cos t\omega & -\sin t\omega \\ \sin t\omega & \cos t\omega \end{bmatrix} \begin{bmatrix} q_1 \\ q_2 \end{bmatrix}
$$

Điều kỳ diệu: query ở vị trí $m$ nhân key ở vị trí $n$ chỉ còn phụ thuộc vào $m - n$:

$$
q_m' \cdot k_n' = q \cdot R\big((n - m)\,\omega\big)\, k
$$

$R(\cdot)$ là phép quay một góc. Vị trí $m$ và $n$ không còn xuất hiện riêng lẻ, chỉ còn hiệu của chúng. "Từ đứng trước tôi 2 chỗ" có cùng một dấu hiệu ở mọi nơi trong câu. RoPE không thêm tham số nào, và không đụng tới value.

**Kéo dài context**: model train với 8 nghìn token muốn đọc 128 nghìn thì cho kim quay chậm lại (giảm $\omega$) rồi fine-tune thêm một chút.

:::hoi vi-sao tay
Vì sao xoay Q và K mà không xoay V?
- [x] Vị trí chỉ nên ảnh hưởng tới việc **nhìn ai**, không nên làm méo **nội dung** lấy về :: Xoay V thì cùng một từ ở hai chỗ sẽ đưa ra hai nội dung khác nhau.
- [ ] Để tiết kiệm phép tính, vì xoay cả ba thì chậm hơn một phần ba mà kết quả gần như không khác gì :: Xoay thêm V cũng rất rẻ.
- [ ] V không chia được thành cặp :: Chia được như Q và K.
:::

# 4. Xoay và đo góc
> Query và key giống hệt nhau, đặt ở hai vị trí. Điểm chỉ phụ thuộc khoảng cách.

:::thuat khoa=rope
## RoPE hai chiều
goi: xoay(m, n, w)
nhap: m = 2 :: Vị trí của query
nhap: n = 5 :: Vị trí của key
nhap: w = 0.4 :: Tốc độ quay của kim
mau: Dời cả hai đi 6 chỗ | m=8 | n=11
mau: Cùng vị trí | m=4 | n=4
mau: Kim quay chậm | w=0.05
kiem: 0 <= m <= 20 and 0 <= n <= 20 and 0 <= w <= 2 :: Vị trí từ 0 tới 20, tốc độ tới 2.
ve: mui [[*q, "q"], [*k, "k"]] | khung=1.3 | ten=Query và key sau khi xoay
ve: duong {"điểm theo khoảng cách": diem} | ten=Điểm q · k nếu key đứng cách 0, 1, 2... chỗ
bien: goc_q, goc_k, tich
---
from math import cos, sin
#%%
def xoay(m, n, w):
    q, k, diem, tich, goc_q, goc_k = [1, 0], [1, 0], [], None, 0, 0
    goc_q = round(m * w, 2)
    q = [round(cos(m * w), 3), round(sin(m * w), 3)]  #= Xoay query theo vị trí của nó  #: Query ở vị trí {m}, xoay {m} × {w} = {goc_q} radian.
    goc_k = round(n * w, 2)
    k = [round(cos(n * w), 3), round(sin(n * w), 3)]  #= Xoay key theo vị trí của nó  #: Key ở vị trí {n}, xoay {goc_k} radian.
    tich = round(q[0] * k[0] + q[1] * k[1], 3)  #= Dot product chỉ còn phụ thuộc góc lệch  #: q · k = cos({goc_k} - {goc_q}) = {tich}. Dời cả hai đi bao nhiêu chỗ thì số này cũng không đổi.
    for s in range(21):  #= Thử mọi khoảng cách
        diem.append(round(cos(s * w), 3))  #: Cách {s} chỗ thì điểm là {diem[-1]}.
    return tich  #: Một kim quay thì lặp lại sau một vòng. Vì vậy cần nhiều cặp số với tốc độ khác nhau.
:::

# 5. Tự code: RoPE
> Đúng đoạn code nằm trong các LLM mở.

:::code rope
:::

# 6. Trong AI: không có vị trí thì không làm nổi gì
> Bài toán: chép lại từ đứng ngay trước mình. Dễ, nếu biết ai đứng trước.

:::chay can_vi_tri.py
import numpy as np
def softmax(s):
    e = np.exp(s - s.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)
def che(s):  #: Che tương lai.
    return np.where(np.triu(np.ones(s.shape, bool), 1), -np.inf, s)
def rope(x, w, dau=0):  #: Xoay từng cặp số của mỗi token, góc tỉ lệ với vị trí.
    t = (dau + np.arange(len(x)))[:, None] * w  #: Bảng góc: mỗi token một hàng, mỗi cặp số một tốc độ quay.
    a, b = x[:, ::2], x[:, 1::2]  #: Cột chẵn và cột lẻ ghép thành từng cặp.
    y = np.empty_like(x)
    y[:, ::2] = a * np.cos(t) - b * np.sin(t)  #: Công thức xoay một điểm trên mặt phẳng.
    y[:, 1::2] = a * np.sin(t) + b * np.cos(t)
    return y
r = np.random.default_rng(0)
d, T = 32, 24
w = 1 / 100 ** (np.arange(0, d, 2) / d)  #: 16 tốc độ quay, từ nhanh tới chậm.
m = np.ones((T, d))  #: Mọi token có query và key **giống hệt nhau**. Khác biệt duy nhất là vị trí.
diem = rope(m, w) @ rope(m, w, 1).T  #: Key được xoay sẵn thêm một nấc, nên điểm cao nhất rơi vào "ngay trước tôi".
a = softmax(che(1.5 * diem))
chu = r.integers(0, 10, T)  #: 24 chữ số ngẫu nhiên. Việc cần làm: mỗi chỗ chép lại chữ số đứng trước.
du_doan = (a @ np.eye(10)[chu]).argmax(1)
print("chữ      :", *chu)
print("chép trước:", "·", *du_doan[1:])
print(f"có RoPE: đúng {(du_doan[1:] == chu[:-1]).mean():.0%}")
a0 = softmax(che(np.zeros((T, T))))  #: Không có vị trí thì mọi điểm bằng nhau, chú ý chia đều cho cả quá khứ.
doan0 = (a0 @ np.eye(10)[chu]).argmax(1)
print(f"không có vị trí: đúng {(doan0[1:] == chu[:-1]).mean():.0%}")
:::

# 7. Lỗi hay gặp
> Lỗi vị trí thường chỉ lộ ra với câu dài.

:::hoi loi-1 tay
Model dùng bảng vị trí học lấy, train với tối đa 512 token. Đưa vào 600 token thì sao?
- [ ] Chạy được nhưng kém hơn :: Không có hàng nào cho vị trí 512 trở đi.
- [x] Lỗi chỉ số nằm ngoài bảng :: Phải cắt bớt. RoPE thì chạy được về mặt kỹ thuật, nhưng ở khoảng cách chưa từng thấy lúc train thì chất lượng tụt mạnh.
- [ ] Tự mở rộng :: Không có gì tự mở rộng.
:::

:::hoi loi-2
Batch đệm ở **đầu** câu mà vẫn đánh số vị trí từ 0. In ra vị trí của từ "xin" ở hai câu?
```
cau = [["<đệm>", "<đệm>", "xin", "chào"], ["xin", "chào", "các", "bạn"]]
print([c.index("xin") for c in cau])
```
- [ ] [0, 0] :: Đó là điều model cần, nhưng code đánh số cả ô đệm.
- [x] [2, 0] :: Với vị trí học lấy hoặc cộng sin, cùng một câu cho kết quả khác nhau tùy lượng đệm. Phải tính vị trí chỉ trên token thật.
- [ ] [2, 1] :: Câu thứ hai không có đệm.
:::

# 8. Bài tập
> Bài cuối là một cách khác, đơn giản đến bất ngờ.

:::baitap song-sin khoang-cach-toi-da alibi
:::

# 9. Kiểm tra
> Nhớ chiếc đồng hồ nhiều kim.

:::giaithich giai-thich
Vì sao Transformer cần thông tin vị trí? RoPE đưa vị trí vào bằng cách nào?
- Attention chỉ là tổng có trọng số nên đảo thứ tự các từ thì kết quả không đổi.
- RoPE xoay từng cặp số của query và key một góc tỉ lệ với vị trí.
- Dot product sau khi xoay chỉ phụ thuộc khoảng cách giữa hai từ.
- Các cặp quay nhanh chậm khác nhau để phân biệt cả gần lẫn xa.
:::

:::hoi kt-1 tay
RoPE thêm bao nhiêu tham số cho model 4 096 chiều?
- [x] 0 :: Góc xoay tính bằng công thức, không học.
- [ ] 4 096 :: Không có bảng nào.
- [ ] 4 096 × độ dài câu :: Đó là bảng vị trí học lấy.
:::
