---
title: RNN và LSTM, mạng có trí nhớ
phase: 6
order: 12
summary: Đọc từng phần tử, mang theo một bản tóm tắt. Vì sao nó hay quên, LSTM sửa thế nào, và vì sao Transformer thay thế nó.
pattern: trạng thái mới = hàm của trạng thái cũ và đầu vào mới
needs: [residual]
mainTask: rnn
lab:
  id: rnn
  title: Trí nhớ phai dần
  text: Đưa một tín hiệu ở bước đầu, xem mạng còn nhớ nó sau bao nhiêu bước.
videos:
  - "AsNTP8Kwu80 | Recurrent Neural Networks (RNNs), Clearly Explained!!! | StatQuest with Josh Starmer | Cả video | Trải mạng ra theo thời gian, thấy tận mắt gradient tắt dần. | Trọng số vòng lặp bằng 2 thì sau 50 bước chuyện gì xảy ra?"
  - "YCzL96nL7j0 | Long Short-Term Memory (LSTM), Clearly Explained | StatQuest with Josh Starmer | Xem sau khi hiểu RNN | Đi qua từng cổng với con số cụ thể. | Cổng quên bằng 1 thì trí nhớ dài thay đổi thế nào?"
sources:
  - "Long Short-Term Memory | https://direct.mit.edu/neco/article/9/8/1735/6109/Long-Short-Term-Memory | Bài báo LSTM năm 1997"
  - "Understanding LSTM Networks | https://colah.github.io/posts/2015-08-Understanding-LSTMs/ | Sơ đồ LSTM dễ hiểu nhất"
  - "The Unreasonable Effectiveness of RNNs | https://karpathy.github.io/2015/05/21/rnn-effectiveness/ | RNN sinh văn bản từng ký tự"
---

# 1. Câu dài và câu ngắn
> MLP cần số đầu vào cố định. Câu thì dài ngắn tùy ý.

:::hoi doan-1 tay
"Tôi không thích phim này" và "Phim này không phải tôi thích mà là bạn tôi". Túi từ (đếm từ) phân biệt được không?
- [ ] Được, hai câu khác từ :: Khác rất ít, mà nghĩa của "không" phụ thuộc chỗ đứng.
- [x] Khó, vì mất hết thứ tự :: Cần một mạng đọc **lần lượt** và nhớ những gì đã đọc.
- [ ] Không cần phân biệt :: Một câu chê, một câu thì không.
:::

:::hoi nhac-1 tay
Nhắc bài Đường tắt. Nhân nhiều lần với số nhỏ hơn 1 thì mất gradient. RNN gặp chuyện đó ở đâu?
- [ ] Khi mạng có nhiều lớp chồng lên nhau, còn câu dài hay ngắn thì không ảnh hưởng :: RNN một lớp cũng bị.
- [x] Khi câu dài: mỗi từ là một lần nhân với **cùng** một ma trận :: Câu 100 từ giống như mạng 100 lớp. LSTM thêm một đường tắt theo thời gian.
- [ ] Không gặp :: Đây chính là bệnh nặng nhất của RNN.
:::

# 2. Người kể lại câu chuyện
> Nghe một câu, cập nhật bản tóm tắt trong đầu, rồi nghe câu tiếp.

Bản tóm tắt chỉ có chừng đó chỗ. Nghe tới trang 300 thì chi tiết ở trang 1 đã bị đè lên nhiều lần.

LSTM có thêm một **cuốn sổ**. Trước mỗi câu, nó tự hỏi ba điều: xóa gì trong sổ, ghi thêm gì, và đọc phần nào ra để trả lời. Không cần xóa thì trang cũ giữ nguyên, bao lâu cũng được.

# 3. Công thức
> RNN một dòng, LSTM ba cái cổng.

## Vì sao cần một loại mạng khác

MLP nhận đầu vào có độ dài cố định. Câu thì lúc 3 từ, lúc 300 từ. Và thứ tự có nghĩa: "chó cắn người" khác "người cắn chó".

RNN đọc **từng từ một**, mang theo một vector gọi là **trạng thái ẩn** (*hidden state*) $h$. Mỗi bước: trộn từ mới với $h$ cũ, ra $h$ mới. Đọc xong thì $h$ là bản tóm tắt cả câu.

## Tính tay một lần

Cho dễ, bỏ tanh, mỗi thứ một con số: $h_t = x_t + 0{,}5 \cdot h_{t-1}$, bắt đầu $h_0 = 0$.

Đọc dãy 4, 0, 0, 2:

| Bước | $x$ | $h$ |
|---|---|---|
| 1 | 4 | 4 |
| 2 | 0 | 2 |
| 3 | 0 | 1 |
| 4 | 2 | 2,5 |

Số 4 ở bước đầu chỉ còn góp 0,5 vào kết quả cuối. Qua 20 bước thì còn $4 \times 0{,}5^{19} \approx 0{,}000008$. RNN **quên** phần đầu câu, và gradient đi ngược cũng tắt theo đúng tỉ lệ đó, nên nó không học được quan hệ xa.

:::chay phai_dan.py
import numpy as np
for w in (0.5, 0.95, 1.0, 1.05):  #: Trọng số từ trạng thái cũ sang trạng thái mới.
    h = 4.0
    for _ in range(50):
        h = w * h  #: 50 bước không có gì mới, chỉ mang trí nhớ theo.
    print(f"w = {w}: sau 50 bước còn {h:.4f}")  #: Chỉ đúng 1.0 mới giữ nguyên. LSTM tạo ra được con số gần 1 đó khi cần, nhờ cổng quên.
:::


$$
h_t = \tanh\big(x_t W_x + h_{t-1} W_h + b\big)
$$

Cùng $W_x$, $W_h$ cho mọi bước, nên câu dài bao nhiêu cũng chạy. Gradient từ bước $T$ về bước 1 phải nhân với $W_h$ tới $T - 1$ lần: nhỏ thì tắt, lớn thì nổ.

LSTM, với $\sigma$ là sigmoid:

$$
f, i, o = \sigma(\cdot) \qquad c_t = f \odot c_{t-1} + i \odot \tilde c \qquad h_t = o \odot \tanh(c_t)
$$

$f$, $i$, $o$ là ba **cổng**: quên, ghi vào, đưa ra. Mỗi cổng là một dãy số từ 0 tới 1, tính từ $x_t$ và $h_{t-1}$ bằng trọng số riêng (dấu chấm trong $\sigma(\cdot)$ thay cho phần đó). $c_t$ là cuốn sổ, $\tilde c$ là nội dung mới muốn ghi, $\odot$ là nhân từng ô.

Nhìn dòng giữa: $c_t = f \cdot c_{t-1} + \dots$ Khi cổng quên $f$ gần 1, sổ được chép nguyên sang bước sau. Đó là đường tắt.

**Vì sao Transformer thay thế?**

1. RNN phải đọc **lần lượt**, GPU ngồi chờ. Attention xử lý mọi vị trí cùng lúc.
2. Cả câu dồn vào một vector $h$ cố định. Attention nhìn thẳng được vào mọi từ.

Cái giá của attention là chi phí $O(n^2)$ theo độ dài. Vì vậy các ý tưởng kiểu RNN (như Mamba) lại đang được nghiên cứu cho chuỗi rất dài.

:::hoi vi-sao tay
Người ta hay đặt độ lệch của cổng quên bằng 1 hoặc 2 lúc khởi tạo. Để làm gì?
- [x] Để lúc đầu cổng mở, mạng mặc định là **nhớ** :: Sigmoid(2) ≈ 0,88. Nếu bắt đầu ở 0,5 thì sau 10 bước chỉ còn một phần nghìn, gradient chưa kịp dạy nó nhớ.
- [ ] Để mạng quên nhanh hơn, nhờ vậy câu dài không làm nó bị đầy :: Ngược lại.
- [ ] Để tránh chia cho 0 :: Không có phép chia nào.
:::

# 4. Trí nhớ của một neuron
> Tín hiệu chỉ có ở bước đầu. Đổi w để xem nó phai hay nổ.

:::thuat khoa=rnn
## RNN và sổ của LSTM
goi: doc(x, w, f)
nhap: x = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] :: Chuỗi đầu vào
nhap: w = 0.7 :: Trọng số hồi quy của RNN
nhap: f = 0.98 :: Cổng quên của LSTM
mau: w lớn hơn 1, bão hòa | w=1.5
mau: Cổng quên nửa mở | f=0.5
mau: Có tín hiệu ở giữa | x=[1, 0, 0, 0, 0, 0, -1, 0, 0, 0, 0, 0]
kiem: 2 <= len(x) <= 16 and max(map(abs, x)) <= 3 and abs(w) <= 3 and 0 <= f <= 1 :: 2 tới 16 bước, w tới 3, cổng quên từ 0 tới 1.
ve: day x | tro={"t": t} if t is not None else {} | ten=Đầu vào
ve: duong {"h của RNN": hs, "sổ của LSTM": cs} | ten=Trạng thái qua thời gian
ve: duong {"RNN": gs, "LSTM": gc} | ten=Bước này còn chịu ảnh hưởng của bước đầu bao nhiêu
bien: t, h, c
---
from math import tanh
#%%
def doc(x, w, f):
    h, c, g, t, hs, cs, gs, gc = 0, 0, 1, None, [0], [0], [1], [1]
    for t in range(len(x)):  #= Đọc từng phần tử
        h = round(tanh(x[t] + w * h), 4)
        hs.append(h)  #= RNN: trộn đầu vào mới với w nhân trạng thái cũ, bẻ cong bằng tanh  #: Bước {t}: h = tanh({x[t]} + {w}·h cũ) = {h}.
        if t:
            g = round(g * w * (1 - h * h), 6)
            gs.append(g)
            gc.append(round(gc[-1] * f, 6))
        c = round(f * c + x[t], 4)
        cs.append(c)  #= LSTM: giữ f phần của sổ cũ, cộng thêm phần mới  #: Sổ: {f}·c cũ + {x[t]} = {c}.
    return h, c  #: Sau {len(x)} bước, ảnh hưởng của bước đầu: RNN còn {g:.2g}, LSTM còn {gc[-1]:.2g}.
:::

# 5. Tự code: RNN đọc cả batch câu
> Câu ngắn được đệm cho bằng câu dài, và phần đệm không được làm hỏng trí nhớ.

:::code rnn
:::

# 6. Trong AI: máy đặt tên
> Notebook train RNN và LSTM trên tên người, rồi để nó tự nghĩ ra tên mới.

:::notebook lstm-ten
:::

Vài tên nó tự nghĩ ra: `duyen`, `tinh`, `quanh`, `tuy`, nhưng cũng có `hopg` và `xuoeyet`. Cách sinh từng chữ, rút ngẫu nhiên, đưa lại vào đầu chính là cách LLM viết văn bản.

# 7. Lỗi hay gặp
> RNN là nơi gradient clipping trở nên bắt buộc.

:::hoi loi-1
Quên đưa trạng thái về 0 giữa hai câu. In ra gì?
```
def doc(cau, h=[0]):
    for x in cau:
        h[0] = h[0] * 0.5 + x
    return h[0]

print(doc([4]), doc([4]))
```
- [ ] 4.0 4.0 :: Giá trị mặc định của tham số chỉ tạo một lần, trạng thái còn lại từ câu trước.
- [x] 4.0 6.0 :: Câu thứ hai bắt đầu với trí nhớ của câu thứ nhất. Nhắc lại bài Hàm: đừng dùng list làm giá trị mặc định.
- [ ] 4.0 8.0 :: Trạng thái cũ còn nhân với 0,5.
:::

:::hoi loi-2 tay
Train RNN, loss đang giảm đều thì vọt lên nan. Việc cần làm đầu tiên?
- [ ] Thêm dữ liệu, vì nan là dấu hiệu mạng đã học hết những gì đang có :: Không liên quan.
- [x] Cắt gradient theo độ dài: `clip_grad_norm_(params, 1.0)` :: Mặt loss của RNN có vách đứng. Một bước ở mép vách văng đi rất xa. Cắt độ dài giữ nguyên hướng, chỉ không cho bước quá xa.
- [ ] Đổi tanh thành sigmoid :: Gradient sẽ tắt nhanh hơn.
:::

# 8. Bài tập
> Bài cuối là lượt ngược theo thời gian.

:::baitap cat-gradient lstm-cell bptt
:::

# 9. Kiểm tra
> Nhớ người kể chuyện và cuốn sổ.

:::giaithich giai-thich
RNN xử lý một câu thế nào? Vì sao nó khó nhớ thứ ở đầu câu, và LSTM sửa bằng cách nào?
- Đọc từng từ, trộn từ mới với trạng thái cũ ra trạng thái mới, dùng cùng bộ trọng số ở mọi bước.
- Gradient về đầu câu phải nhân qua mọi bước nên tắt dần hoặc nổ.
- LSTM có ô nhớ riêng, cập nhật bằng phép cộng, có cổng quyết định quên, ghi, đọc.
- Cổng quên gần 1 thì thông tin và gradient đi qua gần như nguyên vẹn.
:::

:::hoi kt-1 tay
RNN có đầu vào 100, trạng thái 200. Câu dài 50 từ. Bao nhiêu tham số (có độ lệch)?
- [x] 60 200 :: 100·200 + 200·200 + 200. Độ dài câu không ảnh hưởng.
- [ ] 3 triệu :: Đó là nhân thêm 50, nhưng trọng số dùng chung.
- [ ] 300 :: Đó chỉ là tổng số chiều.
:::
