---
title: Rerank, đọc kỹ trước khi chọn
phase: 10
order: 5
summary: Vòng một nhanh và ẩu, vòng hai chậm và kỹ. Cách rẻ nhất để RAG của bạn khá lên thấy rõ.
pattern: phễu, càng vào sâu càng ít và càng kỹ
needs: [hybrid, self-attention]
mainTask: xep-lai
lab:
  id: rerank
  title: Chọn đoạn vừa hay vừa không trùng
  text: MMR cân giữa liên quan và mới mẻ. Kéo lambda để thấy đánh đổi.
videos:
  - "Uh9bYiVrW_s | RAG But Better: Rerankers with Cohere AI | James Briggs | Cả video | Vẽ rõ vì sao tìm hai giai đoạn lại hơn một. | Vì sao không rerank luôn cả kho?"
sources:
  - "Passage Re-ranking with BERT | https://arxiv.org/abs/1901.04085 | Cross-encoder cho việc xếp lại"
  - "The Use of MMR | https://dl.acm.org/doi/10.1145/290941.291025 | Bài báo gốc về MMR"
  - "RankGPT | https://arxiv.org/abs/2304.09542 | Dùng LLM xếp hạng bằng cửa sổ trượt"
---

# 1. Tuyển một người trong 500 hồ sơ
> Phỏng vấn cả 500 thì mất ba tháng. Chỉ đọc CV rồi chọn luôn thì liều.

:::hoi doan-1 tay
Công ty làm gì?
- [x] Lọc CV còn 20, phỏng vấn 20, chọn 1 :: Bước rẻ cho số đông, bước đắt cho số ít. Phễu tìm kiếm y hệt.
- [ ] Phỏng vấn hết :: Đúng nhất, không làm nổi.
- [ ] Bốc thăm :: Rẻ nhất.
:::

:::hoi nhac-1 tay
Nhắc bài Self-attention. Vì sao cho câu hỏi và đoạn văn vào **cùng một** Transformer thì hiểu kỹ hơn là nhúng riêng từng bên?
- [x] Mỗi từ của câu hỏi nhìn thẳng vào từng từ của đoạn văn :: Nhúng riêng thì đoạn văn bị nén thành một vector **trước khi** biết người ta sẽ hỏi gì.
- [ ] Vì mô hình chung có nhiều tham số hơn hai mô hình nhúng riêng :: Có thể cùng cỡ.
- [ ] Vì chạy nhanh hơn :: Ngược lại, chậm hơn nhiều.
:::

# 2. Ghi chú và nói chuyện trực tiếp
> Đọc ghi chú về một người thì nhanh. Ngồi nói chuyện thì mới biết.

**Bi-encoder** (embedding): mỗi bên thành một vector riêng, tính sẵn được, so rất nhanh. Là tờ ghi chú.

**Cross-encoder** (reranker): đọc câu hỏi và đoạn văn **cùng lúc**, cho ra một điểm. Không tính sẵn được gì, mỗi cặp một lần chạy model. Là cuộc phỏng vấn.

# 3. Cái phễu
> Mỗi tầng bỏ đi phần lớn, và chỉ được phép bỏ nhầm rất ít.

## Vì sao embedding xếp chưa chuẩn

Embedding nén cả đoạn văn thành **một** vector, trước khi biết người ta sẽ hỏi gì. Hai câu "được nghỉ tối đa 6 buổi" và "không được nghỉ quá 6 buổi trừ khi có phép" ra hai vector gần như nhau. Câu hỏi "có phép thì sao?" cần phân biệt chúng, nhưng chi tiết đó đã mất lúc nén.

**Reranker** đọc câu hỏi và đoạn văn **cùng một lúc**, từng từ của bên này nhìn từng từ của bên kia bằng attention. Chính xác hơn hẳn. Cái giá: 1 triệu đoạn thì phải chạy model 1 triệu lần cho **mỗi** câu hỏi.

Vì vậy phải ghép: cách nhanh lọc từ 1 triệu còn 100, cách kỹ xếp lại 100.

```python
from sentence_transformers import CrossEncoder
m = CrossEncoder("BAAI/bge-reranker-v2-m3")
diem = m.predict([(cau_hoi, d) for d in uv])     # mỗi cặp một điểm
```


$$
10^6 \xrightarrow{\text{BM25 + vector}} 100 \xrightarrow{\text{rerank}} 5 \xrightarrow{\text{LLM}} \text{câu trả lời}
$$

**Vòng một lo recall**: đoạn đúng phải nằm trong 100 đoạn này. Sót ở đây thì không ai cứu được. **Vòng hai lo precision**: đẩy đoạn đúng lên 5 vị trí đầu.

Vì vậy chẩn đoán cũng hai bước: recall@100 thấp thì sửa vòng một, recall@100 cao mà recall@5 thấp thì thêm rerank.

**Đa dạng (MMR).** Năm đoạn đầu có khi là năm bản của cùng một câu. Chọn lần lượt, mỗi lần lấy đoạn cao nhất theo:

$$
\lambda \cdot \text{giống}(d, q) - (1-\lambda) \cdot \max_{s \in \text{đã chọn}} \text{giống}(d, s)
$$

$q$ là câu hỏi, $d$ là đoạn đang xét, $s$ là các đoạn đã chọn. Vế đầu thưởng cho đoạn hợp câu hỏi, vế sau phạt đoạn giống thứ đã có. $\lambda$ gần 1 thì chỉ quan tâm hợp câu hỏi.

**Dùng LLM làm reranker** cũng được: đưa 20 đoạn, bảo nó xếp thứ tự. Chất lượng tốt, chậm và đắt hơn.

:::hoi vi-sao tay
Rerank 1 000 đoạn thay vì 100 thì chắc chắn tốt hơn?
- [ ] Đúng, càng nhiều đoạn được chấm lại thì càng ít khả năng bỏ sót đoạn đúng, nên luôn tốt hơn :: Đắt gấp mười, và chưa chắc tốt hơn.
- [x] Không chắc: chậm gấp mười, và thêm nhiều đoạn lạ thì reranker có thêm cơ hội chọn nhầm :: Đo recall ở 50, 100, 200 rồi chọn chỗ đường cong bắt đầu phẳng.
- [ ] Sai, luôn kém hơn :: Thường nhỉnh hơn một chút rồi phẳng.
:::

# 4. MMR chọn từng đoạn
> A, B gần như chép của nhau. C ít liên quan hơn nhưng nói chuyện khác.

:::thuat
## Vừa hay vừa mới
goi: chon(lam, k)
nhap: lam = 0.5 :: Lambda, 1 là chỉ quan tâm tới liên quan
nhap: k = 3 :: Chọn mấy đoạn
mau: Chỉ tính liên quan | lam=1
mau: Nghiêng hẳn về đa dạng | lam=0.2
kiem: 0 <= lam <= 1 and 1 <= k <= 5 :: Lambda từ 0 tới 1, k từ 1 tới 5.
ve: bang [[d, Q[d], round(max([S[d][s] for s in da], default=0), 2), diem.get(d, "")] for d in Q] | cot=["đoạn", "giống câu hỏi", "giống đoạn đã chọn", "điểm MMR"] | tu=[(list(Q).index(d), c) for d in da for c in range(4)] | ten=Các ứng viên
ve: hang da | ten=Đã chọn
---
Q = {"A": 0.95, "B": 0.93, "C": 0.7, "D": 0.65, "E": 0.3}
P = {("A", "B"): 0.98, ("A", "C"): 0.3, ("A", "D"): 0.35, ("A", "E"): 0.1, ("B", "C"): 0.3, ("B", "D"): 0.35, ("B", "E"): 0.1, ("C", "D"): 0.9, ("C", "E"): 0.2, ("D", "E"): 0.2}
S = {a: {b: 1 if a == b else P.get((a, b), P.get((b, a))) for b in Q} for a in Q}
#%%
def chon(lam, k):
    da, diem = [], {}
    while len(da) < k:
        diem = {d: round(lam * Q[d] - (1 - lam) * max([S[d][s] for s in da], default=0), 2) for d in Q if d not in da}  #= Chấm lại mọi ứng viên còn lại  #: {'Chưa chọn gì nên chỉ tính độ liên quan.' if not da else 'Trừ điểm những đoạn giống ' + ', '.join(da) + '.'}
        d = max(diem, key=diem.get)
        da = da + [d]  #= Lấy điểm cao nhất  #: Chọn {d}, điểm {diem[d]}.
    return da  #: {'Có cả A lẫn B: hai đoạn nói cùng một chuyện, phí một chỗ.' if 'A' in da and 'B' in da and k < 5 else 'Mỗi đoạn nói một chuyện khác nhau.' if k < 5 else ''}
:::

# 5. Tự code: vòng hai có ngân sách
> Reranker chậm và hay hỏng. Hệ thống vẫn phải trả lời.

:::code xep-lai
:::

# 6. Trong AI: phễu tốt hơn từng tầng
> Vòng một điểm mờ, vòng hai điểm rõ hơn. Đo từng cách.

:::chay pheu.py
import numpy as np
r = np.random.default_rng(0)
n, cau = 20000, 400
def mot(m1, m2, vong1):  #: `m1`, `m2` là độ mờ của hai vòng. `vong1` là số ứng viên giữ lại sau vòng một.
    dau = con = cuoi = 0
    for _ in range(cau):
        that = r.normal(size=n)  #: Độ liên quan thật của 20 nghìn đoạn.
        that[0] = 5  #: Đoạn số 0 là đoạn đúng.
        s = that + r.normal(0, m1, n)  #: Vòng một nhìn mờ.
        uv = np.argpartition(-s, vong1)[:vong1]
        dau += 0 in uv[np.argsort(-s[uv])[:5]]  #: Chỉ dùng vòng một thì đoạn đúng có vào 5 đầu không.
        con += 0 in uv  #: Sau vòng một, đoạn đúng còn trong tay không.
        t = that[uv] + r.normal(0, m2, vong1)  #: Vòng hai nhìn rõ hơn, nhưng chỉ thấy các ứng viên.
        cuoi += 0 in uv[np.argsort(-t)[:5]]
    return dau / cau, con / cau, cuoi / cau
print("số ứng viên   chỉ vòng một (5 đầu)   còn lại sau vòng một   sau rerank (5 đầu)   số lần chạy reranker")
for v in (10, 30, 100, 300, 1000):
    a, b, c = mot(1.0, 0.8, v)
    print(f"{v:8}{a:18.0%}{b:23.0%}{c:22.0%}{v:20}")
:::

Cột thứ ba là trần của cột thứ tư: rerank không bao giờ vượt qua được những gì vòng một để lọt. Nhìn dòng cuối: 1 000 ứng viên thì trần gần 100%, mà kết quả lại **tụt**, vì có thêm quá nhiều đoạn lạ để reranker chọn nhầm. Tốn gấp ba để được kém hơn.

# 7. Lỗi hay gặp
> Tầng thêm vào để tốt hơn lại làm hỏng.

:::hoi loi-1 tay
Thêm rerank, chất lượng tăng nhưng p95 từ 1,2 giây lên 4 giây. Làm gì?
- [x] Giảm số ứng viên, gộp lô, đặt giới hạn thời gian và dùng thứ tự cũ khi quá giờ :: Đo xem 50 ứng viên mất bao nhiêu chất lượng so với 100. Thường rất ít.
- [ ] Bỏ hẳn rerank, vì người dùng thà nhận câu trả lời kém hơn còn hơn phải chờ :: Mất phần cải thiện lớn nhất.
- [ ] Mặc kệ :: Người dùng bỏ đi ở giây thứ ba.
:::

:::hoi loi-2
Sắp xếp rồi mất dấu. In ra gì?
```
ds = ["a", "b", "c"]
diem = [0.2, 0.9, 0.5]
print(sorted(diem, reverse=True)[0], ds[0])
```
- [ ] 0.9 b :: Chỉ có list điểm được sắp, `ds` vẫn nguyên.
- [x] 0.9 a :: Điểm và đoạn lệch nhau. Sắp xếp theo **cặp**: `sorted(zip(diem, ds), reverse=True)`.
- [ ] 0.2 a :: Đã sắp giảm dần.
:::

# 8. Bài tập
> Bài cuối dùng LLM xếp hạng 100 đoạn khi mỗi lần nó chỉ đọc được 20.

:::baitap nguong-tra-loi mmr xep-bang-llm
:::

# 9. Kiểm tra
> Nhớ cuộc tuyển dụng.

:::giaithich giai-thich
Reranker là gì, khác embedding ở đâu, và đặt nó ở chỗ nào trong RAG?
- Embedding nén riêng từng đoạn thành vector nên tính sẵn được và rất nhanh.
- Reranker đọc câu hỏi và đoạn văn cùng lúc nên chính xác hơn nhưng phải chạy cho từng cặp.
- Vì vậy vòng một lấy khoảng trăm ứng viên bằng cách rẻ, vòng hai rerank để chọn vài đoạn tốt nhất.
- Vòng một quyết định trần của kết quả, và cần phương án dự phòng khi reranker chậm hoặc hỏng.
:::

:::hoi kt-1 tay
recall@100 = 62%, recall@5 = 58%. Thêm reranker có đáng không?
- [ ] Rất đáng, vì reranker sẽ kéo recall@100 lên theo :: Nó chỉ có thể kéo từ 58% lên tối đa 62%.
- [x] Chưa, sửa vòng một trước :: 38% câu hỏi không có đoạn đúng trong 100 ứng viên. Thêm tìm theo chữ, sửa cách cắt, viết lại câu hỏi.
- [ ] Phải fine-tune reranker :: Trần vẫn là 62%.
:::
