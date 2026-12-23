---
title: Tìm đoạn nhỏ, đọc đoạn to
phase: 10
order: 7
summary: Đoạn dùng để tìm và đoạn đưa cho model không nhất thiết phải là một. Cha con, thêm ngữ cảnh, nối hàng xóm.
pattern: tách đơn vị tìm khỏi đơn vị đọc
needs: [chunking, rerank]
mainTask: cha-con
lab:
  id: cha-con
  title: Con dẫn đường, cha trả lời
  text: Tìm trúng câu nhỏ, đưa cả mục chứa nó. Hai con cùng cha thì chỉ lấy cha một lần.
videos:
  - "gTCU9I6QqCE | RAG from scratch: Part 12 (Multi-Representation Indexing) | LangChain | Cả video | Cùng ý tưởng: thứ đem đi tìm không nhất thiết là thứ đem cho LLM đọc. | Tóm tắt sai thì hỏng ở khâu nào?"
sources:
  - "Introducing Contextual Retrieval | https://www.anthropic.com/engineering/contextual-retrieval | Thêm một câu ngữ cảnh vào mỗi đoạn trước khi nhúng"
  - "RAPTOR | https://arxiv.org/abs/2401.18059 | Cây tóm tắt nhiều tầng"
---

# 1. Mục lục cuối sách
> Tra từ "nghỉ ốm" ở mục lục cuối sách, nó chỉ trang 47. Bạn đọc một từ hay đọc cả trang?

:::hoi doan-1 tay
Vì sao mục lục cuối sách chỉ ghi từ khóa ngắn, còn bạn thì đọc cả trang?
- [x] Từ khóa ngắn thì dễ tra trúng, cả trang thì mới đủ ngữ cảnh để hiểu :: Hai việc khác nhau cần hai cỡ khác nhau. RAG cũng vậy.
- [ ] Để tiết kiệm giấy :: Một phần, nhưng không phải ý chính.
- [ ] Vì tác giả lười :: Làm mục lục rất mất công.
:::

:::hoi nhac-1 tay
Nhắc bài Cắt đoạn. Đoạn nhỏ và đoạn to, mỗi bên mạnh ở đâu?
- [x] Nhỏ thì vector sắc nét, dễ tìm trúng. To thì đủ ngữ cảnh để trả lời :: Hôm nay không phải chọn nữa: lấy cả hai.
- [ ] To thì tìm trúng hơn :: Vector của đoạn to bị loãng.
- [ ] Nhỏ thì trả lời đầy đủ hơn :: Thường thiếu ngoại lệ, thiếu chủ thể.
:::

# 2. Con dẫn đường tới cha
> Đứa bé chỉ tay: "Nhà cháu ở kia". Bạn vào nói chuyện với bố mẹ nó.

Mỗi mục trong tài liệu là một **cha**. Mỗi câu hay nhóm câu trong đó là một **con**. Chỉ nhúng các con. Tìm được con nào thì đi lên lấy cha của nó, và đưa **cha** cho model đọc.

Hai con cùng một cha thì chỉ đưa cha một lần. Nhiều con cùng trúng là dấu hiệu mạnh rằng cả mục đang nói đúng chuyện.

# 3. Bốn cách thêm ngữ cảnh
> Từ rẻ tới đắt.

**1. Đường dẫn đề mục.** `Quy chế 2026 > Điều 12 > Nghỉ học`. Miễn phí, làm ngay từ khâu cắt.

**2. Nối hàng xóm.** Tìm trúng đoạn 17 thì lấy luôn 16 và 18. Hai khoảng chồng nhau thì gộp lại. Hợp với văn xuôi liền mạch.

**3. Cha con.** Như trên. Hợp với tài liệu có mục rõ ràng.

**4. Câu ngữ cảnh do LLM viết** (*contextual retrieval*). Với mỗi đoạn, đưa cả tài liệu cho một model nhỏ và yêu cầu một hai câu giới thiệu: "Đoạn này thuộc báo cáo quý 2/2026 của công ty ACME, nói về doanh thu". Ghép câu đó vào đầu đoạn rồi mới nhúng **và** đánh chỉ mục BM25. Nhóm Anthropic báo rằng cách này giảm hẳn số lần tìm trượt, và ghép thêm rerank thì giảm nữa. Tốn một lần gọi model cho mỗi đoạn, nhưng phần tài liệu lặp lại nên prompt caching giúp rẻ đi nhiều.

**5. Cây tóm tắt** (RAPTOR). Gom vài đoạn, tóm tắt, rồi gom các bản tóm tắt, tóm tắt tiếp. Câu hỏi chi tiết thì tìm trúng lá, câu hỏi tổng quát ("quy chế này nói về những gì") thì trúng nút cao.

:::hoi vi-sao tay
Mỗi cha 2 000 token. Tìm ra 8 con thuộc 8 cha khác nhau. Vấn đề và cách xử lý?
- [x] 16 nghìn token, phần lớn thừa. Đặt ngân sách: lấy cha theo thứ tự điểm tới khi đủ, cha quá to thì chỉ lấy vùng quanh con :: Luôn có giới hạn token cho phần tài liệu, không phải giới hạn số đoạn.
- [ ] Không vấn đề gì, model đọc được :: Đọc được, chậm hơn, đắt hơn, và dễ bỏ sót hơn.
- [ ] Bỏ cách cha con :: Chỉ cần thêm ngân sách.
:::

# 4. Từ con lên cha
> Điểm là độ khớp của từng câu nhỏ với câu hỏi.

:::thuat khoa=cha-con
## Gom con theo cha
goi: lay(diem, k)
nhap: diem = [0.2, 0.9, 0.7, 0.1, 0.8, 0.3, 0.6, 0.2] :: Điểm của 8 câu nhỏ
nhap: k = 3 :: Lấy mấy con
mau: Trúng một mục | diem=[0.9, 0.8, 0.7, 0.1, 0.2, 0.1, 0.2, 0.1]
mau: Lấy nhiều con hơn | k=5
kiem: len(diem) == 8 and all(0 <= d <= 1 for d in diem) and 1 <= k <= 8 :: Đúng 8 điểm từ 0 tới 1.
ve: bang [[CHA[i], f"câu {i + 1}", d] for i, d in enumerate(diem)] | cot=["cha", "con", "điểm"] | tu=[(i, c) for i in con for c in range(3)] | ten=Các con được nhúng
ve: tu {c: f"{len(g)} con, tổng {sum(diem[i] for i in g):.1f}" for c, g in gom.items()} | sang=ra | ten=Gom theo cha
ve: hang ra | ten=Đưa cho model đọc cả mục
---
CHA = ["Điều 1", "Điều 1", "Điều 1", "Điều 2", "Điều 2", "Điều 2", "Điều 3", "Điều 3"]
#%%
def lay(diem, k):
    con, gom, ra = [], {}, []
    con = sorted(range(8), key=lambda i: -diem[i])[:k]  #= Tìm k con điểm cao nhất  #: Trúng {', '.join(f'câu {i + 1}' for i in con)}.
    for i in con:
        gom.setdefault(CHA[i], []).append(i)  #= Đi lên cha của nó  #: Câu {i + 1} thuộc {CHA[i]}.
    ra = sorted(gom, key=lambda c: -sum(diem[i] for i in gom[c]))  #= Xếp cha theo tổng điểm của các con  #: {len(con)} con dẫn tới {len(ra)} cha.
    return ra  #: {'Mọi con đều cùng một cha: gần như chắc chắn đúng mục.' if len(ra) == 1 else ra[0] + ' đứng đầu' + (' vì có nhiều con cùng trúng, dù con điểm cao nhất có thể nằm chỗ khác.' if len(gom[ra[0]]) > 1 else '.')}
:::

# 5. Tự code: cha con có ngân sách
> Cha to quá thì chỉ lấy vùng quanh con.

:::code cha-con
:::

# 6. Trong AI: ngữ cảnh cứu những đoạn mồ côi
> Một nửa số đoạn không nhắc tên chủ thể. Đo khi có và không có câu giới thiệu.

:::chay cuu_doan_mo_coi.py
import random, math
from collections import Counter

r = random.Random(0); CTY = [f"cty{i}" for i in range(60)]; MUC = ["doanh thu", "nhân sự", "chi phí", "kế hoạch", "rủi ro"]; TU = [f"t{i}" for i in range(400)]
kho, hoi = [], []
for c in CTY:
    for m in MUC:
        ten = r.random() < .5                                                     # chỉ nửa số đoạn có nhắc tên công ty
        kho.append((c, m, ([c] if ten else ["công", "ty"]) + (m.split() if r.random() < .8 else ["nó"]) + r.choices(TU, k=25))); hoi.append((len(kho) - 1, [c] + m.split()))
def recall(ds, k=3):
    df = Counter(w for d in ds for w in set(d)); tb = sum(map(len, ds)) / len(ds); dem = [Counter(d) for d in ds]; trung = 0
    for i, q in hoi:
        s = [sum(math.log(1 + (len(ds) - df[w] + .5) / (df[w] + .5)) * c[w] * 2.5 / (c[w] + 1.5 * (.25 + .75 * sum(c.values()) / tb)) for w in q if c[w]) for c in dem]
        trung += i in sorted(range(len(ds)), key=lambda j: -s[j])[:k]
    return trung / len(hoi)
print(f"đoạn trần                      {recall([d for _, _, d in kho]):.0%}")
print(f"thêm tên tài liệu              {recall([[c] + d for c, _, d in kho]):.0%}")
print(f"thêm câu ngữ cảnh đầy đủ       {recall([[c] + m.split() + d for c, m, d in kho]):.0%}")
:::

Không đổi mô hình, không đổi thuật toán. Chỉ là mỗi đoạn tự giới thiệu mình là ai.

# 7. Lỗi hay gặp
> Mở rộng quá tay.

:::hoi loi-1 tay
Bật cha con xong, trích dẫn trỏ tới cả một mục dài ba trang. Người dùng phàn nàn không tìm thấy câu gốc. Sửa?
- [x] Đưa cha cho model đọc, nhưng nhớ con nào đã trúng để trích dẫn và tô sáng đúng câu đó :: Giữ cả hai id trong suốt đường đi.
- [ ] Quay lại đoạn nhỏ :: Mất ngữ cảnh.
- [ ] Bỏ trích dẫn :: Mất khả năng kiểm chứng.
:::

:::hoi loi-2
Nối hàng xóm rồi gộp. Hai khoảng (3, 6) và (5, 8), không gồm đầu cuối. Đoạn nào bị đưa hai lần nếu **không** gộp?
```
a, b = set(range(3, 6)), set(range(5, 8))
print(sorted(a & b))
```
- [x] [5] :: Một đoạn lặp thì phí token. Mười khoảng chồng nhau thì phí rất nhiều.
- [ ] [5, 6] :: range không gồm phần tử cuối.
- [ ] [] :: Có một phần chung.
:::

# 8. Bài tập
> Bài cuối dựng cây tóm tắt để trả lời cả câu hỏi tổng quát.

:::baitap them-ngu-canh noi-doan-ke cay-tom-tat
:::

# 9. Kiểm tra
> Nhớ mục lục cuối sách.

:::giaithich giai-thich
Vì sao tách đoạn dùng để tìm khỏi đoạn đưa cho model? Kể vài cách thêm ngữ cảnh cho một đoạn.
- Đoạn nhỏ cho vector sắc nét nên tìm trúng, đoạn to đủ ngữ cảnh để trả lời đúng.
- Cha con: nhúng các câu nhỏ, tìm trúng thì đưa cả mục chứa nó, mỗi mục một lần.
- Có thể nối các đoạn hàng xóm, thêm đường dẫn đề mục, hoặc nhờ LLM viết một câu giới thiệu cho từng đoạn.
- Phải có ngân sách token và nhớ câu nào đã trúng để trích dẫn chính xác.
:::

:::hoi kt-1 tay
Kho là 10 nghìn câu hỏi thường gặp, mỗi câu trả lời 50 từ. Cần cha con không?
- [ ] Cần, cách này luôn tốt hơn :: Ở đây không có gì để đi lên.
- [x] Không, mỗi mục đã đủ nhỏ để tìm và đủ trọn để đọc :: Thêm kỹ thuật khi có vấn đề, không phải vì nó hay.
- [ ] Cần cây tóm tắt :: Càng không.
:::
