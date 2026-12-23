---
title: Chống học vẹt trong mạng sâu
phase: 6
order: 8
summary: Dropout, weight decay, augmentation và label smoothing. Bốn cách khiến mạng không thể thuộc lòng.
pattern: thêm nhiễu lúc train, tắt nhiễu lúc chạy
needs: [khoi-tao-chuan-hoa, bias-variance]
mainTask: dropout
lab:
  id: dropout
  title: Tắt ngẫu nhiên từng neuron
  text: Mỗi bước tắt một nhóm khác nhau, và vì sao phải nhân bù.
videos:
  - "D8PJAL-MZv8 | Dropout Regularization (C2W1L06) | DeepLearningAI | Cả video | Andrew Ng giải thích vì sao phải chia lại cho xác suất giữ. | Lúc suy luận có tắt neuron nữa không?"
sources:
  - "Dropout, Srivastava 2014 | https://jmlr.org/papers/v15/srivastava14a.html | Bài báo gốc"
  - "Decoupled Weight Decay Regularization | https://arxiv.org/abs/1711.05101 | Vì sao AdamW khác Adam cộng L2"
---

# 1. Nhóm có một bạn quá giỏi
> Bài tập nhóm năm người, một người làm hết.

:::hoi doan-1 tay
Làm sao để cả nhóm đều giỏi lên, không phụ thuộc vào một người?
- [ ] Cho bạn giỏi nghỉ hẳn, để những người còn lại buộc phải tự làm :: Mất một người giỏi.
- [x] Mỗi buổi cho ngẫu nhiên hai người nghỉ, ai cũng có lúc phải gánh :: Đó là dropout. Mỗi neuron phải học được thứ có ích dù hàng xóm có mặt hay không.
- [ ] Thêm người :: Người mới cũng sẽ dựa vào bạn giỏi.
:::

:::hoi nhac-1 tay
Nhắc bài Bias và variance. Train 99%, val 71%. Bệnh gì?
- [ ] Underfit :: Underfit thì train cũng thấp.
- [x] Overfit :: Bốn cách hôm nay đều nhắm vào khoảng cách này. Nhưng cách tốt nhất vẫn là thêm dữ liệu.
- [ ] Rò rỉ dữ liệu :: Rò rỉ thì val cao bất thường.
:::

# 2. Học để hiểu thay vì học thuộc
> Đề thi thử in lem nhem, thiếu chữ, đổi số. Người học vẹt chịu thua.

Bốn cách, cùng một ý: làm cho việc thuộc lòng khó hơn việc hiểu.

- **Dropout**: che ngẫu nhiên một phần suy nghĩ.
- **Augmentation**: đổi đề một chút mỗi lần, đáp án giữ nguyên.
- **Weight decay**: phạt trọng số lớn, vì muốn nhớ từng điểm lẻ thì cần trọng số lớn.
- **Label smoothing**: đáp án là "90% là mèo" thay vì "chắc chắn là mèo", để model bớt tự tin mù quáng.

# 3. Công thức
> Dropout dùng thật là bản *inverted*.

## Tính tay một lần

Lớp giữa có 4 neuron: $h = (2, 4, 6, 8)$, tổng 20. Dropout với $p = 0{,}5$, và lần này đồng xu tắt neuron 1 và 4.

- Chỉ tắt: $(0, 4, 6, 0)$, tổng **10**. Lớp sau quen nhận 10, tới lúc chạy thật không tắt nữa thì nhận 20, gấp đôi, và đoán sai lung tung.
- Tắt rồi **chia cho 0,5**: $(0, 8, 12, 0)$, tổng **20**. Lần khác tắt neuron khác thì tổng khác, nhưng trung bình qua nhiều lần vẫn là 20.

**Vì sao tắt ngẫu nhiên lại giúp?** Không neuron nào được phép dựa vào đúng một neuron khác, vì lần sau bạn đó có thể vắng mặt. Mỗi neuron buộc phải tự có ích. Cách nhìn khác: mỗi bước train là một mạng con khác nhau, và lúc chạy thật là trung bình của rất nhiều mạng con, giống random forest.

Dropout chỉ hoạt động lúc **train**. Lúc chạy thật mà quên tắt thì cùng một câu hỏi, mỗi lần ra một đáp án khác.


$$
m_i \sim \text{Bernoulli}(1 - p) \qquad h_i' = \frac{m_i \, h_i}{1 - p}
$$

$p$ là tỉ lệ neuron bị tắt. $m_i$ là một lần tung đồng xu cho neuron thứ $i$: ra 0 thì tắt, ra 1 thì giữ. $h_i$ là đầu ra gốc, $h_i'$ là đầu ra sau dropout.

Vì sao chia cho $1 - p$? Tắt một nửa thì tổng chỉ còn một nửa. Nhân bù ngay lúc train để **trung bình không đổi**, khi đó lúc chạy thật không phải làm gì cả.

**Weight decay** trong AdamW trừ thẳng vào trọng số, không đi qua Adam:

$$
w \leftarrow w - \eta \lambda w - \eta \cdot \text{(bước Adam)}
$$

$\lambda$ là mức kéo về 0, ví dụ 0,01. Cộng $\lambda w$ vào gradient rồi mới đưa cho Adam thì Adam chia nó cho độ lớn gradient, và trọng số có gradient lớn gần như không bị phạt. Đó là lỗi mà chữ W sửa lại.

**Label smoothing** với $K$ lớp: lớp đúng nhận $1 - \varepsilon + \varepsilon / K$, mỗi lớp khác nhận $\varepsilon / K$.

**Khi nào dùng gì**: có nhiều dữ liệu thì dropout ít dần, LLM lớn ngày nay thường đặt $p = 0$. Fine-tune trên dữ liệu nhỏ thì dropout và weight decay lại quan trọng.

:::hoi vi-sao tay
Dropout giống Random Forest ở điểm nào?
- [x] Mỗi bước train một mạng con khác nhau, cuối cùng dùng như trung bình của rất nhiều mạng :: Khác ở chỗ các mạng con dùng chung trọng số nên rẻ hơn nhiều.
- [ ] Cả hai dùng cây :: Dropout không có cây nào.
- [ ] Cả hai đều chia dữ liệu ra nhiều phần rồi train song song, xong thì chọn mạng có điểm cao nhất :: Dropout train tuần tự như bình thường.
:::

# 4. Tắt, bù, rồi so trung bình
> Tổng trung bình qua nhiều lần phải gần tổng lúc không tắt.

:::thuat khoa=dropout
## Inverted dropout
goi: chay(h, p)
nhap: h = [4, 2, 6, 3, 5] :: Giá trị các neuron
nhap: p = 0.4 :: Xác suất tắt
mau: Tắt rất nhiều | p=0.8
mau: Không tắt | p=0
kiem: 1 <= len(h) <= 10 and all(0 <= v <= 99 for v in h) and 0 <= p <= 0.9 :: Tới 10 neuron, xác suất tới 0,9.
ve: day h | ten=Trước dropout
ve: day [f"{v:g}" for v in ra] | bo=[k for k, v in enumerate(ra) if v == 0 and h[k] != 0] | sang=[i] if i is not None else [] | ten=Sau dropout, ô mờ là bị tắt
ve: duong {"trung bình các tổng": tb, "tổng gốc": [sum(h)] * max(2, len(tb))} | ten=Lấy trung bình qua nhiều lần
bien: lan, tong
---
import random
#%%
def chay(h, p):
    r, tb, tong_het, i, ra, tong = random.Random(1), [], 0, None, [0] * len(h), None
    for lan in range(1, 21):  #= Mỗi bước train rút một mặt nạ mới
        ra = [0] * len(h)
        for i in range(len(h)) if lan == 1 else ():
            giu = r.random() >= p
            ra[i] = round(h[i] / (1 - p), 1) if giu else 0  #= Giữ thì chia cho 1 - p, tắt thì bằng 0  #: Neuron {i}: {f"giữ, {h[i]} / {1 - p:g} = {ra[i]}" if giu else "bị tắt"}.
        i = None
        if lan > 1:
            ra = [round(v / (1 - p), 1) if r.random() >= p else 0 for v in h]
        tong = round(sum(ra), 1)
        tong_het += tong
        tb.append(round(tong_het / lan, 2))  #= Tính trung bình tổng qua các lần  #: Lần {lan}: tổng {tong}. Trung bình tới giờ {tb[-1]}, tổng gốc {sum(h)}.
    return tb[-1]  #: Từng lần thì lệch nhiều, trung bình thì gần tổng gốc. Vì vậy lúc chạy thật chỉ cần tắt dropout đi.
:::

# 5. Tự code: dropout có lượt ngược
> Mặt nạ lúc xuôi phải được dùng lại lúc ngược.

:::code dropout
:::

# 6. Trong AI: đo bằng số
> 200 ảnh để train, mạng rất dễ học vẹt. Mỗi cách chạy ba hạt giống.

:::chay chong_hoc_vet.py
import numpy as np
from sklearn.datasets import load_digits
X, y = load_digits(return_X_y=True)
X = X / 16
tt = np.random.default_rng(0).permutation(len(X))
a, b = tt[:200], tt[200:]  #: Cố tình cho rất ít ảnh train, để mạng dễ học vẹt.
def dich(X, r):  #: Augmentation: đẩy ảnh lệch tối đa một điểm theo mỗi chiều.
    ra = []
    for x in X:
        ra.append(np.roll(x.reshape(8, 8), r.integers(-1, 2, 2), (0, 1)).ravel())
    return np.stack(ra)
def chay(p=0.0, wd=0.0, aug=False, hat=0):  #: Một lần train trọn vẹn, có thể bật dropout, weight decay, augmentation.
    r = np.random.default_rng(hat)
    W = r.normal(0, (2 / 64) ** 0.5, (64, 128))
    V = r.normal(0, 0.05, (128, 10))
    for _ in range(400):  #: 400 bước, mỗi bước 32 ảnh.
        i = r.choice(a, 32)
        x = dich(X[i], r) if aug else X[i]
        m = (r.random((32, 128)) >= p) / (1 - p)  #: Mặt nạ dropout: 0 hoặc 1/(1 − p). Khi `p` bằng 0 thì toàn số 1.
        z = x @ W
        h = np.maximum(z, 0) * m
        s = h @ V
        q = np.exp(s - s.max(1, keepdims=True))
        q /= q.sum(1, keepdims=True)
        q[range(32), y[i]] -= 1
        q /= 32
        gV = h.T @ q
        gW = x.T @ ((q @ V.T) * m * (z > 0))  #: Đi ngược cũng phải nhân **đúng mặt nạ đó**: neuron bị tắt thì không nhận gradient.
        V -= 0.3 * (gV + wd * V)  #: Weight decay: mỗi bước kéo trọng số về 0 một chút.
        W -= 0.3 * (gW + wd * W)
    s = np.maximum(X[b] @ W, 0) @ V  #: Lúc chấm: không mặt nạ, không dịch ảnh.
    return (s.argmax(1) == y[b]).mean()
cach = {
    "không gì cả": {},
    "dropout 0.5": dict(p=0.5),
    "weight decay": dict(wd=1e-3),
    "dịch ảnh": dict(aug=True),
    "dropout + dịch ảnh": dict(p=0.3, aug=True),
}
for ten, k in cach.items():
    d = [chay(**k, hat=h) for h in range(3)]  #: Mỗi cách chạy ba hạt giống, để biết con số dao động cỡ nào.
    print(f"{ten:20} {np.mean(d):.1%} ± {np.std(d):.1%}")
:::

Nhìn cả độ lệch, đừng chỉ nhìn trung bình. Chênh lệch nhỏ hơn độ lệch thì chưa kết luận được gì.

Dịch ảnh lại làm **kém đi**. Bộ ảnh 8 × 8 này đã được căn giữa sẵn, nên ảnh bị dịch không giống thứ sẽ gặp, chỉ làm đề khó thêm. Augmentation phải bắt chước những thay đổi có thật ngoài đời. Đo rồi hãy tin.

# 7. Lỗi hay gặp
> Augmentation cũng có thể làm sai đáp án.

:::hoi loi-1 tay
Đọc chữ số viết tay, thêm augmentation "lật ngược ảnh trên dưới". Vấn đề?
- [ ] Không sao, càng đa dạng càng tốt :: Có những phép đổi làm sai luôn đáp án.
- [x] Số 6 lật thành số giống 9 mà nhãn vẫn là 6 :: Chỉ dùng phép biến đổi **không đổi nhãn**. Ảnh vệ tinh lật được, chữ viết thì không.
- [ ] Chạy quá chậm :: Lật ảnh rất rẻ.
:::

:::hoi loi-2
Dropout 0,5 mà quên nhân bù, lúc chạy thật tắt dropout. In ra gì?
```
import numpy as np
r = np.random.default_rng(0)
h = np.ones(100_000)
train = (h * (r.random(h.size) >= 0.5)).mean()
print(round(train, 1), h.mean())
```
- [x] 0.5 1.0 :: Lớp sau học với tín hiệu cỡ 0,5, tới lúc chạy thật nhận tín hiệu gấp đôi. Mọi con số phía sau lệch hết.
- [ ] 1.0 1.0 :: Một nửa đã bị tắt.
- [ ] 0.5 0.5 :: Lúc chạy thật thì không tắt gì.
:::

# 8. Bài tập
> Bài giữa cho thấy vì sao AdamW có chữ W.

:::baitap label-smoothing adamw mixup
:::

# 9. Kiểm tra
> Nhớ nhóm bài tập năm người.

:::giaithich giai-thich
Dropout làm gì lúc train, làm gì lúc chạy thật, và vì sao phải chia cho 1 - p?
- Lúc train, tắt ngẫu nhiên mỗi neuron với xác suất p, mỗi bước một mặt nạ mới.
- Các neuron còn lại nhân bù 1/(1 - p) để giá trị trung bình không đổi.
- Lúc chạy thật thì không tắt gì và cũng không cần nhân gì.
- Nó ngăn neuron dựa dẫm vào vài neuron khác, giống như lấy trung bình nhiều mạng con.
:::

:::hoi kt-1 tay
Label smoothing 0,1 với 5 lớp. Lớp đúng nhận bao nhiêu?
- [ ] 0,9 :: Còn phần chia đều cho mọi lớp, kể cả lớp đúng.
- [x] 0,92 :: 1 - 0,1 + 0,1/5.
- [ ] 1 :: Đó là khi không làm mềm.
:::
