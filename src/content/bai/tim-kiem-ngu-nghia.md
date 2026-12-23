---
title: Tìm kiếm theo nghĩa
phase: 8
order: 7
summary: Hỏi "môn thể thao vua" ra bài về bóng đá. Cả câu thành một vector, tìm là tìm hàng xóm gần nhất.
pattern: nhúng cả hai bên vào cùng một không gian rồi so cosine
needs: [quan-ly-context, word-embedding]
mainTask: may-tim
lab:
  id: tim-kiem-ngu-nghia
  title: Câu hỏi đi tìm hàng xóm
  text: Mỗi mũi tên là một câu. Xoay câu hỏi, xem ai gần nhất.
sources:
  - "Sentence-BERT | https://arxiv.org/abs/1908.10084 | Vector cho cả câu, học bằng cặp"
  - "MTEB, Massive Text Embedding Benchmark | https://arxiv.org/abs/2210.07316 | So các mô hình embedding trên nhiều việc"
---

# 1. Hai từ không trùng chữ nào
> Tìm "xe hơi cũ giá rẻ". Có bài đăng "bán ô tô đã qua sử dụng, giá mềm".

:::hoi doan-1 tay
TF-IDF cho hai câu này điểm bao nhiêu?
- [ ] Rất cao vì cùng nghĩa :: TF-IDF không biết nghĩa.
- [x] Gần 0, chỉ trùng chữ "giá" :: Người đọc thấy hai câu gần như một. Cần một thước đo theo **nghĩa**.
- [ ] Đúng 1 :: Chỉ khi hai câu giống hệt.
:::

:::hoi nhac-1 tay
Nhắc bài Không gian nghĩa của từ. Lấy trung bình vector của các từ trong câu thì được vector câu. Yếu ở đâu?
- [x] Mất thứ tự, và từ nhiều nghĩa bị trộn :: "Chó cắn người" và "người cắn chó" ra cùng một vector. Mô hình embedding câu dùng Transformer nên phân biệt được.
- [ ] Không lấy trung bình được :: Lấy được, chỉ là thô.
- [ ] Vector quá dài :: Vẫn bằng số chiều cũ.
:::

# 2. Xếp sách theo chủ đề
> Thư viện xếp theo chữ cái thì "Bếp Việt" nằm cạnh "Bệnh tim".

Xếp theo chủ đề thì sách nấu ăn đứng cạnh nhau, dù tên không trùng chữ nào. Cầm một quyển, muốn tìm quyển tương tự thì chỉ việc nhìn sang bên cạnh.

Mô hình embedding là người thủ thư: đọc cả đoạn văn, quyết định **chỗ đứng** của nó trong một căn phòng một nghìn chiều.

# 3. Từ câu tới vector
> Và cách dạy một mô hình làm việc đó.

## Từ embedding của từ tới embedding của câu

Phase 7 cho mỗi **từ** một vector. Giờ cần mỗi **đoạn văn** một vector, sao cho câu hỏi và đoạn chứa câu trả lời nằm gần nhau, dù không trùng chữ nào.

Cách thô: lấy trung bình vector các từ. Cách tốt: cho cả đoạn đi qua một Transformer được train riêng cho việc này. Dùng thì chỉ một dòng:

```python
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("intfloat/multilingual-e5-small")
v = model.encode(["query: hoàn tiền thế nào", "passage: Khách được trả lại tiền trong 7 ngày"], normalize_embeddings=True)
print(v[0] @ v[1])      # một con số: càng gần 1 càng giống nghĩa
```

Hai chữ `query:` và `passage:` không phải trang trí. Model này được train với hai tiền tố đó, bỏ đi là kém thấy rõ.

## Tính tay một lần

Câu hỏi $q = (0{,}8;\ 0{,}6)$. Đoạn A $= (0{,}6;\ 0{,}8)$. Đoạn B $= (1;\ 0)$. Cả ba đều dài đúng 1.

$q \cdot A = 0{,}48 + 0{,}48 = 0{,}96$. $q \cdot B = 0{,}8$. A gần hơn, trả về A trước.

Với 100 nghìn đoạn thì vẫn chỉ là một phép nhân ma trận với vector, mất vài mili giây.


$$
\text{điểm}(q, d) = \frac{q \cdot d}{\|q\| \, \|d\|}
$$

Hầu hết mô hình trả về vector đã có độ dài 1, khi đó cosine chính là dot product.

**Dạy thế nào?** Từ các cặp (câu hỏi, đoạn trả lời). Trong một batch, câu hỏi $i$ phải gần đoạn $i$ và xa mọi đoạn khác:

$$
L = -\log \frac{e^{q_i \cdot d_i / \tau}}{\sum_j e^{q_i \cdot d_j / \tau}}
$$

$q_i$ là vector câu hỏi thứ $i$, $d_j$ là vector đoạn văn thứ $j$, $\tau$ là nhiệt độ: nhỏ thì phạt gắt hơn. Chính là cross-entropy với "lớp đúng" là đoạn của mình. Cả batch làm ví dụ sai cho nhau, không tốn thêm gì.

**Bốn điều cần biết khi dùng:**

- Câu hỏi và tài liệu phải dùng **cùng một mô hình**. Đổi mô hình là phải nhúng lại toàn bộ.
- Nhiều mô hình cần tiền tố khác nhau cho câu hỏi và tài liệu. Quên là kém đi thấy rõ, đọc kỹ hướng dẫn.
- Chọn mô hình có **tiếng Việt**. Mô hình chỉ học tiếng Anh sẽ cho kết quả gần như ngẫu nhiên.
- Đoạn văn dài quá giới hạn thì phần sau bị cắt âm thầm.

:::hoi vi-sao tay
Điểm cosine cao nhất là 0,43. Kết luận tài liệu không liên quan?
- [ ] Đúng, dưới 0,5 nghĩa là chưa giống tới một nửa nên không liên quan :: Không có mốc chung nào cả.
- [x] Chưa biết: mỗi mô hình có thang điểm riêng, phải đo trên dữ liệu của bạn :: Có mô hình cho mọi cặp trên 0,7, kể cả không liên quan. Chọn ngưỡng bằng một tập có nhãn.
- [ ] Phải là 1 mới dùng được :: Chỉ hai câu giống hệt mới gần 1.
:::

# 4. Câu hỏi quay trong không gian
> Hai chiều: ngang là "xe cộ", dọc là "nấu ăn".

:::thuat khoa=may-tim
## Tìm hàng xóm gần nhất
goi: tim(hoi, k)
nhap: hoi = [2, 0.3] :: Vector câu hỏi
nhap: k = 2 :: Lấy mấy kết quả
mau: Hỏi về nấu ăn | hoi=[0.2, 1.5]
mau: Câu hỏi nằm giữa | hoi=[1, 1]
mau: Không giống gì cả | hoi=[-1, -1]
kiem: len(hoi) == 2 and max(map(abs, hoi)) <= 3 and any(hoi) and 1 <= k <= 5 :: Hai số tới 3, không cùng bằng 0, k từ 1 tới 5.
ve: mui [[*v, str(j + 1)] for j, v in enumerate(VEC)] + [[*q, "HỎI"]] | khung=1.3 | sang=[5] + ([i] if i is not None else []) | ten=Mọi vector đã đưa về độ dài 1
ve: tu {f"{j + 1}. {t}": diem.get(t, "?") for j, t in enumerate(TEN)} | sang=[f"{i + 1}. {TEN[i]}"] if i is not None else [] | ten=Cosine với câu hỏi
ve: hang ra | ten=Kết quả
---
from math import hypot
TEN = ["bán ô tô cũ", "sửa xe máy", "nấu phở bò", "quán ăn đêm", "xe bán bánh mì"]
VEC = [[0.99, 0.1], [0.95, 0.31], [0.1, 0.99], [0.3, 0.95], [0.75, 0.66]]
#%%
def tim(hoi, k):
    i, diem, ra = None, {}, []
    d = hypot(*hoi)
    q = [round(v / d, 3) for v in hoi]  #= Đưa câu hỏi về độ dài 1  #: Chia cho độ dài {d:.2f}, được {q}.
    for i, v in enumerate(VEC):  #= So với từng tài liệu
        diem[TEN[i]] = round(q[0] * v[0] + q[1] * v[1], 3)  #= Cosine là dot product của hai vector độ dài 1  #: "{TEN[i]}": {diem[TEN[i]]}.
    i = None
    ra = [f"{t} ({s})" for t, s in sorted(diem.items(), key=lambda x: -x[1])[:k]]  #= Lấy k điểm cao nhất  #: {"Vẫn trả về kết quả dù chẳng giống gì. Tìm hàng xóm thì lúc nào cũng có hàng xóm, phải tự đặt ngưỡng." if max(diem.values()) < 0.3 else "Gần nhất: " + ra[0] + "."}
    return ra
:::

# 5. Tự code: máy tìm trong bộ nhớ
> Tới vài trăm nghìn đoạn thì chưa cần cơ sở dữ liệu nào cả.

:::code may-tim
:::

# 6. Trong AI: embedding học được từ cặp
> Train một mô hình embedding tí hon ngay ở đây.

:::chay hoc_embedding.py
import numpy as np
cap = [  #: Mỗi cặp là hai cách nói về cùng một chuyện. Không cặp nào có từ chung.
    ("xe hơi cũ", "ô tô đã qua sử dụng"), ("môn thể thao vua", "bóng đá"),
    ("nấu phở", "nước dùng bò hầm xương"), ("đau đầu", "thuốc giảm đau"),
    ("xe hơi giá rẻ", "ô tô giá mềm"), ("đội tuyển thể thao", "trận bóng đá"),
    ("món phở ngon", "bát bò hầm"), ("bị đau", "uống thuốc"),
]
tu = sorted({w for c in cap for s in c for w in s.split()})
def tui(s):  #: Túi từ: đếm từng từ trong câu.
    v = np.zeros(len(tu))
    for w in s.split():
        if w in tu:
            v[tu.index(w)] += 1
    return v
def don(x):  #: Đưa mỗi hàng về độ dài 1.
    return x / np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-9)
Q = np.array([tui(a) for a, _ in cap])
D = np.array([tui(b) for _, b in cap])
r = np.random.default_rng(0)
W = r.normal(0, 0.1, (len(tu), 12))  #: Toàn bộ model: một ma trận đổi túi từ thành vector 12 số.
def loss(W):
    s = don(Q @ W) @ don(D @ W).T / 0.2  #: Bảng điểm: mọi câu hỏi với mọi đoạn. Đường chéo là các cặp đúng.
    s = s - s.max(1, keepdims=True)
    return -(np.diag(s) - np.log(np.exp(s).sum(1))).mean()  #: Cross-entropy: mỗi câu phải chọn trúng đoạn của mình giữa tám đoạn.
def xem(ten, W):
    hoi, kho = ["xe hơi", "thể thao", "phở"], ["ô tô", "bóng đá", "bò hầm xương", "thuốc"]
    S = don(np.array([tui(h) for h in hoi]) @ W) @ don(np.array([tui(k) for k in kho]) @ W).T
    print(ten)
    for i, h in enumerate(hoi):  #: Mỗi câu hỏi in ra đoạn gần nhất và độ giống.
        print(f"   {h:9} → {kho[S[i].argmax()]:13} ({S[i].max():+.2f})")
xem("trước khi học", W)
print(f"loss {loss(W):.2f}")
for _ in range(400):  #: Đi thử một chút theo hướng ngẫu nhiên, xem loss dốc bao nhiêu, rồi bước theo. Chậm nhưng ngắn gọn, đủ cho mạng tí hon.
    d = r.normal(size=W.shape)
    doc = (loss(W + 1e-4 * d) - loss(W - 1e-4 * d)) / 2e-4
    W -= 0.6 * doc * d / d.size ** 0.5
xem("sau khi học", W)
print(f"loss {loss(W):.2f}")
:::

Không cặp nào có từ chung. Mô hình học được rằng chúng đi với nhau chỉ từ việc **được ghép cặp**.

# 7. Lỗi hay gặp
> Tìm được không có nghĩa là tìm đúng.

:::hoi loi-1 tay
Người dùng tìm "mã đơn DH-20931". Tìm theo nghĩa trả về các đơn DH-20913, DH-20391. Vì sao?
- [x] Embedding bắt được "đây là mã đơn hàng" chứ không phân biệt nổi từng chữ số :: Mã số, tên riêng, lỗi kỹ thuật thì tìm theo chữ (BM25) tốt hơn. Vì vậy hệ thống thật dùng **cả hai**, gọi là hybrid search.
- [ ] Mô hình embedding bị hỏng, vì hai chuỗi khác nhau thì vector bắt buộc phải nằm rất xa nhau :: Nó làm đúng việc được dạy.
- [ ] Thiếu dữ liệu :: Thêm dữ liệu cũng không giúp mấy.
:::

:::hoi loi-2
Quên chuẩn hóa. In ra gì?
```
import numpy as np
q = np.array([1.0, 0])
ngan_dung, dai_sai = np.array([0.9, 0.1]), np.array([3.0, 9.0])
print(q @ ngan_dung > q @ dai_sai)
```
- [ ] True :: 0,9 so với 3.
- [x] False :: Vector dài thắng dù lệch hướng. Chuẩn hóa một lần lúc lưu và một lần lúc hỏi.
- [ ] Báo lỗi :: Cùng shape.
:::

# 8. Bài tập
> Bài giữa đo chất lượng, bài cuối là loss dùng để dạy embedding.

:::baitap chon-nguong recall-mrr loss-cap
:::

# 9. Kiểm tra
> Nhớ thư viện xếp theo chủ đề.

:::giaithich giai-thich
Tìm kiếm theo nghĩa hoạt động thế nào? Khi nào tìm theo chữ lại tốt hơn?
- Mô hình embedding biến mỗi đoạn văn và câu hỏi thành vector trong cùng một không gian.
- Đoạn có nghĩa gần nhau thì vector gần nhau, tìm bằng cosine cao nhất.
- Bắt được từ đồng nghĩa dù không trùng chữ nào.
- Mã số, tên riêng, từ chuyên ngành hiếm thì tìm theo chữ chính xác hơn, nên thường kết hợp cả hai.
:::

:::hoi kt-1 tay
Đổi sang mô hình embedding mới tốt hơn. Phải làm gì với một triệu vector đã lưu?
- [ ] Giữ nguyên, chỉ đổi cho câu hỏi :: Hai không gian khác nhau, so cosine vô nghĩa.
- [x] Nhúng lại toàn bộ bằng mô hình mới :: Nên lưu kèm tên mô hình với mỗi vector, và chuyển dần sang bảng mới trước khi tắt bảng cũ.
- [ ] Nhân với một ma trận là xong :: Có nghiên cứu về việc này, nhưng không phải cách làm thông thường.
:::
