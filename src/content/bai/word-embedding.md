---
title: Không gian nghĩa của từ
phase: 7
order: 4
summary: Từ nào hay đứng cạnh nhau thì vector gần nhau. Dựng cả một không gian nghĩa từ chính các bài học trên web này.
pattern: nghĩa của từ nằm ở những từ xung quanh nó
needs: [ngram, embedding, giam-chieu]
mainTask: skip-gram
lab:
  id: word-embedding
  title: Skip-gram kéo và đẩy
  text: Từ đi cùng nhau bị kéo lại gần, từ ngẫu nhiên bị đẩy ra xa.
videos:
  - "viZrOnJclY0 | Word Embedding and Word2Vec, Clearly Explained!!! | StatQuest with Josh Starmer | Cả video | Dựng word2vec nhỏ nhất có thể, thấy rõ trọng số nào trở thành embedding. | Vì sao cần negative sampling?"
sources:
  - "Efficient Estimation of Word Representations | https://arxiv.org/abs/1301.3781 | Bài báo word2vec"
  - "Neural Word Embedding as Implicit Matrix Factorization | https://papers.nips.cc/paper/5477-neural-word-embedding-as-implicit-matrix-factorization | Vì sao word2vec và đếm cặp ra gần như một thứ"
  - "Man is to Computer Programmer as Woman is to Homemaker? | https://arxiv.org/abs/1607.06520 | Định kiến nằm trong embedding"
---

# 1. Từ bạn chưa từng biết
> "Tôi rót **tesgüino** ra ly. Uống nhiều **tesgüino** thì say. Người ta làm **tesgüino** từ ngô."

:::hoi doan-1 tay
Bạn chưa từng nghe từ này. Nó là gì?
- [x] Một loại rượu làm từ ngô :: Bạn đoán ra chỉ nhờ các từ xung quanh. Đó là ý tưởng của cả bài: **nghĩa của từ là những từ nó đi cùng**.
- [ ] Một loại ly :: Người ta rót nó **vào** ly.
- [ ] Không thể biết nếu không tra từ điển :: Bạn vừa đoán được đấy thôi.
:::

:::hoi nhac-1 tay
Nhắc bài N-gram. Bảng đếm không giúp được gì khi nào?
- [ ] Khi văn bản quá dài, bảng đếm không chứa nổi hết các cụm :: Dài thì đếm càng tốt.
- [x] Khi gặp cụm chưa từng thấy, dù nó rất giống cụm đã thấy :: Bảng đếm coi "mèo" và "chó" không liên quan. Vector thì biết chúng gần nhau.
- [ ] Khi có số :: Số cũng là token.
:::

# 2. Bản đồ quán quen
> Cho biết bạn hay ngồi quán nào, tôi đoán được bạn thân với ai.

Hai người không cần nói chuyện với nhau. Chỉ cần hay xuất hiện ở **cùng những nơi** thì chắc có sở thích giống nhau. "Mèo" và "chó" hiếm khi đứng cạnh nhau, nhưng cùng đứng cạnh "nuôi", "ăn", "lông", "con".

Đây là không gian thật, tính từ chính các bài học trên web này:

:::khung KhongGianTu
:::

# 3. Hai con đường, một đích
> Đếm rồi nén, hoặc đoán rồi chỉnh.

## Ý tưởng gốc

Nhìn ba câu sau, từ "**bống**" nghĩa là gì?

- "Mẹ ra chợ mua con **bống** về kho."
- "Con **bống** bơi dưới ao."
- "**Bống** kho tiêu ăn với cơm nóng."

Không ai định nghĩa cho bạn, nhưng bạn biết đó là một loài cá. Bạn suy ra từ những từ **đứng quanh** nó: mua, kho, bơi, ao. Từ nào có hàng xóm giống nhau thì nghĩa gần nhau. Máy làm đúng như vậy, chỉ là đếm trên hàng tỉ câu.

## Tính tay một PMI

Trong 1000 cặp từ đứng gần nhau: "kho" xuất hiện trong 20 cặp, "cá" trong 50 cặp. Nếu hai từ không liên quan gì thì số cặp có cả hai chỉ nên là $1000 \times 0{,}02 \times 0{,}05 = 1$.

Đếm thật thì thấy 8. Gấp 8 lần mức tình cờ, nên PMI là $\ln 8 \approx 2{,}1$: rất liên quan.

Còn "là" và "cá": "là" có mặt trong 200 cặp, tình cờ thì nên có 10, đếm được 11. PMI là $\ln 1{,}1 \approx 0{,}1$: gần như không nói lên gì, dù đếm được nhiều hơn 8.


**Đường 1: đếm.** Đếm mọi cặp từ đứng gần nhau. Đổi thành PMI: gặp nhau nhiều hơn mức tình cờ bao nhiêu lần.

$$
\text{PMI}(a, b) = \log \frac{P(a, b)}{P(a)\,P(b)}
$$

Rồi dùng SVD nén bảng khổng lồ về vài trăm chiều. Minh họa ở trên làm đúng như vậy.

**Đường 2: word2vec (skip-gram).** Từ mỗi từ giữa, đoán các từ xung quanh. Mỗi từ có hai vector $u$ (khi đứng giữa) và $v$ (khi đứng cạnh). Với cặp thật $(c, o)$ và vài từ rút ngẫu nhiên $n$:

$$
L = -\log \sigma(u_c \cdot v_o) - \sum_{n} \log \sigma(-u_c \cdot v_n)
$$

$c$ là từ ở giữa, $o$ là từ đứng cạnh nó, $\sigma$ là sigmoid: đổi dot product thành xác suất "hai từ này có đi cùng nhau không". Cặp thật thì kéo lại gần, cặp giả thì đẩy ra xa. Người ta chứng minh được hai con đường gần như tính cùng một thứ.

**Phép tính trên nghĩa**: vua − đàn ông + phụ nữ ≈ nữ hoàng. Đúng một phần. Nó hay được trích dẫn, nhưng thường phải loại ba từ đầu vào khỏi kết quả thì mới ra đẹp như vậy.

**Giới hạn lớn nhất**: mỗi từ một vector duy nhất. "Đường" trong "đường phố" và "đường ngọt" bị trộn làm một. Attention ở bài sau sửa đúng chỗ này: vector của một từ thay đổi theo câu.

:::hoi vi-sao tay
Embedding học từ báo chí thì "y tá" gần "phụ nữ" hơn "đàn ông". Vì sao?
- [ ] Thuật toán có lỗi :: Thuật toán làm đúng việc của nó.
- [x] Nó học đúng những gì có trong dữ liệu, kể cả định kiến :: Dùng nó để lọc hồ sơ xin việc thì định kiến thành quyết định thật. Phải đo và xử lý, sẽ gặp lại ở phase đánh giá.
- [ ] Do từ tiếng Việt có hai âm tiết nên vector bị lệch về một phía :: Tiếng Anh cũng vậy.
:::

# 4. Kéo và đẩy
> Mỗi điểm là một từ trong không gian hai chiều.

:::thuat khoa=skip-gram
## Skip-gram hai chiều
goi: hoc(cap, buoc)
nhap: cap = [["mèo", "nuôi"], ["chó", "nuôi"], ["xe", "lái"], ["tàu", "lái"]] :: Các cặp từ đứng gần nhau
nhap: buoc = 60 :: Số lần cập nhật
mau: Một từ đi với cả hai nhóm | cap=[["mèo", "nuôi"], ["chó", "nuôi"], ["xe", "lái"], ["chó", "lái"]]
kiem: 1 <= len(cap) <= 6 and all(len(c) == 2 for c in cap) and 1 <= buoc <= 120 :: 1 tới 6 cặp, tối đa 120 lần cập nhật.
ve: mui [[u[t][0], u[t][1], t] for t in u] | khung=2.6 | sang=[list(u).index(c)] if c in u else [] | ten=Vector của các từ đứng giữa
ve: mui [[v[t][0], v[t][1], t] for t in v] | khung=2.6 | sang=[list(v).index(o)] if o in v else [] | ten=Vector của các từ đứng cạnh
bien: k, c, o
---
import random
from math import exp
#%%
def hoc(cap, buoc):
    r, c, o, k = random.Random(4), None, None, 0
    u = {t: [round(r.uniform(-.5, .5), 2) for _ in "xy"] for t in dict.fromkeys(a for a, _ in cap)}
    v = {t: [round(r.uniform(-.5, .5), 2) for _ in "xy"] for t in dict.fromkeys(b for _, b in cap)}
    that = {tuple(x) for x in cap}
    for k in range(1, buoc + 1):  #= Rút một cặp có thật
        c, o = r.choice(cap)
        for t in v:
            y = 1 if t == o else 0 if (c, t) not in that else None
            if y is None:
                continue
            s = 1 / (1 + exp(-(u[c][0] * v[t][0] + u[c][1] * v[t][1])))
            g = 0.5 * (y - s)
            u[c], v[t] = [round(a + g * b, 3) for a, b in zip(u[c], v[t])], [round(b + g * a, 3) for a, b in zip(u[c], v[t])]  #= Cặp thật kéo lại, cặp giả đẩy ra  #: Lần {k}: "{c}" và "{t}" {"đi cùng nhau, kéo lại gần" if y else "không đi cùng nhau, đẩy ra xa"}. Model đang nghĩ xác suất đi cùng là {s:.2f}.
    c = o = None
    return u  #: Các từ có chung bạn bè giờ chỉ về cùng một hướng, dù chưa từng đứng cạnh nhau.
:::

# 5. Tự code: skip-gram
> Negative sampling, bằng NumPy.

:::code skip-gram
:::

# 6. Trong AI: đếm, PMI, SVD
> Con đường thứ nhất trong 15 dòng.

:::chay dem_roi_nen.py
import numpy as np
cau = [c.split() for c in (  #: 14 câu ngắn, lặp lại 3 lần cho có số lượng.
    "tôi nuôi mèo", "bạn nuôi chó", "mèo ăn cá", "chó ăn thịt", "mèo có lông", "chó có lông", "tôi lái xe",
    "bạn lái tàu", "xe chạy nhanh", "tàu chạy nhanh", "sửa xe hỏng", "sửa tàu hỏng", "nuôi mèo con", "nuôi chó con",
) * 3]
tu = sorted({t for c in cau for t in c})
so = {t: i for i, t in enumerate(tu)}  #: Mỗi từ một số thứ tự.
M = np.zeros((len(tu), len(tu)))
for c in cau:
    for i, a in enumerate(c):
        for j, b in enumerate(c):
            if i != j:
                M[so[a], so[b]] += 1  #: Bảng đếm: từ `a` và từ `b` đứng chung một câu bao nhiêu lần.
P = M / M.sum()  #: Đổi số lần thành xác suất.
ky_vong = P.sum(1, keepdims=True) * P.sum(0)  #: Nếu hai từ không liên quan thì xác suất gặp nhau đáng lẽ là bao nhiêu.
pmi = np.log(np.where(P > 0, P / ky_vong, 1))  #: Gặp nhiều hơn mức tình cờ bao nhiêu lần, lấy log.
pmi[pmi < 0] = 0  #: Chỉ giữ phần dương. Phần âm rất nhiễu vì dữ liệu ít.
U, S, _ = np.linalg.svd(pmi)  #: Mỗi hàng của `pmi` là "danh sách bạn bè" của một từ. SVD nén nó lại.
E = U[:, :4] * S[:4]  #: Chỉ giữ 4 chiều quan trọng nhất. Đây đã là embedding.
E /= np.linalg.norm(E, axis=1, keepdims=True)
for t in ("mèo", "xe"):
    s = E @ E[so[t]]  #: Cosine với mọi từ.
    gan = [f"{tu[i]} {s[i]:.2f}" for i in np.argsort(-s) if tu[i] != t][:3]
    print(t, "gần:", gan)
print("mèo và chó đứng cạnh nhau", int(M[so["mèo"], so["chó"]]), "lần")  #: Không lần nào. Chúng gần nhau vì có chung bạn bè.
:::

Mèo gần chó nhất dù hai từ **chưa từng** đứng chung một câu.

# 7. Lỗi hay gặp
> Đo sai cách thì kết luận sai.

:::hoi loi-1
So hai vector bằng dot product. In ra gì?
```
import numpy as np
meo, cho, la = np.array([1.0, 0.1]), np.array([0.9, 0.2]), np.array([9.0, 9.0])
print(meo @ cho > meo @ la)
```
- [ ] True :: Tính lại: 0,92 và 9,9.
- [x] False :: Từ rất thường gặp như "là" có vector dài nên dot product với ai cũng lớn. Dùng cosine, tức chuẩn hóa độ dài trước.
- [ ] Báo lỗi :: Cùng shape nên tính được.
:::

:::hoi loi-2 tay
"Tốt" và "xấu" có cosine rất cao. Embedding hỏng rồi?
- [ ] Đúng, hai từ trái nghĩa phải có vector ngược hướng, tức là cosine gần -1 :: Chúng đứng ở những chỗ giống hệt nhau.
- [x] Không hỏng: hai từ xuất hiện trong cùng ngữ cảnh ("phim này rất ...") :: Embedding kiểu này đo **cùng chủ đề, cùng vai trò**, không đo cùng nghĩa. Muốn phân biệt khen chê thì phải train thêm cho việc đó.
- [ ] Do ít dữ liệu :: Nhiều dữ liệu vẫn vậy.
:::

# 8. Bài tập
> Bài giữa dựng bảng PMI, bài cuối đo định kiến.

:::baitap cap-tu ppmi do-dinh-kien
:::

# 9. Kiểm tra
> Nhớ ly rượu ngô.

:::giaithich giai-thich
Vì sao chỉ nhìn các từ đứng cạnh mà máy học được nghĩa? Nó học được gì và không học được gì?
- Từ có nghĩa giống nhau thường xuất hiện ở những ngữ cảnh giống nhau.
- Máy kéo vector của các từ hay đi cùng lại gần, đẩy các cặp ngẫu nhiên ra xa.
- Kết quả là từ cùng vai trò, cùng chủ đề nằm gần nhau.
- Mỗi từ chỉ có một vector nên từ nhiều nghĩa bị trộn, từ trái nghĩa vẫn gần nhau, định kiến trong dữ liệu cũng bị học theo.
:::

:::hoi kt-1 tay
PMI của cặp (a, b) bằng 0 nghĩa là gì?
- [ ] Hai từ không bao giờ gặp nhau :: Khi đó PMI là âm vô cùng.
- [x] Hai từ gặp nhau đúng bằng mức tình cờ :: log 1 = 0. Dương là hút nhau, âm là tránh nhau.
- [ ] Hai từ giống hệt nhau :: PMI không đo điều đó.
:::
