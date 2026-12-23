---
title: Self-attention
phase: 7
order: 5
summary: Mỗi từ nhìn mọi từ khác, tự quyết định nghe ai bao nhiêu. Bốn dòng NumPy làm nên cả thời đại LLM.
pattern: so khớp, chuẩn hóa, lấy trung bình có trọng số
needs: [word-embedding, rnn, dot-product]
mainTask: self-attention
lab:
  id: self-attention
  title: Từng từ chia sự chú ý
  text: Tính điểm, qua softmax, trộn lại. Bật tắt mặt nạ nhân quả để thấy khác biệt.
videos:
  - "eMlx5fFNoYc | Attention in transformers, step-by-step - Deep Learning Chapter 6 | 3Blue1Brown | Cả video | Query, key, value có nghĩa gì, bằng hình rất rõ. | Vì sao phải che nửa trên của bảng?"
  - "PSs6nxngL6k | Attention for Neural Networks, Clearly Explained!!! | StatQuest with Josh Starmer | Nếu còn lúng túng với Q, K, V | Attention trong bài toán dịch, từng con số một. | Softmax ở đây để làm gì?"
sources:
  - "Attention Is All You Need | https://arxiv.org/abs/1706.03762 | Bài báo Transformer, mục 3.2"
  - "The Illustrated Transformer | https://jalammar.github.io/illustrated-transformer/ | Sơ đồ từng bước"
---

# 1. "Nó" là ai
> "Con mèo không chui qua cửa được vì **nó** quá béo."

:::hoi doan-1 tay
"Nó" là con mèo hay cái cửa? Đổi "béo" thành "hẹp" thì sao?
- [x] Con mèo. Đổi thành "hẹp" thì "nó" là cái cửa :: Để hiểu một từ, phải nhìn các từ khác, và **nhìn từ nào** lại tùy cả câu. Một vector cố định cho từ "nó" không làm được.
- [ ] Luôn là con mèo vì đứng trước :: Thử thay "hẹp" vào xem.
- [ ] Luôn là cái cửa vì đứng gần hơn :: Cửa thì không béo.
:::

:::hoi nhac-1 tay
Nhắc bài RNN. Hai điểm yếu của RNN mà Transformer nhắm vào?
- [x] Phải đọc lần lượt, và cả câu dồn vào một vector :: Attention cho mọi từ nhìn thẳng vào mọi từ, tất cả cùng một lúc.
- [ ] Quá nhiều tham số, quá nhiều lớp :: RNN thường nhỏ hơn Transformer.
- [ ] Không dùng được GPU, không có gradient :: Dùng được, chỉ là GPU phải chờ.
:::

# 2. Hỏi cả phòng họp
> Mỗi người có một câu hỏi, một tấm biển, và một tập tài liệu.

Bạn (từ "nó") hỏi: "Ai là danh từ, có thể béo?" Đó là **query**.

Mỗi người giơ biển ghi mình là ai: "tôi là con vật", "tôi là đồ vật". Đó là **key**.

Bạn so câu hỏi với từng tấm biển. Hợp nhiều thì lấy nhiều tài liệu của người đó, hợp ít thì lấy ít. Tài liệu là **value**.

Cả phòng làm việc đó cùng lúc. Sau một vòng, ai cũng hiểu vai trò của mình trong câu hơn.

# 3. Công thức nổi tiếng nhất của thập kỷ
> Bốn phép tính bạn đã biết: nhân ma trận, chia, softmax, nhân ma trận.

## Vấn đề

"Con mèo không chui qua khe được vì **nó** quá béo." Chữ "nó" là con mèo.
"Con mèo không chui qua khe được vì **nó** quá hẹp." Chữ "nó" là cái khe.

Embedding cho chữ "nó" cùng một vector ở cả hai câu. Muốn hiểu đúng thì vector của "nó" phải **lấy thêm thông tin** từ các từ khác trong câu. Attention là cách làm việc đó.

## Tính tay một lần

Ba từ, mỗi từ có key và value. Từ đang xét có query $q = (1, 0)$.

| Từ | Key | Value | $q \cdot k$ |
|---|---|---|---|
| mèo | (2, 0) | (10, 0) | 2 |
| khe | (0, 2) | (0, 10) | 0 |
| béo | (1, 1) | (5, 5) | 1 |

1. Chia $\sqrt{2} = 1{,}41$: ra 1,41 / 0 / 0,71.
2. Softmax: $e^{1{,}41} = 4{,}1$, $e^0 = 1$, $e^{0{,}71} = 2{,}0$. Tổng 7,1. Chia ra: **0,58 / 0,14 / 0,28**.
3. Trộn value: $0{,}58 \times (10, 0) + 0{,}14 \times (0, 10) + 0{,}28 \times (5, 5) = (7{,}2;\ 2{,}8)$.

Vector mới của từ đang xét giờ mang nhiều chất "mèo". Toàn bộ attention chỉ có ba bước này, làm cho mọi từ cùng lúc.

:::chay attention_tay.py
import numpy as np
q = np.array([1.0, 0.0])
K = np.array([[2.0, 0], [0, 2], [1, 1]])
V = np.array([[10.0, 0], [0, 10], [5, 5]])
diem = K @ q / 2 ** 0.5  #: Query so với từng key, chia căn của số chiều.
p = np.exp(diem) / np.exp(diem).sum()  #: Chia 100% sự chú ý.
print(p.round(2), (p @ V).round(1))  #: Trung bình có trọng số của các value. Khớp với bản tính tay.
:::


## Q, K, V lấy từ đâu ra

Ở ví dụ trên, query, key và value được cho sẵn. Trong model thật thì không ai cho cả. Mỗi từ chỉ có **một** vector duy nhất là embedding của nó. Ba vector kia được làm ra từ vector đó, bằng cách nhân với ba bảng số:

$$
Q = X W_Q \qquad K = X W_K \qquad V = X W_V
$$

- $X$ là bảng embedding của câu: $T$ hàng, mỗi hàng là một token có $d$ số.
- $W_Q$, $W_K$, $W_V$ là ba ma trận **trọng số**, mỗi cái $d$ hàng, $d_k$ cột. Chúng thuộc về model, dùng chung cho mọi từ và mọi câu.
- $Q$, $K$, $V$ là ba bảng kết quả, mỗi bảng $T$ hàng, $d_k$ cột: hàng thứ $i$ là query, key, value của từ thứ $i$.

**Các con số trong $W_Q$, $W_K$, $W_V$ do đâu mà có?** Lúc mới tạo model, chúng là số ngẫu nhiên, nên bảng chú ý cũng lung tung. Rồi model đoán từ tiếp theo, sai, tính loss, và gradient descent chỉnh chúng từng chút, y như trọng số của mọi mạng bạn đã train. Sau hàng triệu lần chỉnh, $W_Q$ học được cách đổi chữ "nó" thành một câu hỏi có ích, $W_K$ học được cách đổi chữ "mèo" thành tấm biển khớp với câu hỏi đó. Không ai dạy chúng nghĩa của "danh từ".

:::chay qkv_tu_dau.py
import numpy as np
rng = np.random.default_rng(0)
T, d, dk = 3, 4, 2
X = rng.normal(size=(T, d))  #: 3 token, mỗi token một vector 4 số. Đây là thứ duy nhất ta có lúc đầu.
W_Q = rng.normal(size=(d, dk))  #: Ba bảng trọng số, lúc mới tạo thì ngẫu nhiên. Train là chỉnh các con số **trong ba bảng này**.
W_K = rng.normal(size=(d, dk))
W_V = rng.normal(size=(d, dk))
Q, K, V = X @ W_Q, X @ W_K, X @ W_V  #: Shape (3, 4) nhân (4, 2) ra (3, 2): mỗi token giờ có một query, một key, một value, mỗi cái 2 số.
print("Q:", Q.shape, "K:", K.shape, "V:", V.shape)
print("query của token 0:", Q[0].round(2))
print("tính riêng token 0:", (X[0] @ W_Q).round(2))  #: Giống hệt. Mỗi token được đổi **riêng**, chưa ai nhìn ai. Việc nhìn nhau xảy ra ở bước Q nhân K.
print("số trọng số phải học:", W_Q.size + W_K.size + W_V.size)  #: Không phụ thuộc câu dài bao nhiêu token.
:::

## Công thức đầy đủ

$$
\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}} + M\right) V
$$

Trong đó $K^\top$ là bảng $K$ xoay hàng thành cột, $d_k$ là số chiều của mỗi key, $M$ là mặt nạ (giải thích ở dưới). Đọc từng mảnh:

- $Q K^\top$ là bảng $T \times T$: hàng $i$ là điểm của từ $i$ với mọi từ.
- Chia $\sqrt{d_k}$: dot product của hai vector $d_k$ chiều có độ lệch chuẩn cỡ $\sqrt{d_k}$. Không chia thì softmax bão hòa, một ô nhận hết, gradient tắt.
- Softmax theo **hàng**: mỗi từ có đúng 100% sự chú ý để chia.
- Nhân $V$: trung bình có trọng số.

**Mặt nạ nhân quả** $M$: model đoán từ tiếp theo thì không được nhìn trước tương lai. Đặt $-\infty$ vào nửa trên bảng, qua softmax thành 0.

**Chi phí**: bảng $T \times T$. Câu dài gấp 10 thì tốn gấp 100. Đó là lý do context window có giá của nó.

:::hoi vi-sao tay
Vì sao cần ba ma trận Q, K, V riêng, không dùng thẳng X?
- [ ] Để có nhiều tham số hơn. Ba ma trận thì học được gấp ba lần so với một ma trận, nên bảng chú ý chính xác hơn :: Nhiều hơn không phải là mục đích.
- [x] Điều một từ **đang tìm**, điều nó **tự giới thiệu** và điều nó **đưa ra** là ba thứ khác nhau :: Dùng thẳng X thì từ nào cũng giống chính nó nhất, và bảng luôn đối xứng: A chú ý B bao nhiêu thì B phải chú ý A bấy nhiêu.
- [ ] Để tính nhanh hơn :: Thêm ba phép nhân thì chậm hơn.
:::

# 4. Một từ nhìn quanh
> Vector hai chiều cho dễ nhìn. Hướng là chủ đề, hợp hướng thì điểm cao.

:::thuat khoa=self-attention
## Attention từng ô
goi: chu_y(tu, Q, K, che)
nhap: tu = ["mèo", "béo", "nó", "ngủ"] :: Các từ
nhap: Q = [[1, 0], [2, 0], [2, 1], [0, 1]] :: Query của từng từ
nhap: K = [[2, 1], [0, 1], [1, 0], [0, 2]] :: Key của từng từ
nhap: che = 1 :: Mặt nạ nhân quả (1 có, 0 không)
mau: Không che tương lai | che=0
mau: Query dài gấp 4, softmax bão hòa | Q=[[4, 0], [8, 0], [8, 4], [0, 4]] | che=0
kiem: 1 <= len(tu) <= 6 and len(Q) == len(K) == len(tu) and all(len(v) == 2 for v in Q + K) and che in (0, 1) :: 1 tới 6 từ, mỗi từ một query và một key hai số.
ve: hang tu | sang=[i] if i is not None else [] | ten=Từ đang hỏi
ve: bang [[("" if v is None else "−∞" if v == -9e9 else f"{v:.2f}") for v in h] for h in diem] | hang=tu | cot=tu | o=(i, j) if j is not None else None | ten=Điểm q · k / √2
ve: nhiet [[0 if v is None else v for v in h] for h in a] | hang=tu | cot=tu | ten=Sau softmax, mỗi hàng cộng lại bằng 1
bien: i, j
---
from math import exp, sqrt
#%%
def chu_y(tu, Q, K, che):
    T, i, j = len(tu), None, None
    diem, a = [[None] * T for _ in tu], [[None] * T for _ in tu]
    for i in range(T):  #= Mỗi từ i đặt câu hỏi
        for j in range(T):  #= Hỏi từng từ j
            if che and j > i:
                diem[i][j] = -9e9  #= Tương lai thì che lại  #: "{tu[i]}" không được nhìn "{tu[j]}" vì từ đó chưa xuất hiện.
            else:
                diem[i][j] = round((Q[i][0] * K[j][0] + Q[i][1] * K[j][1]) / sqrt(2), 2)  #= Query của i nhân key của j, chia căn d  #: Query của "{tu[i]}" {Q[i]} · key của "{tu[j]}" {K[j]} / √2 = {diem[i][j]}.
        j = None
        e = [exp(v - max(diem[i])) for v in diem[i]]
        a[i] = [round(v / sum(e), 2) for v in e]  #= Softmax cả hàng  #: "{tu[i]}" chú ý nhiều nhất tới "{tu[a[i].index(max(a[i]))]}": {round(max(a[i]) * 100)}%.
    i = None
    return a  #: Xong bảng chú ý. Nhân bảng này với V là được vector mới của từng từ.
:::

# 5. Tự code: self-attention
> Bốn dòng. Viết xong bạn đã có trái tim của GPT.

:::code self-attention
:::

# 6. Trong AI: vì sao phải chia căn d
> Đo thẳng gradient.

:::chay vi_sao_chia_can.py
import numpy as np
r = np.random.default_rng(0)
def softmax(s):
    e = np.exp(s - s.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)
for d in (4, 64, 1024):
    q = r.normal(size=(2000, 1, d))  #: 2000 lần thử, mỗi lần một query.
    k = r.normal(size=(2000, 10, d))  #: Mỗi lần có 10 key để so.
    s = (q @ k.transpose(0, 2, 1))[:, 0]  #: 10 điểm số cho mỗi lần thử.
    for ten, z in (("không chia", s), ("chia √d  ", s / d ** 0.5)):
        p = softmax(z)
        g = (p * (1 - p)).mean()  #: Đạo hàm của softmax theo chính ô đó. Khi xác suất dồn về 0 và 1 thì nó gần bằng 0.
        print(f"d = {d:4}, {ten}: độ lệch điểm {z.std():5.1f}, ô lớn nhất {p.max(-1).mean():.0%}, gradient {g:.4f}")
:::

Chiều càng lớn, không chia thì một ô ăn hết và gradient tắt dần. Chia rồi thì chiều nào cũng như nhau.

# 7. Lỗi hay gặp
> Hai lỗi khiến model "giỏi" một cách đáng ngờ.

:::hoi loi-1 tay
Train model đoán từ tiếp theo, loss tụt về 0,01 sau vài phút. Lúc sinh chữ thì ra rác. Vì sao?
- [ ] Overfit, model đã học thuộc hết dữ liệu train nên gặp câu mới là hỏng :: Overfit thì nhanh cũng không tới mức đó.
- [x] Quên mặt nạ nhân quả: nó nhìn thẳng vào đáp án ở vị trí kế bên :: Lúc sinh chữ thì không có tương lai để chép. Loss thấp bất thường thì nghi rò rỉ trước, mừng sau.
- [ ] Learning rate quá nhỏ :: Loss đang giảm rất nhanh cơ mà.
:::

:::hoi loi-2
Softmax nhầm chiều. In ra gì?
```
import numpy as np
s = np.array([[0.0, 0], [5, 5]])
f = lambda a: np.exp(s) / np.exp(s).sum(a, keepdims=True)
print(f(1)[0].round(1).tolist(), f(0)[0].round(1).tolist())
```
- [x] [0.5, 0.5] [0.0, 0.0] :: Đúng là theo hàng (axis -1): từ 0 chia đều sự chú ý. Nhầm sang cột thì từ 0 không nhận được gì, và shape vẫn đúng nên không ai báo lỗi.
- [ ] [0.5, 0.5] [0.5, 0.5] :: Hai chiều cho kết quả khác nhau.
- [ ] [0.0, 0.0] [0.5, 0.5] :: Ngược lại.
:::

# 8. Bài tập
> Bài cuối viết lượt ngược. Làm được là hiểu tới tận cùng.

:::baitap mat-na cross-attention attention-nguoc
:::

# 9. Kiểm tra
> Nhớ phòng họp, câu hỏi, tấm biển, tập tài liệu.

:::giaithich giai-thich
Self-attention tính vector mới của một từ như thế nào? Q, K, V đóng vai trò gì?
- Mỗi từ sinh ra query (đang tìm gì), key (tôi là gì) và value (thông tin đưa ra).
- So query của từ này với key của mọi từ bằng dot product, chia căn d.
- Softmax biến điểm thành tỉ lệ chú ý cộng lại bằng 1.
- Vector mới là trung bình có trọng số của các value theo tỉ lệ đó.
:::

:::hoi kt-1 tay
Câu 1 000 token, tăng lên 4 000. Bảng chú ý to gấp mấy lần?
- [ ] 4 :: Cả hai chiều đều tăng.
- [x] 16 :: T bình phương.
- [ ] 1 000 :: Không liên quan.
:::
