---
title: Trạng thái, checkpoint và chạy tiếp
phase: 9
order: 5
summary: Agent chạy 40 phút thì máy chủ khởi động lại. Ghi nhật ký để chạy tiếp từ chỗ dừng, không làm lại việc đã làm.
pattern: nhật ký chỉ thêm, trạng thái dựng lại từ nhật ký
needs: [agent-la-gi, file-json, he-phan-tan]
mainTask: chay-ben
lab:
  id: trang-thai
  title: Sập giữa chừng rồi chạy tiếp
  text: Chọn chỗ sập. Xem việc nào được bỏ qua, việc nào phải làm lại.
sources:
  - "Temporal, Durable execution | https://docs.temporal.io/temporal | Ý tưởng chạy bền, viết code như không bao giờ sập"
  - "LangGraph, Persistence | https://docs.langchain.com/oss/python/langgraph/persistence | Checkpoint trong một framework agent"
---

# 1. Trò chơi không có chỗ lưu
> Chơi 40 phút tới trùm cuối, mất điện. Lên lại, bắt đầu từ màn 1.

:::hoi doan-1 tay
Agent đã làm: tìm thông tin, viết báo cáo, **gửi email cho khách**, rồi sập trước khi ghi "xong". Chạy lại từ đầu thì sao?
- [ ] Không sao, làm lại cho chắc :: Khách nhận hai email.
- [x] Khách nhận email lần hai :: Chạy lại chỉ an toàn khi biết việc nào đã làm. Có những việc làm hai lần là gây hại: gửi, trả tiền, xóa.
- [ ] Email thứ hai tự bị chặn :: Không ai chặn hộ, trừ khi bạn thiết kế như vậy.
:::

:::hoi nhac-1 tay
Nhắc bài Hệ phân tán. Hàm *idempotent* là gì?
- [x] Gọi một lần hay mười lần thì kết quả như nhau :: "Đặt trạng thái là đã giao" là idempotent. "Cộng thêm 100 nghìn" thì không.
- [ ] Hàm không bao giờ báo lỗi, dù gọi với đối số nào :: Lỗi vẫn được.
- [ ] Hàm chạy rất nhanh :: Không liên quan.
:::

# 2. Sổ nhật ký hàng hải
> Thuyền trưởng ghi: 8h rời cảng, 10h đổi hướng 30 độ, 13h thả neo. Mất trí nhớ, đọc sổ là biết tàu đang ở đâu.

Không cần chụp ảnh con tàu mỗi phút. Chỉ cần ghi **mọi sự kiện, theo thứ tự, không bao giờ sửa dòng cũ**. Trạng thái hiện tại tính lại được từ sổ. Trạng thái lúc 11h cũng tính lại được.

Cái giá: sổ dài dần, nên thỉnh thoảng ghi một dòng "tính tới giờ này, tàu ở đây" để khỏi đọc lại từ đầu. Đó là **checkpoint**.

# 3. Chạy bền
> Viết code như thể không bao giờ sập, để lớp bên dưới lo.

## Vấn đề

Agent chạy 40 phút, tới bước 27 thì máy chủ khởi động lại. Chạy lại từ đầu thì mất 40 phút, tốn tiền gọi model lần nữa, và tệ nhất: **gửi email cho khách lần thứ hai**.

**Trạng thái** (*state*) là mọi thứ cần để chạy tiếp: đã làm bước nào, kết quả ra sao. Nếu nó chỉ nằm trong biến của Python thì chương trình chết là mất.

**Sống sót qua sự cố** nghĩa là ghi trạng thái ra ngoài (file, database) **sau mỗi bước**, để khởi động lại thì đọc lên và đi tiếp.

:::chay nho_viec_da_lam.py
so_tay = {}  #: Đóng vai database: còn nguyên khi chương trình chết.
def buoc(ten, f):
    if ten in so_tay:
        print(f"   {ten}: đã có, không làm lại")
        return so_tay[ten]
    so_tay[ten] = f()  #: Làm xong mới ghi.
    print(f"   {ten}: vừa làm")
    return so_tay[ten]
def quy_trinh(chet_sau=None):
    for ten in ("tìm vé", "viết thư", "gửi thư"):  #: Ba bước, chạy theo thứ tự. Có thể ra lệnh "chết" sau một bước.
        buoc(ten, lambda: f"kết quả {ten}")
        if ten == chet_sau:
            print("   (sập)")
            return
print("lần 1")
quy_trinh(chet_sau="viết thư")
print("lần 2, chạy lại từ đầu cùng một hàm")
quy_trinh()  #: Hai bước đầu lướt qua, chỉ làm phần còn dở.
:::


Mỗi việc có hậu quả hoặc tốn tiền được bọc trong một **bước có tên**:

```
def quy_trinh(b):
    tt = b.buoc("tim", lambda: tim("vé tàu"))
    bc = b.buoc("viet", lambda: model(tt))
    b.buoc("gui", lambda: gui_email(bc))
```

Khi chạy một bước:

1. Tra nhật ký. Đã có kết quả của bước này thì **trả lại luôn**, không chạy.
2. Chưa có thì chạy, ghi kết quả vào nhật ký, rồi mới đi tiếp.

Sập rồi chạy lại cùng hàm đó: các bước cũ lướt qua trong chớp mắt, tới đúng chỗ dở.

**Điều kiện**: phần code giữa các bước phải cho **cùng kết quả mỗi lần chạy**. Gọi `random()` hay `datetime.now()` ở ngoài bước là lần chạy lại rẽ sang nhánh khác.

**Kẽ hở không vá được bằng nhật ký**: sập **sau** khi gửi email nhưng **trước** khi kịp ghi. Cách duy nhất là bên nhận giúp: gửi kèm một **khóa chống trùng** cố định cho bước đó, bên nhận thấy khóa cũ thì bỏ qua.

:::hoi vi-sao tay
Khóa chống trùng nên là gì?
- [ ] Một số ngẫu nhiên mới, tạo ra ở mỗi lần gửi :: Lần chạy lại tạo số khác, bên nhận tưởng việc mới.
- [ ] Giờ hiện tại :: Cũng khác nhau giữa hai lần.
- [x] Ghép từ mã phiên chạy và tên bước :: `chay-81/gui`. Chạy lại bao nhiêu lần cũng vẫn là nó.
:::

# 4. Sập ở đâu cũng chạy tiếp được
> Chọn bước bị sập, và sập trước hay sau khi ghi.

:::thuat khoa=chay-ben
## Nhật ký và chạy lại
goi: hai_lan(sap, luc)
nhap: sap = "viết" :: Sập ở bước nào
nhap: luc = "trước khi ghi" :: "trước khi làm" hoặc "trước khi ghi"
mau: Sập trước khi làm | luc="trước khi làm"
mau: Sập ngay sau khi gửi email | sap="gửi"
kiem: sap in ("tìm", "viết", "gửi", "báo") and luc in ("trước khi làm", "trước khi ghi") :: Bước là tìm, viết, gửi hoặc báo.
ve: hang ["tìm", "viết", "gửi", "báo"] | sang=[i] if i is not None else [] | ten=Các bước
ve: hang nhat_ky | sang=[len(nhat_ky) - 1] if nhat_ky else [] | ten=Nhật ký trên đĩa, còn lại sau khi sập
ve: tu lam | sang=[k for k in lam if lam[k] > 1] | ten=Mỗi việc thật sự được làm mấy lần
---
BUOC = ["tìm", "viết", "gửi", "báo"]
#%%
def hai_lan(sap, luc):
    nhat_ky, lam, i = [], dict.fromkeys(BUOC, 0), None
    for lan in (1, 2):
        chet = False
        for i, b in enumerate(BUOC):  #= Tới một bước
            if b in nhat_ky:  #= Tra nhật ký  #: || Lần {lan}: "{b}" đã có trong nhật ký, lấy kết quả cũ, không làm lại. || Lần {lan}: "{b}" chưa có, phải làm.
                continue
            if lan == 1 and b == sap and luc == "trước khi làm":
                chet = True
                break  #= SẬP  #: Mất điện trước khi làm "{b}". Bộ nhớ mất sạch, nhật ký vẫn còn.
            lam[b] += 1  #= Làm việc thật  #: Làm "{b}" lần thứ {lam[b]}.{' Khách vừa nhận email thứ hai!' if b == 'gửi' and lam[b] > 1 else ''}
            if lan == 1 and b == sap:
                chet = True
                break  #= SẬP  #: Đã làm "{b}" xong nhưng chưa kịp ghi. Lần sau không ai biết là đã làm.
            nhat_ky.append(b)  #= Ghi nhật ký rồi mới đi tiếp
        if not chet:
            break
    i = None
    trung = [b for b in lam if lam[b] > 1]
    return lam  #: {'Làm hai lần: ' + ', '.join(trung) + '. ' + ('Cần khóa chống trùng ở bên nhận.' if 'gửi' in trung else 'Tốn thêm chút tiền, không gây hại.') if trung else 'Mỗi việc đúng một lần.'}
:::

# 5. Tự code: chạy bền
> Khoảng 20 dòng, dùng được cho agent của bạn ngay.

:::code chay-ben
:::

# 6. Trong AI: đáng giá bao nhiêu
> Quy trình 30 bước, mỗi bước 1% khả năng máy chết.

:::chay co_va_khong_checkpoint.py
import random
r = random.Random(0)
def chay(n, p, moi, tai=0):  #: `n` bước, mỗi bước có xác suất sập `p`. `moi`: lưu sau mỗi mấy bước, 0 là không lưu. `tai`: giá của một lần lưu.
    lam = i = luu = 0  #: Tổng công đã bỏ ra, đang ở bước mấy, và lần lưu gần nhất ở bước mấy.
    while i < n:
        lam += 1
        i += 1
        if r.random() < p:
            i = luu  #: Sập: quay về chỗ đã lưu. Không lưu gì thì về 0.
            continue
        if moi and i % moi == 0:
            luu = i
            lam += tai
    return lam  #: Tổng số bước đã phải làm, kể cả làm lại.
cach = [("không lưu", 0, 0), ("lưu mỗi 10 bước", 10, 0.1), ("lưu từng bước", 1, 0.1)]
for n in (10, 30, 100, 300):
    cot = []
    for ten, moi, tai in cach:
        tb = sum(chay(n, 0.01, moi, tai) for _ in range(400)) / 400
        cot.append(f"{ten} {tb:7.0f}")
    print(f"{n:4} bước: ", "   ".join(cot))  #: Cột đầu bùng nổ, hai cột sau gần như bằng chính số bước.
:::

Không có checkpoint thì công sức tăng theo **hàm mũ** của độ dài: quy trình 300 bước phải làm gần 1 900 bước mới xong.

# 7. Lỗi hay gặp
> Chạy lại mà không giống lần đầu.

:::hoi loi-1 tay
Chạy lại thì báo "bước 3 tên là 'gui_vip' nhưng nhật ký ghi 'gui_thuong'". Vì sao?
- [x] Có quyết định dựa trên thứ thay đổi giữa hai lần chạy, như giờ hiện tại, mà không nằm trong một bước :: Bọc cả việc đọc giờ, gọi random, gọi model vào bước. Kết quả của chúng khi đó được lấy từ nhật ký.
- [ ] File nhật ký bị hỏng trong lúc ghi, nên tên của bước 3 bị lẫn với tên của một bước khác :: Nhật ký ghi đúng những gì đã xảy ra.
- [ ] Máy tính khác nhau :: Có thể, nhưng nguyên nhân gốc vẫn là code không cho cùng kết quả.
:::

:::hoi loi-2
Ghi file rồi mới đổi tên. Vì sao người ta làm vậy? Đoạn này in gì?
```
import os, json
open("t.json", "w").write('{"buoc": 3')
try:
    json.load(open("t.json"))
except json.JSONDecodeError:
    print("file dở dang")
```
- [x] file dở dang :: Sập giữa lúc ghi là file hỏng. Ghi ra file tạm rồi `os.replace` sang tên thật: hoặc có bản cũ, hoặc có bản mới, không bao giờ có nửa bản.
- [ ] Không in gì :: JSON thiếu dấu đóng nên không đọc được.
- [ ] {"buoc": 3} :: Thiếu dấu đóng ngoặc.
:::

# 8. Bài tập
> Bài cuối là đồ thị trạng thái, phần lõi của LangGraph.

:::baitap dung-lai ben-nhan-chong-trung do-thi-trang-thai
:::

# 9. Kiểm tra
> Nhớ sổ nhật ký của thuyền trưởng.

:::giaithich giai-thich
Làm sao để một agent chạy dài có thể sập bất cứ lúc nào mà vẫn chạy tiếp đúng?
- Bọc mỗi việc có hậu quả thành một bước có tên, ghi kết quả vào nhật ký bền trước khi đi tiếp.
- Chạy lại thì bước đã có trong nhật ký trả kết quả cũ, không làm lại.
- Code giữa các bước phải cho cùng kết quả, nên giờ, số ngẫu nhiên và model đều nằm trong bước.
- Kẽ hở giữa làm và ghi được che bằng khóa chống trùng cố định gửi cho bên nhận.
:::

:::hoi kt-1 tay
Bước nào **không** cần khóa chống trùng?
- [ ] Trừ 50 nghìn trong ví của khách sau khi đặt đơn :: Trừ hai lần là mất tiền.
- [x] Đặt trạng thái đơn hàng thành "đã xác nhận" :: Làm mười lần vẫn là "đã xác nhận".
- [ ] Thêm một dòng vào bảng bình luận :: Hai dòng giống nhau.
:::
