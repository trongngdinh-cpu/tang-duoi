---
title: Chỉ mục sống
phase: 10
order: 8
summary: Tài liệu được sửa, bị xóa, có người được xem có người không. Giữ kho luôn đúng mà không nhúng lại từ đầu.
pattern: so dấu vân tay, chỉ làm phần đã đổi
needs: [vector-db, trang-thai]
mainTask: dong-bo
lab:
  id: chi-muc-song
  title: Cái gì phải nhúng lại
  text: Hôm qua và hôm nay khác nhau ở đâu. Chỉ trả tiền cho phần khác.
sources:
  - "LangChain, Indexing | https://docs.langchain.com/oss/python/langchain/knowledge-base | Xây kho kiến thức từ tài liệu"
  - "pgvector, Filtering | https://github.com/pgvector/pgvector#filtering | Lọc khi tìm vector trong PostgreSQL"
---

# 1. Tủ sách không ai dọn
> Quy chế 2023 và quy chế 2026 nằm cạnh nhau, cùng bìa, không ai ghi năm.

:::hoi doan-1 tay
Quy chế mới được nạp vào tháng trước. Chatbot vẫn trả lời theo quy chế cũ, lúc này lúc khác. Vì sao?
- [ ] Model nhớ quy chế cũ :: Model chưa từng đọc cái nào.
- [x] Bản cũ vẫn nằm trong kho, và hai bản gần như giống hệt nhau nên bản nào cũng có thể được tìm ra :: Nạp mới mà không xóa cũ là lỗi vận hành số một của RAG.
- [ ] Embedding bị hỏng :: Nó làm đúng: hai bản rất giống nhau.
:::

:::hoi nhac-1 tay
Nhắc bài Hash table. Làm sao biết một file 10 MB có đổi hay không mà không cần so từng byte với bản cũ?
- [x] So mã băm đã lưu với mã băm mới :: 64 ký tự thay cho 10 MB. Khác một dấu phẩy là mã băm khác hẳn.
- [ ] So kích thước file :: Sửa 5 thành 6 thì kích thước y nguyên.
- [ ] So ngày sửa :: Chép file là ngày đổi, dù nội dung không đổi.
:::

# 2. Quản kho giỏi
> Không kiểm lại từng món mỗi sáng. Chỉ xem phiếu nhập, phiếu xuất.

Mỗi tài liệu có một **phiếu**: mã băm nội dung, danh sách đoạn, phiên bản. Mỗi lần chạy, so nguồn với phiếu:

- Có ở nguồn, chưa có phiếu: **thêm**.
- Có cả hai, mã băm khác: **sửa**.
- Có phiếu, nguồn không còn: **xóa**.
- Mã băm giống: **bỏ qua**, không tốn đồng nào.

# 3. Bốn vấn đề của kho sống
> Demo không gặp cái nào. Sản phẩm thật gặp cả bốn.

**1. Cập nhật từng phần.** Sửa một câu trong tài liệu 100 trang thì chỉ một hai đoạn đổi. Băm từng **đoạn**, chỉ nhúng đoạn mới. Lưu ý thứ tự: thêm đoạn mới **trước**, xóa đoạn cũ **sau**, để không có lúc nào kho bị trống.

**2. Quyền xem.** Nhân viên hỏi, chatbot trả lời bằng nội dung bảng lương của giám đốc. Quyền phải được lọc **khi tìm**, bằng điều kiện trong truy vấn, không phải bằng lời dặn trong prompt. Quyền đổi thì phải có hiệu lực ngay, nên lưu nhóm được xem, đừng lưu danh sách từng người.

**3. Độ tươi.** Hai đoạn gần nhau về nghĩa thì ưu tiên đoạn mới:

$$
\text{điểm} = \text{giống} \cdot \left( (1 - w) + w \cdot 2^{-\text{tuổi} / h} \right)
$$

$h$ là nửa đời. Tin tức thì vài ngày, quy chế thì không nên giảm theo tuổi mà phải đánh dấu **hết hiệu lực**.

**4. Đổi cách cắt hoặc đổi mô hình.** Phải nhúng lại tất cả. Dựng kho **xanh** bên cạnh kho **đang chạy**, nạp đủ, chạy bộ câu hỏi thử, đạt thì chuyển con trỏ sang. Có chuyện thì chuyển ngược lại trong một giây.

:::hoi vi-sao tay
Vì sao lọc quyền **sau khi** tìm là chưa đủ?
- [ ] Vì chậm hơn :: Không phải lý do chính.
- [x] Lấy 10 đoạn, lọc xong còn 0, người dùng tưởng không có tài liệu. Và chỉ cần một chỗ quên lọc là lộ :: Lọc ngay trong truy vấn thì đoạn không được phép chưa bao giờ rời khỏi kho.
- [ ] Vì tốn RAM :: Không liên quan.
:::

# 4. So hai ngày
> Chữ sau dấu : là nội dung. Đổi nội dung thì mã băm đổi.

:::thuat khoa=dong-bo
## Đồng bộ theo mã băm
goi: dong_bo(cu, moi)
nhap: cu = {"quy chế": "bản 2023", "lịch thi": "tuần 15", "nội quy": "8 điều"} :: Hôm qua
nhap: moi = {"quy chế": "bản 2026", "lịch thi": "tuần 15", "học bổng": "5 suất"} :: Hôm nay
mau: Không đổi gì | moi={"quy chế": "bản 2023", "lịch thi": "tuần 15", "nội quy": "8 điều"}
mau: Nguồn bị lỗi, trả về rỗng | moi={}
kiem: isinstance(cu, dict) and isinstance(moi, dict) and len(cu) <= 6 and len(moi) <= 6 :: Mỗi bên tới 6 tài liệu.
ve: tu cu | sang=[t] if t in cu else [] | ten=Trong kho
ve: tu moi | sang=[t] if t in moi else [] | ten=Ở nguồn
ve: bang viec | cot=["tài liệu", "việc", "lượt nhúng"] | o=(len(viec) - 1, 1) if viec else None | ten=Kế hoạch
---
#%%
def dong_bo(cu, moi):
    viec, t = [], None
    for t in moi:  #= Xem từng tài liệu ở nguồn
        if t not in cu:
            viec.append([t, "thêm", 1])  #= Chưa có trong kho  #: "{t}" là tài liệu mới.
        elif cu[t] != moi[t]:
            viec.append([t, "sửa", 1])  #= Có rồi nhưng mã băm khác  #: "{t}": "{cu[t]}" thành "{moi[t]}". Nhúng bản mới rồi xóa bản cũ.
        else:
            viec.append([t, "bỏ qua", 0])  #= Mã băm giống  #: "{t}" không đổi. Không tốn gì.
    for t in cu:
        if t not in moi:
            viec.append([t, "xóa", 0])  #= Có trong kho mà nguồn không còn  #: "{t}" đã bị gỡ khỏi nguồn.
    t = None
    n = sum(v[2] for v in viec)
    xoa = sum(v[1] == "xóa" for v in viec)
    return viec  #: {f'NGUY HIỂM: sắp xóa cả {xoa} tài liệu. Rất có thể nguồn đang lỗi. Xóa quá nhiều một lúc thì phải dừng lại hỏi người.' if cu and xoa == len(cu) else f'Nhúng {n} tài liệu thay vì {len(moi)}.'}
:::

# 5. Tự code: đồng bộ tới từng đoạn
> Có cầu chì khi sắp xóa quá nhiều.

:::code dong-bo
:::

# 6. Trong AI: tiết kiệm được bao nhiêu
> Kho 1 000 tài liệu, mỗi ngày 2% được sửa hoặc chèn thêm một câu.

:::chay tiet_kiem_nhung.py
import random, hashlib

r = random.Random(0); bam = lambda s: hashlib.sha256(s.encode()).hexdigest()
kho = [[f"{i}-{j}-{r.random()}" for j in range(r.randint(20, 200))] for i in range(1000)]       # mỗi tài liệu vài chục tới vài trăm câu
def cat(d, n=8): return [" ".join(d[i:i + n]) for i in range(0, len(d), n)]
def theo_noi_dung(d):                                                                             # ranh giới đoạn do chính nội dung quyết định
    ra, dang = [], []
    for c in d:
        dang.append(c)
        if int(bam(c)[:4], 16) % 8 == 0 or len(dang) == 20: ra.append(" ".join(dang)); dang = []
    return ra + ([" ".join(dang)] if dang else [])
def ngay(cach_cat, kieu):
    het = tai_lieu = doan = 0
    for d in kho:
        cu = {bam(x) for x in cach_cat(d)}; moi = list(d)
        if r.random() < .02:
            k = r.randrange(len(d)); moi = d[:k] + ["câu sửa"] + d[k + 1:] if kieu == "sửa" else d[:k] + ["câu chèn thêm"] + d[k:]
        ds = cach_cat(moi); het += len(ds); tai_lieu += len(ds) if moi != d else 0; doan += sum(bam(x) not in cu for x in ds)
    return het, tai_lieu, doan
print("                                  nhúng lại hết   theo tài liệu   theo đoạn")
for ten, c, k in (("sửa một câu, cắt đều", cat, "sửa"), ("chèn một câu, cắt đều", cat, "chèn"), ("chèn một câu, cắt theo nội dung", theo_noi_dung, "chèn")): print(f"{ten:34}{'{:13}{:16}{:12}'.format(*ngay(c, k))}")
:::

Chèn một câu vào đầu tài liệu làm **mọi** đoạn phía sau lệch đi nếu cắt đều. Cắt theo cấu trúc hoặc theo nội dung thì chỉ vài đoạn quanh đó thay đổi.

# 7. Lỗi hay gặp
> Những sự cố xảy ra lúc 2 giờ sáng.

:::hoi loi-1 tay
Job đồng bộ chạy đêm, API nguồn trả về list rỗng vì hết hạn token. Sáng ra kho trống trơn. Phòng thế nào?
- [x] Cầu chì: sắp xóa quá 10-20% kho thì dừng và báo người :: Và phân biệt "nguồn trả về rỗng" với "gọi nguồn bị lỗi".
- [ ] Chạy ban ngày :: Trống trơn ban ngày còn tệ hơn.
- [ ] Không bao giờ xóa :: Rồi quy chế 2019 sống mãi.
:::

:::hoi loi-2
Băm nội dung có kèm thứ thay đổi. In ra gì?
```
import hashlib
b = lambda s: hashlib.sha256(s.encode()).hexdigest()[:6]
print(b("Học phí 5 triệu. In lúc 08:01") == b("Học phí 5 triệu. In lúc 08:02"))
```
- [ ] True :: Hai chuỗi khác nhau một ký tự.
- [x] False :: Mỗi lần lấy về là một mã băm mới, ngày nào cũng nhúng lại hết. Làm sạch phần giờ in, số lượt xem **trước khi** băm.
- [ ] Báo lỗi :: Chạy bình thường.
:::

# 8. Bài tập
> Bài cuối chuyển kho mà không ai nhận ra.

:::baitap do-tuoi quyen-xem hai-chi-muc
:::

# 9. Kiểm tra
> Nhớ người quản kho xem phiếu.

:::giaithich giai-thich
Tài liệu thay đổi mỗi ngày. Bạn giữ chỉ mục đúng và rẻ thế nào? Còn quyền xem và lúc phải đổi mô hình embedding thì sao?
- Lưu mã băm từng tài liệu và từng đoạn, chỉ nhúng phần đã đổi, và phải xóa bản cũ.
- Có cầu chì dừng lại khi sắp xóa quá nhiều vì có thể nguồn đang lỗi.
- Quyền xem là điều kiện lọc nằm ngay trong truy vấn, không phải lời dặn trong prompt.
- Đổi mô hình hay cách cắt thì dựng kho mới song song, thử đạt rồi mới chuyển, giữ kho cũ để quay lại.
:::

:::hoi kt-1 tay
Nhân viên bị gỡ khỏi nhóm Kế toán lúc 9 giờ. 9 giờ 01 hỏi chatbot về bảng lương. Hệ thống đúng thì sao?
- [ ] Vẫn trả lời tới khi chỉ mục được nạp lại đêm nay :: Rò rỉ cả ngày.
- [x] Không thấy gì, vì nhóm của người hỏi được tra **lúc hỏi** :: Đoạn văn lưu "nhóm kế toán được xem". Ai thuộc nhóm nào thì hỏi hệ thống tài khoản ngay lúc đó.
- [ ] Trả lời kèm cảnh báo :: Vẫn là lộ.
:::
