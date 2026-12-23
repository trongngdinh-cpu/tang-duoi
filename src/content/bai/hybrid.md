---
title: Tìm theo chữ cộng tìm theo nghĩa
phase: 10
order: 4
summary: BM25 bắt mã số và tên riêng, embedding bắt đồng nghĩa. Ghép thứ hạng của hai bên bằng một công thức một dòng.
pattern: ghép thứ hạng, đừng ghép điểm
needs: [chon-embedding, xu-ly-van-ban]
mainTask: rrf
lab:
  id: hybrid
  title: Hai bảng xếp hạng thành một
  text: Mỗi bên bỏ phiếu theo thứ hạng. Đoạn được cả hai bên thích sẽ nổi lên.
sources:
  - "Reciprocal Rank Fusion | https://dl.acm.org/doi/10.1145/1571941.1572114 | Bài báo gốc hai trang của RRF"
  - "Introducing Contextual Retrieval | https://www.anthropic.com/engineering/contextual-retrieval | Số đo khi ghép BM25 với embedding và rerank"
---

# 1. Hai người bạn chỉ đường
> Một người nhớ tên đường chính xác. Một người nhớ "gần chỗ có cây đa to".

:::hoi doan-1 tay
Tìm "lỗi E-4012 khi đăng nhập". Bên nào tìm tốt hơn?
- [x] Tìm theo chữ: E-4012 xuất hiện đúng một chỗ :: Embedding thấy "một mã lỗi nào đó" và trả về E-4021, E-1204.
- [ ] Tìm theo nghĩa, vì nó hiểu "đăng nhập" là gì :: Hợp hơn với câu "không vào được tài khoản".
- [ ] Như nhau :: Mỗi bên mù ở một chỗ khác nhau, đó là điều hay.
:::

:::hoi nhac-1 tay
Nhắc bài Xử lý văn bản. BM25 cho điểm cao khi nào?
- [x] Từ trong câu hỏi xuất hiện nhiều trong đoạn, hiếm trong cả kho, và đoạn không quá dài :: Ba yếu tố: tf, idf, độ dài. Không có chút nghĩa nào trong đó.
- [ ] Khi hai câu đồng nghĩa :: Nó không biết đồng nghĩa.
- [ ] Đoạn càng dài thì điểm càng cao, vì đoạn dài chứa được nhiều từ của câu hỏi hơn đoạn ngắn :: Đoạn dài bị trừ điểm.
:::

# 2. Hai giám khảo khác thang điểm
> Giám khảo A chấm từ 0 tới 10, dễ tính. Giám khảo B chấm từ 0 tới 100, khó tính.

Cộng điểm hai người thì B quyết định hết. Đổi thang thì cũng khó: hôm nay B chấm cao nhất 40, mai 95.

Cách đơn giản: bỏ điểm, chỉ dùng **thứ hạng**. "Em này A xếp nhất, B xếp ba." Thứ hạng thì thang nào cũng như nhau.

# 3. Reciprocal Rank Fusion
> Một dòng công thức, hầu như không cần chỉnh gì.

## Mỗi cách mù một kiểu

| Người dùng hỏi | Tìm theo chữ (BM25) | Tìm theo nghĩa (embedding) |
|---|---|---|
| "lỗi ERR_4417" | Trúng ngay, vì mã đó chỉ có ở một chỗ | Hay trượt: với nó mọi mã lỗi đều giống nhau |
| "xe hơi" mà tài liệu viết "ô tô" | Trượt hoàn toàn | Trúng |
| "CSE122" | Trúng | Hay lẫn với CSE121, CSE123 |
| "làm sao để được nghỉ mà không bị phạt" | Trượt, tài liệu viết "vắng có phép" | Trúng |

Hai cách sai ở **những chỗ khác nhau**, nên ghép lại thì bù được cho nhau. Đúng ý của random forest.

**BM25** là TF-IDF được chỉnh cho khéo: từ lặp lại nhiều lần thì điểm tăng chậm dần, và đoạn dài không được lợi chỉ vì dài.

## Tính tay RRF

Theo chữ xếp: A, B, C. Theo nghĩa xếp: C, A, D. Lấy $k = 60$.

- A: $1/61 + 1/62 = 0{,}03252$
- C: $1/63 + 1/61 = 0{,}03227$
- B: $1/62 = 0{,}01613$
- D: $1/63 = 0{,}01587$

A và C có mặt ở cả hai danh sách nên vượt hẳn lên trên.


$$
\text{RRF}(d) = \sum_{i} \frac{w_i}{k + \text{hạng}_i(d)}
$$

$d$ là một đoạn văn, tổng chạy qua từng danh sách $i$, $w_i$ là mức tin vào danh sách đó (ví dụ trên cho cả hai bằng 1), $\text{hạng}_i(d)$ là đoạn đó đứng thứ mấy. $k$ thường là 60. Nó làm phẳng phần đầu: hạng 1 được 1/61, hạng 2 được 1/62, gần như nhau. Nhờ vậy một bên quá tự tin không lấn át được bên kia, còn đoạn **được cả hai bên** xếp khá sẽ vượt lên trên đoạn chỉ một bên xếp nhất.

Không có trong danh sách của một bên thì bên đó góp 0.

**Cách khác**: đưa điểm mỗi bên về 0 tới 1 rồi lấy $\alpha \cdot \text{nghĩa} + (1-\alpha) \cdot \text{chữ}$. Có thể tốt hơn chút nếu bạn có dữ liệu để chỉnh $\alpha$. Không có thì cứ RRF.

**Tiếng Việt và BM25**: "bóng đá" là hai âm tiết, một từ. Chỉ tách theo dấu cách thì "bóng" khớp cả "bóng đèn". Hai cách: dùng thư viện tách từ, hoặc thêm **cặp âm tiết liền nhau** vào chỉ mục. Người dùng còn hay gõ không dấu, nên thêm cả bản bỏ dấu với trọng số nhỏ.

:::hoi vi-sao tay
Vì sao ghép hai cách tìm gần như luôn tốt hơn từng cách?
- [ ] Vì chạy hai lần thì chắc chắn hơn chạy một lần :: Chạy cùng một cách hai lần thì chẳng được gì.
- [x] Vì chúng sai ở những câu **khác nhau** :: Giống ý tưởng của Random Forest: nhiều người đoán, lỗi độc lập, gộp lại thì khá hơn. Ghép hai cách sai giống nhau thì vô ích.
- [ ] Vì có nhiều kết quả hơn :: Cuối cùng vẫn chỉ lấy vài đoạn đầu.
:::

# 4. Bỏ phiếu theo hạng
> Thử k nhỏ để thấy hạng nhất lấn át thế nào.

:::thuat khoa=rrf
## Ghép hai danh sách
goi: ghep(chu, nghia, k)
nhap: chu = ["A", "B", "C", "D"] :: Tìm theo chữ, tốt nhất trước
nhap: nghia = ["E", "C", "B", "F"] :: Tìm theo nghĩa
nhap: k = 60 :: Hằng số làm phẳng
mau: k rất nhỏ | k=0
mau: Hai bên giống nhau | nghia=["A", "B", "C", "D"]
mau: Hai bên không có gì chung | chu=["A", "B"] | nghia=["C", "D"]
kiem: 1 <= len(chu) <= 6 and 1 <= len(nghia) <= 6 and len(set(chu)) == len(chu) and len(set(nghia)) == len(nghia) and 0 <= k <= 100 :: Mỗi bên tới 6 mục khác nhau, k từ 0 tới 100.
ve: hang chu | sang=[r] if ben == "chữ" else [] | ten=Tìm theo chữ
ve: hang nghia | sang=[r] if ben == "nghĩa" else [] | ten=Tìm theo nghĩa
ve: tu {d: round(1000 * v, 1) for d, v in sorted(diem.items(), key=lambda x: -x[1])} | sang=[d] if d else [] | ten=Phiếu, nhân 1 000 cho dễ nhìn
---
#%%
def ghep(chu, nghia, k):
    diem, r, ben, d = {}, None, "", None
    for ben, ds in (("chữ", chu), ("nghĩa", nghia)):
        for r, d in enumerate(ds):
            diem[d] = diem.get(d, 0) + 1 / (k + r + 1)  #= Hạng r được 1/(k + r) phiếu  #: Bên {ben} xếp {d} hạng {r + 1}: thêm {1000 / (k + r + 1):.1f}. Tổng {1000 * diem[d]:.1f}.
    ben, d, r = "", None, None
    xep = sorted(diem, key=lambda x: -diem[x])  #= Xếp theo tổng phiếu
    chung = [x for x in chu if x in nghia]
    return xep  #: Thứ tự cuối: {', '.join(xep)}. {f'{xep[0]} thắng vì cả hai bên đều chọn, dù không bên nào xếp nhất.' if xep[0] in chung and chu[0] != xep[0] and nghia[0] != xep[0] else 'k nhỏ thì hạng nhất của một bên là đủ thắng.' if k < 3 else ''}
:::

# 5. Tự code: RRF có trọng số
> Nhận bao nhiêu danh sách cũng được.

:::code rrf
:::

# 6. Trong AI: đo trên kho có cả hai loại câu hỏi
> Một nửa hỏi bằng mã số, một nửa hỏi bằng từ đồng nghĩa.

:::chay hai_loai_cau_hoi.py
import numpy as np
r = np.random.default_rng(0)
n = 3000  #: 3000 đoạn, mỗi đoạn có một vector nghĩa.
nghia = r.normal(size=(n, 24))
nghia /= np.linalg.norm(nghia, axis=1, keepdims=True)
def hang(s):  #: Đổi điểm thành thứ hạng: 0 là cao nhất.
    return np.argsort(np.argsort(-s))
def hoi(kieu, i):  #: Tạo một câu hỏi mà đáp án là đoạn `i`, trả về thứ hạng của mọi đoạn theo hai cách tìm.
    mo = 0.15 if kieu == "nghĩa" else 0.6  #: Hỏi bằng mã số thì phần nghĩa rất mờ.
    q = nghia[i] + r.normal(0, mo, 24)
    chu = r.exponential(1, n) * (r.random(n) < 0.1)  #: Điểm theo chữ: 10% số đoạn tình cờ trùng vài từ.
    chu[i] += 9 if kieu == "mã" else r.exponential(0.5)  #: Hỏi bằng mã thì đoạn đúng trùng chữ rất mạnh. Hỏi bằng từ khác thì hầu như không trùng.
    return hang(chu), hang(nghia @ q)
kq = {k: {"chữ": 0, "nghĩa": 0, "RRF": 0} for k in ("mã", "nghĩa")}
for kieu in kq:
    for i in r.choice(n, 400, replace=False):
        a, b = hoi(kieu, i)
        s = 1 / (61 + a) + 1 / (61 + b)  #: RRF. Hạng ở đây đếm từ 0 nên cộng 61.
        for t, h in (("chữ", a), ("nghĩa", b), ("RRF", hang(s))):
            kq[kieu][t] += h[i] < 5  #: Đoạn đúng có nằm trong 5 kết quả đầu không.
print("trong 5 kết quả đầu   hỏi bằng mã   hỏi bằng từ khác   trung bình")
for t in ("chữ", "nghĩa", "RRF"):
    a, b = kq["mã"][t] / 400, kq["nghĩa"][t] / 400
    print(f"{t:20}{a:12.0%}{b:17.0%}{(a + b) / 2:14.0%}")
:::

RRF không phải lúc nào cũng thắng ở **từng** loại câu hỏi, nhưng nó không bị mù ở loại nào.

# 7. Lỗi hay gặp
> Những thứ làm BM25 tiếng Việt kém đi.

:::hoi loi-1 tay
Người dùng gõ "hoc phi", kho ghi "học phí". BM25 trả về rỗng. Cách sửa gọn nhất?
- [x] Đánh chỉ mục thêm bản bỏ dấu, và bỏ dấu câu hỏi khi nó không có dấu nào :: Giữ cả bản có dấu để "má" và "ma" vẫn phân biệt được khi người dùng gõ đủ dấu.
- [ ] Bắt người dùng gõ có dấu :: Họ sẽ bỏ đi.
- [ ] Bỏ dấu toàn bộ kho và mọi câu hỏi, từ nay chỉ giữ lại đúng một bản không dấu :: Mất khả năng phân biệt "bán", "bàn", "bạn".
:::

:::hoi loi-2
Cộng thẳng điểm. In ra gì?
```
bm25 = {"A": 18.2, "B": 17.9, "C": 2.1}
cos = {"A": 0.31, "B": 0.32, "C": 0.88}
print(max(bm25, key=lambda d: bm25[d] + cos[d]))
```
- [ ] C :: 0,88 không bù nổi cho 16 điểm BM25.
- [x] A :: Điểm cosine gần như không có tiếng nói. Khác thang thì đừng cộng.
- [ ] B :: A là 18,51, B là 18,22.
:::

# 8. Bài tập
> Bài cuối tự làm chỉ mục đảo, có thêm và xóa.

:::baitap gop-diem tach-tu-viet chi-muc-dao
:::

# 9. Kiểm tra
> Nhớ hai người bạn chỉ đường.

:::giaithich giai-thich
Vì sao nên kết hợp tìm theo chữ và tìm theo nghĩa? RRF ghép chúng thế nào và vì sao không cộng điểm?
- Tìm theo chữ mạnh ở mã số, tên riêng, từ hiếm; tìm theo nghĩa mạnh khi người dùng nói bằng từ khác.
- Chúng sai ở những câu khác nhau nên ghép lại bù cho nhau.
- RRF cộng 1 chia cho (k cộng thứ hạng) của mỗi bên, đoạn được nhiều bên chọn sẽ lên đầu.
- Không cộng điểm vì hai bên khác thang và thang thay đổi theo từng câu hỏi.
:::

:::hoi kt-1 tay
Ghép hai mô hình embedding rất giống nhau bằng RRF. Kết quả?
- [ ] Tốt gấp đôi, vì có hai mô hình cùng kiểm tra cho nhau :: Chúng sai ở cùng những chỗ.
- [x] Gần như không khá hơn, mà tốn gấp đôi :: Phải ghép những cách tìm **khác kiểu nhau**.
- [ ] Kém hơn hẳn :: Thường thì ngang nhau.
:::
