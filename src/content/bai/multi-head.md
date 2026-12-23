---
title: Multi-head attention
phase: 7
order: 6
summary: Nhiều đầu nhìn cùng lúc, mỗi đầu để ý một kiểu quan hệ. Mở một mini GPT thật ra xem các đầu đang nhìn gì.
pattern: chia nhỏ, làm song song, ghép lại
needs: [self-attention]
mainTask: multi-head
lab:
  id: multi-head
  title: Chia đầu và ghép đầu
  text: Theo dõi một token đi qua reshape, transpose rồi quay về.
videos:
  - "HQn1QKQYXVg | Multi Head Attention in Transformer Neural Networks with Code! | CodeEmporium | Cả video | Theo sát hình dạng tensor qua từng phép tính. | Vì sao phải đổi chỗ hai chiều trước khi nhân?"
sources:
  - "Attention Is All You Need | https://arxiv.org/abs/1706.03762 | Mục 3.2.2, multi-head attention"
  - "A Mathematical Framework for Transformer Circuits | https://transformer-circuits.pub/2021/framework/index.html | Các đầu làm gì bên trong model nhỏ"
  - "GQA, Training Generalized Multi-Query Transformer Models | https://arxiv.org/abs/2305.13245 | Nhiều đầu query dùng chung key và value"
---

# 1. Đọc một câu bằng nhiều cặp mắt
> "Hôm qua Lan tặng Minh cuốn sách mà **cô ấy** thích."

:::hoi doan-1 tay
Để hiểu "cô ấy", bạn cần tìm những gì trong câu?
- [ ] Chỉ cần tìm một từ :: Phải trả lời nhiều câu hỏi khác nhau.
- [x] Nhiều thứ cùng lúc: ai là nữ, ai làm chủ hành động, từ nào đứng gần :: Một hàng softmax cộng lại bằng 1 nên một đầu khó nhìn kỹ nhiều nơi vì nhiều lý do. Cho nhiều đầu, mỗi đầu một lý do.
- [ ] Chỉ cần nhìn từ đứng ngay trước, vì đại từ luôn chỉ người vừa được nhắc :: "mà" không cho biết gì.
:::

:::hoi nhac-1 tay
Nhắc bài Tensor. (10, 64) đổi thành (10, 4, 16) bằng view có phải chép dữ liệu không?
- [x] Không, chỉ đổi cách đọc :: Chia 64 số thành 4 nhóm 16 số liền nhau. Đây đúng là phép chia đầu.
- [ ] Có, phải chép 4 lần :: Không số nào bị dời.
- [ ] Không đổi được vì khác số chiều :: 64 = 4 × 16 nên đổi được.
:::

# 2. Bốn trọng tài
> Một người nhìn việt vị, một người nhìn lỗi tay chạm, một người đếm giờ.

Một người nhìn hết mọi thứ thì cái gì cũng lờ mờ. Bốn người chia nhau thì mỗi thứ đều rõ, rồi họp lại ra quyết định.

Đây là bảng chú ý của một mini GPT **thật**, đã train trên Truyện Kiều. Thử ba đầu này trước: **lớp 3, đầu 4** gần như chỉ nhìn ký tự liền trước. **Lớp 1, đầu 2** để ý các dấu cách. **Lớp 1, đầu 3** dồn gần nửa sự chú ý vào chỗ xuống dòng, có lẽ để biết mình đang ở đâu trong câu thơ:

:::khung KieuChuY
:::

Không ai lập trình các kiểu nhìn này. Chúng tự hình thành vì giúp đoán ký tự tiếp theo tốt hơn. Nhiều đầu khác thì không giải thích được gọn như vậy, và đó cũng là sự thật về các LLM lớn.

# 3. Chia đều, không phải nhân lên
> Bốn đầu không tốn gấp bốn.

## Vì sao một đầu là không đủ

Softmax buộc mỗi từ chia đúng 100% sự chú ý. Từ "nó" muốn nhìn **vừa** danh từ mà nó thay thế, **vừa** động từ đi kèm, **vừa** từ liền trước. Một đầu thì phải chia nhỏ ra, cái nào cũng mờ. Ba đầu thì mỗi đầu dồn hết vào một việc.

## Reshape làm gì, nhìn bằng số

Một token có 6 số, chia cho 2 đầu, mỗi đầu 3 số:

:::chay chia_dau.py
import numpy as np
X = np.arange(12).reshape(2, 6)  #: 2 token, mỗi token 6 số.
print(X)
A = X.reshape(2, 2, 3)  #: Cắt 6 số thành 2 đầu × 3 số. Thứ tự: (token, đầu, số).
B = A.transpose(1, 0, 2)  #: Đưa "đầu" lên trước: (đầu, token, số).
print("đầu 0 thấy:\n", B[0])  #: Ba số **đầu** của mỗi token.
print("đầu 1 thấy:\n", B[1])  #: Ba số **sau** của mỗi token.
print("ghép lại y nguyên:", np.array_equal(B.transpose(1, 0, 2).reshape(2, 6), X))
print("reshape thẳng, quên transpose:\n", X.reshape(2, 2, 3)[0])  #: Lỗi hay gặp: nhóm này là hai nửa của **cùng một** token, không phải hai token.
:::


$d = 64$ số chia cho $h = 4$ đầu, mỗi đầu $d_k = 16$ số:

$$
\text{head}_i = \text{Attention}(X W_Q^{(i)}, X W_K^{(i)}, X W_V^{(i)})
$$

$$
\text{MultiHead}(X) = [\text{head}_1; \dots; \text{head}_h]\, W_O
$$

- $W_Q^{(i)}$, $W_K^{(i)}$, $W_V^{(i)}$ là ba ma trận trọng số **riêng của đầu thứ $i$**, mỗi cái 64 hàng, 16 cột. Vẫn là các con số ngẫu nhiên lúc đầu rồi được train, như bài Self-attention. Mỗi đầu xuất phát từ số ngẫu nhiên khác nhau nên học ra kiểu nhìn khác nhau.
- Dấu $[\,;\,]$ là đặt kết quả các đầu cạnh nhau: 4 đầu × 16 số = 64 số.
- $W_O$ (chữ O là *output*) là ma trận trọng số thứ tư, 64 hàng 64 cột, cũng được train.

Trong code không ai viết vòng lặp. Nhân một lần với ma trận $(64, 64)$, rồi đổi shape:

`(T, 64)` → `(T, 4, 16)` → `(4, T, 16)`: giờ "đầu" thành chiều batch, attention bài trước chạy nguyên xi.

Ghép lại thì đi ngược: `(4, T, 16)` → `(T, 4, 16)` → `(T, 64)`, rồi nhân $W_O$ để các đầu **trộn** kết quả với nhau.

**Tham số**: gộp các đầu lại thì $W_Q$, $W_K$, $W_V$ mỗi cái đủ $d \times d$, thêm $W_O$ là bốn ma trận $d \times d$, tức $4 d^2$, không phụ thuộc số đầu.

**Biến thể trong LLM ngày nay**: các đầu query dùng chung key và value theo nhóm (*grouped-query attention*). Lúc sinh chữ phải giữ mọi K, V trong bộ nhớ, dùng chung thì nhẹ đi nhiều lần mà chất lượng gần như cũ.

:::hoi vi-sao tay
Quên `W_O` ở cuối thì mất gì?
- [ ] Shape đầu ra sẽ sai nên khối sau không nhận được :: Ghép lại đã đủ 64 số.
- [x] Mỗi đầu chỉ ghi được vào 16 số của riêng nó :: `W_O` cho phép kết quả của đầu 1 ảnh hưởng tới mọi chiều, và các đầu phối hợp với nhau.
- [ ] Không mất gì :: Vẫn chạy nhưng yếu hơn.
:::

# 4. Shape đi một vòng
> 3 token, 4 số, chia cho 2 đầu. Theo dõi các con số đổi chỗ.

:::thuat khoa=multi-head
## Chia và ghép
goi: chia_ghep(X, h)
nhap: X = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]] :: X, mỗi hàng một token
nhap: h = 2 :: Số đầu
mau: Bốn đầu | h=4
mau: Một đầu, không chia | h=1
kiem: 1 <= len(X) <= 4 and len({len(r) for r in X}) == 1 and len(X[0]) <= 8 and 1 <= h <= 4 and len(X[0]) % h == 0 :: Số cột phải chia hết cho số đầu.
ve: bang X | hang=[f"token {k}" for k in range(len(X))] | tu=[(t, c) for c in range(k0 * dk, k0 * dk + dk)] if t is not None else [] | ten=X (token, số)
ve: bang [[" ".join(map(str, v)) for v in d] for d in dau] | hang=[f"đầu {k}" for k in range(len(dau))] | cot=[f"token {k}" for k in range(len(X))] | o=(k0, t) if t is not None else None | ten=Sau khi chia: (đầu, token), mỗi ô là một vector con
ve: bang ra | hang=[f"token {k}" for k in range(len(ra))] | ten=Ghép lại
---
#%%
def chia_ghep(X, h):
    dk, k0, t, ra = len(X[0]) // h, None, None, []
    dau = [["" for _ in X] for _ in range(h)]
    for k0 in range(h):  #= Với mỗi đầu
        for t in range(len(X)):
            dau[k0][t] = X[t][k0 * dk:k0 * dk + dk]  #= Lấy đoạn số thuộc về đầu này của từng token  #: Đầu {k0} nhận {dau[k0][t]} của token {t}.
    k0 = t = None
    for i in range(len(X)):  #= Ghép: với mỗi token, nối kết quả các đầu
        ra.append([v for d in dau for v in d[i]])  #: Token {i}: nối {h} đoạn thành {ra[-1]}.
    return ra  #: {"Đúng như ban đầu." if ra == X else "Khác ban đầu."} Ở giữa, mỗi đầu đã làm attention trên phần của mình.
:::

# 5. Tự code: multi-head
> Không vòng lặp theo đầu. reshape và transpose là đủ.

:::code multi-head
:::

# 6. Trong AI: mỗi đầu một việc
> Hai đầu dựng bằng tay: một đầu nhìn từ liền trước, một đầu tìm từ giống mình.

:::chay hai_dau.py
import numpy as np
cau = "a b c a b".split()
T = len(cau)
vt = np.eye(T)  #: Vị trí dạng one-hot: token thứ i có số 1 ở ô i.
tu = np.eye(3)[["abc".index(c) for c in cau]]  #: Từ dạng one-hot: a, b, c.
def chu_y(Q, K):
    s = 9.0 * Q @ K.T  #: Nhân 9 cho điểm cách xa nhau, để sự chú ý dồn hẳn vào một chỗ.
    s = np.where(np.triu(np.ones((T, T), bool), 1), -np.inf, s)  #: Không được nhìn tương lai.
    e = np.exp(s - s.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)
truoc = chu_y(np.eye(T, k=-1), vt)  #: `eye(T, k=-1)` là đường chéo lệch xuống một hàng: token i hỏi "ai ở vị trí i − 1".
giong = chu_y(tu, tu)  #: Query và key đều là chính từ đó: "ai giống tôi".
for ten, a in (("đầu 1, nhìn từ liền trước", truoc), ("đầu 2, nhìn từ giống mình", giong)):
    print(ten)
    for i, c in enumerate(cau):
        print("  ", c, i, "→", " ".join(f"{x:.1f}" for x in a[i]))  #: Mỗi hàng cộng lại bằng 1. Hàng đầu tiên không có gì phía trước nên tự nhìn mình.
print("từ cuối là b, trước đây b ở vị trí 1, sau nó là:", cau[2])  #: Ghép hai đầu lại: tìm lần trước gặp cùng từ, rồi xem sau nó là gì.
:::

Hai đầu ở hai lớp phối hợp như vậy gọi là *induction head*. Nó giúp model chép lại mẫu vừa thấy trong prompt, một phần lý do few-shot hoạt động.

# 7. Lỗi hay gặp
> Lỗi thứ nhất chạy êm ru mà kết quả là rác.

:::hoi loi-1
Đổi (T, 4) thành (2 đầu, T, 2) bằng reshape một phát. In ra gì?
```
import numpy as np
x = np.arange(12).reshape(3, 4)          # 3 token, 4 số
dung = x.reshape(3, 2, 2).transpose(1, 0, 2)
sai = x.reshape(2, 3, 2)
print(dung[0].ravel().tolist(), sai[0].ravel().tolist())
```
- [x] [0, 1, 4, 5, 8, 9] [0, 1, 2, 3, 4, 5] :: Bản sai trộn số của token 0 với token 1 vào cùng một đầu. Shape đúng, loss vẫn giảm, model học kém mà không biết vì sao.
- [ ] [0, 1, 4, 5, 8, 9] [0, 1, 4, 5, 8, 9] :: reshape không đổi thứ tự các số trong bộ nhớ.
- [ ] [0, 1, 2, 3, 4, 5] [0, 1, 4, 5, 8, 9] :: Ngược lại.
:::

:::hoi loi-2 tay
d = 100, 8 đầu. Chuyện gì xảy ra?
- [ ] Mỗi đầu nhận 12,5 số, phần lẻ được làm tròn :: Không có nửa con số.
- [x] Lỗi, vì 100 không chia hết cho 8 :: Nên d thường là 128, 256, 768, 4096: chia được cho nhiều số đầu, và hợp với GPU.
- [ ] Bỏ đi 4 số cuối :: Không ai tự bỏ hộ bạn.
:::

# 8. Bài tập
> Bài cuối là grouped-query attention, thứ có trong hầu hết LLM mở ngày nay.

:::baitap tham-so-attention cat-dau grouped-query
:::

# 9. Kiểm tra
> Nhớ bốn trọng tài.

:::giaithich giai-thich
Vì sao dùng nhiều đầu nhỏ thay vì một đầu lớn? Nhiều đầu có tốn hơn không?
- Mỗi đầu học một kiểu quan hệ riêng: từ liền trước, từ cùng loại, đầu câu.
- Một softmax phải chia 100% nên một đầu khó phục vụ nhiều mục đích.
- Chiều được chia đều cho các đầu nên số tham số và phép tính gần như không đổi.
- Cuối cùng ghép lại và nhân ma trận ra để các đầu trao đổi kết quả.
:::

:::hoi kt-1 tay
X (2, 10, 512), 8 đầu. Shape của bảng chú ý?
- [ ] (2, 10, 10) :: Còn chiều của các đầu.
- [x] (2, 8, 10, 10) :: Mỗi câu, mỗi đầu một bảng 10 × 10.
- [ ] (2, 8, 64, 64) :: Bảng theo token, không theo số chiều.
:::
