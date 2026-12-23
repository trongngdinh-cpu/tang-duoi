---
title: GraphRAG, khi câu trả lời nằm ở mối liên hệ
phase: 10
order: 9
summary: Rút thực thể và quan hệ thành đồ thị, đi vài bước để nối dữ kiện, gom cụm để trả lời câu hỏi tổng quát. Và khi nào thì chưa cần.
pattern: đồ thị để nối, cụm để tóm
needs: [viet-lai-cau-hoi, bfs]
mainTask: do-thi-tri-thuc
lab:
  id: graph-rag
  title: Đi hai bước trong đồ thị
  text: Từ một cái tên, lan ra các dữ kiện xung quanh.
videos:
  - "r09tJfON6kE | GraphRAG: LLM-Derived Knowledge Graphs for RAG | Alex Chao | Cả video | Người của Microsoft trình bày GraphRAG và so với RAG thường. | Câu hỏi kiểu nào thì RAG thường chắc chắn thua?"
sources:
  - "From Local to Global, A Graph RAG Approach | https://arxiv.org/abs/2404.16130 | Bài báo GraphRAG của Microsoft"
  - "HippoRAG | https://arxiv.org/abs/2405.14831 | Dùng PageRank trên đồ thị tri thức để tìm"
---

# 1. Ai quen ai
> "Bạn của em gái của sếp cũ của Lan làm ở đâu?" Không ai viết câu này ra ở bất kỳ đâu.

:::hoi doan-1 tay
Kho có 1 000 báo cáo dự án. Hỏi: "Chủ đề nào lặp đi lặp lại trong các báo cáo năm nay?". RAG thường lấy 5 đoạn. Kết quả?
- [ ] Trả lời tốt, vì 5 đoạn được chọn là 5 đoạn liên quan nhất :: 5 đoạn trong 1 000 báo cáo.
- [x] Trả lời dựa trên 5 mẩu tình cờ được chọn, nghe hợp lý mà sai :: Đây là câu hỏi **toàn cục**, không đoạn nào chứa đáp án. Cần một bức tranh tóm lược của cả kho.
- [ ] Nói không biết :: Nó thường không biết là mình không biết.
:::

:::hoi nhac-1 tay
Nhắc bài BFS. Tìm mọi nút cách nút A tối đa 2 bước?
- [x] Đi từng lớp: hàng xóm của A, rồi hàng xóm của hàng xóm, dừng ở lớp 2 :: Hôm nay các nút là người, dự án, địa điểm, và mỗi cạnh là một câu trong tài liệu.
- [ ] Dùng Dijkstra :: Được, nhưng mọi cạnh dài bằng nhau thì BFS là đủ.
- [ ] Duyệt mọi cặp nút trong đồ thị, giữ lại cặp nào có khoảng cách không quá 2 :: Rất phí.
:::

# 2. Tấm bảng của thám tử
> Ảnh, ghim, sợi chỉ đỏ nối các bức ảnh với nhau.

Mỗi tập hồ sơ chỉ nói một mẩu: "A gặp B ngày 3/5", "B làm ở công ty C". Đọc riêng từng tờ thì chẳng thấy gì. Ghim lên bảng, nối chỉ, thì A dính tới C.

Đứng lùi lại, bạn còn thấy những **cụm**: nhóm người này toàn liên quan tới vụ này. Tả từng cụm trong một câu là có ngay bức tranh toàn cục.

# 3. Dựng và dùng
> Phần đắt nằm ở lúc dựng.

## Khi nào đoạn văn là không đủ

Hai câu nằm ở hai tài liệu khác nhau:
- "Dự án Sông Hồng do **Lan** quản lý."
- "**Lan** ngồi ở phòng 304."

Hỏi: "Tìm người phụ trách dự án Sông Hồng ở phòng nào?" Câu hỏi không nhắc tên Lan. Tìm theo nghĩa thì ra câu một. Câu hai không giống câu hỏi chút nào, nên không bao giờ được lấy ra.

**Đồ thị tri thức** (*knowledge graph*) ghi lại mối liên hệ thay vì đoạn văn:

```
Sông Hồng ──quản lý bởi──▶ Lan ──ngồi ở──▶ phòng 304
```

Bắt đầu từ "Sông Hồng", đi hai bước là tới. Đó chỉ là **BFS** của Phase 3, trên một đồ thị do LLM đọc văn bản mà dựng ra.


**Dựng:**

1. Mỗi đoạn, nhờ LLM rút các **bộ ba**: (chủ thể, quan hệ, đối tượng), kèm câu gốc.
2. **Gộp tên**: "ĐH Thủy lợi", "TLU", "trường Thủy lợi" là một nút. Khâu này hỏng là đồ thị vỡ vụn.
3. Tìm **cộng đồng**: nhóm nút nối với nhau dày hơn với bên ngoài.
4. Nhờ LLM viết tóm tắt cho mỗi cộng đồng.

**Dùng:**

- **Hỏi cục bộ** ("A liên quan gì tới C?"): tìm nút khớp với câu hỏi, đi 1-2 bước, lấy các cạnh và câu gốc đưa cho model.
- **Hỏi toàn cục** ("chủ đề chính là gì?"): đưa các bản tóm tắt cộng đồng, model trả lời từng phần rồi gộp.

**Giá phải trả**: mỗi đoạn một lần gọi LLM lúc dựng, sửa tài liệu thì phải sửa đồ thị, và LLM rút sai quan hệ thì sai lan khắp nơi.

**Thử trước khi dựng đồ thị**: tìm nhiều chặng (bài trước) trả lời được phần lớn câu hỏi nối dữ kiện. Dữ liệu đã có quan hệ rõ ràng trong SQL thì hãy dùng SQL. Đồ thị đáng tiền khi kho **toàn văn bản**, mối liên hệ là trọng tâm, và câu hỏi toàn cục là thường xuyên.

:::hoi vi-sao tay
Nút "Việt Nam" nối với 40% số nút trong đồ thị. Đi 2 bước từ bất kỳ đâu qua nó là tới gần như mọi thứ. Xử lý?
- [ ] Đi hẳn 3 bước cho chắc, càng nhiều nút thì càng đủ thông tin :: Càng tệ.
- [x] Phạt các nút có quá nhiều cạnh, hoặc không đi xuyên qua chúng :: Giống idf: thứ gì liên quan tới mọi thứ thì không nói lên điều gì.
- [ ] Xóa nút Việt Nam :: Có câu hỏi thật sự về nó.
:::

# 4. Lan ra từ một cái tên
> Nút trung tâm quá đông thì không đi xuyên qua.

:::thuat khoa=do-thi-tri-thuc
## Đi hai bước
goi: lan(dau, buoc, tran)
nhap: dau = "Lan" :: Bắt đầu từ ai
nhap: buoc = 2 :: Đi mấy bước
nhap: tran = 4 :: Nút có từ bấy nhiêu cạnh thì không đi xuyên qua
mau: Đi một bước | buoc=1
mau: Không chặn nút đông | tran=99
mau: Bắt đầu từ chỗ khác | dau="Dự án X"
kiem: dau in {x for a, _, b in CANH for x in (a, b)} and 1 <= buoc <= 3 and 1 <= tran <= 99 :: Tên phải có trong đồ thị, đi 1 tới 3 bước.
ve: dt G | huong=khong | dang=u | da=list(lop) | cho=moi | ten=Đồ thị tri thức
ve: hang y | sang=[len(y) - 1] if y else [] | ten=Các dữ kiện gom được
---
CANH = [("Lan", "làm ở", "TLU"), ("Lan", "dẫn dắt", "Dự án X"), ("Nam", "tham gia", "Dự án X"), ("Nam", "học ở", "TLU"), ("Hà", "học ở", "TLU"), ("Minh", "học ở", "TLU"), ("Dự án X", "dùng", "PyTorch")]
G = {}
for a, _, b in CANH: G.setdefault(a, []).append(b); G.setdefault(b, []).append(a)
#%%
def lan(dau, buoc, tran):
    lop, y, moi, u = {dau: 0}, [], [dau], None
    for k in range(1, buoc + 1):
        hien, moi = moi, []
        for u in hien:  #= Đứng ở một nút, nhìn quanh  #: Bước {k}, đang ở "{u}", có {len(G[u])} cạnh.
            if u != dau and len(G[u]) >= tran:
                continue  #= Nút quá đông, không đi xuyên qua  #: "{u}" nối với {len(G[u])} nút. Đi qua nó thì cái gì cũng thành liên quan.
            for a, q, b in CANH:
                if u in (a, b) and f"{a} {q} {b}" not in y:
                    y.append(f"{a} {q} {b}")
                    v = b if u == a else a
                    if v not in lop:
                        lop[v] = k
                        moi = moi + [v]
            moi = list(moi)  #= Ghi dữ kiện trên cạnh, đánh dấu nút mới  #: Tới giờ có {len(y)} dữ kiện, {len(lop)} nút.
    u, moi = None, []
    return y  #: {len(y)} trên {len(CANH)} dữ kiện. {'Gần như cả đồ thị: không còn chọn lọc gì nữa.' if len(y) >= len(CANH) - 1 else 'Đủ nhỏ để đưa vào prompt.'}
:::

# 5. Tự code: đồ thị tri thức
> Thêm bộ ba, tìm nút từ câu hỏi, đi vài bước, trả về câu gốc.

:::code do-thi-tri-thuc
:::

# 6. Trong AI: câu hỏi nối dữ kiện
> Hỏi "mã phòng của người quản lý dự án X". Hai dữ kiện nằm ở hai đoạn khác nhau.

:::chay noi_du_kien.py
import random
r = random.Random(0)
n = 300
ql = {f"dự án {i}": f"người {r.randrange(n)}" for i in range(n)}  #: Dữ kiện 1: ai quản lý dự án nào.
phong = {f"người {i}": f"phòng {i % 90}" for i in range(n)}  #: Dữ kiện 2: ai ngồi ở đâu.
doan = [f"{d} do {p} quản lý" for d, p in ql.items()]
doan += [f"{p} ngồi ở {k}" for p, k in phong.items()]  #: Mỗi dữ kiện là một đoạn riêng trong kho.
r.shuffle(doan)
def giong(q, d):  #: Tỉ lệ từ của đoạn có mặt trong câu hỏi.
    a, b = set(q.split()), set(d.split())
    return len(a & b) / len(b)
def mot_lan(da, k):  #: Tìm một lần bằng nguyên câu hỏi, lấy `k` đoạn.
    q = f"phòng của người quản lý {da}"
    return set(sorted(doan, key=lambda d: -giong(q, d))[:k])
def hai_chang(da):
    a = next(d for d in doan if d.startswith(da + " "))  #: Chặng 1: tìm đoạn nói về dự án.
    p = a.split(" do ")[1].removesuffix(" quản lý")  #: Đọc ra tên người quản lý. Đây là thứ câu hỏi không hề nhắc.
    b = next(d for d in doan if d.startswith(p + " ngồi"))  #: Chặng 2: tìm đoạn nói về **người đó**.
    return {a, b}
def du(da, ds):  #: Đã có đủ cả hai dữ kiện chưa.
    return f"{da} do {ql[da]} quản lý" in ds and f"{ql[da]} ngồi ở {phong[ql[da]]}" in ds
thu = r.sample(list(ql), 100)
cach = [  #: Ba cách tìm, chấm trên cùng 100 dự án.
    ("tìm một lần, lấy 5 đoạn", lambda d: mot_lan(d, 5)),
    ("tìm một lần, lấy 50 đoạn", lambda d: mot_lan(d, 50)),
    ("đi hai chặng, 2 đoạn", hai_chang),
]
for ten, f in cach:
    print(f"{ten:28} đủ cả hai dữ kiện: {sum(du(d, f(d)) for d in thu)}%")
:::

Câu hỏi không nhắc tên người quản lý, nên không cách tìm một lần nào biết phải lấy đoạn thứ hai. Đi trên đồ thị hay tìm nhiều chặng đều giải được, và cách sau rẻ hơn nhiều để dựng.

# 7. Lỗi hay gặp
> Đồ thị đẹp trên hình, vô dụng khi hỏi.

:::hoi loi-1 tay
Đồ thị có 8 000 nút từ 500 tài liệu, phần lớn chỉ có một cạnh. Dấu hiệu của gì?
- [x] Khâu gộp tên hỏng: cùng một thứ nằm ở nhiều nút khác nhau :: "Nguyễn Văn Nam", "anh Nam", "Nam (IT)". Không nối được với nhau thì đồ thị chẳng khác gì danh sách câu.
- [ ] Tài liệu rất phong phú, nhắc tới nhiều thứ khác nhau :: 16 thứ mới mỗi tài liệu và không cái nào lặp lại thì đáng ngờ.
- [ ] Cần thêm tài liệu :: Chỉ thêm nút rời.
:::

:::hoi loi-2
Gộp tên quá tay. In ra gì?
```
ten = ["Apple", "Apple Records", "apple"]
print(len({t.lower().split()[0] for t in ten}))
```
- [x] 1 :: Hãng điện thoại, hãng đĩa của The Beatles và quả táo thành một nút. Gộp thiếu thì vỡ vụn, gộp thừa thì nói bậy.
- [ ] 2 :: Cả ba đều bắt đầu bằng apple.
- [ ] 3 :: Đã đổi chữ thường và lấy từ đầu.
:::

# 8. Bài tập
> Bài cuối tìm các cụm trong đồ thị.

:::baitap duong-noi gop-thuc-the cong-dong
:::

# 9. Kiểm tra
> Nhớ tấm bảng của thám tử.

:::giaithich giai-thich
GraphRAG khác RAG thường ở đâu? Khi nào đáng dùng, khi nào chưa cần?
- Rút thực thể và quan hệ từ tài liệu thành đồ thị, mỗi cạnh giữ câu gốc.
- Trả lời câu hỏi nối nhiều dữ kiện bằng cách đi vài bước trong đồ thị.
- Gom cộng đồng và tóm tắt từng cụm để trả lời câu hỏi toàn cục về cả kho.
- Tốn kém khi dựng và cập nhật, nên thử tìm nhiều chặng hoặc SQL trước.
:::

:::hoi kt-1 tay
Công ty có bảng nhân viên, phòng ban, dự án trong PostgreSQL. Muốn hỏi "ai quản lý dự án X, ngồi phòng nào". Dùng gì?
- [ ] GraphRAG, dựng đồ thị từ các báo cáo PDF của từng dự án :: Dữ liệu sạch đã có sẵn mà lại đi rút từ văn bản.
- [x] Cho model viết SQL trên các bảng đó, có quyền chỉ đọc :: Quan hệ đã nằm trong khóa ngoại. Một câu JOIN là xong.
- [ ] Nhúng từng dòng của bảng :: Mất hết quan hệ.
:::
