---
title: Redis và cache
phase: 12
order: 4
summary: Trả lời lại thứ vừa trả lời thì nhanh gấp trăm lần. Khó ở chỗ khi nào thứ đã nhớ không còn đúng, và chuyện gì xảy ra lúc nó hết hạn giữa giờ cao điểm.
pattern: đọc cache trước, hết hạn có xê dịch, chỉ một người đi lấy lại
needs: [postgres, hash-table, chi-phi-do-tre]
mainTask: cache-aside
lab:
  id: redis-cache
  title: Cả đám cùng xông vào
  text: Một khóa nóng hết hạn. Mười request cùng thấy trống. Bao nhiêu cái đập vào database?
videos:
  - "G1rOthIU-uo | Redis in 100 Seconds | Fireship | Cả video | Nhìn nhanh các kiểu dữ liệu của Redis. | Mất điện thì dữ liệu trong Redis còn không?"
sources:
  - "Redis, Key eviction | https://redis.io/docs/latest/develop/reference/eviction/ | Đầy bộ nhớ thì bỏ khóa nào"
  - "Optimal Probabilistic Cache Stampede Prevention | https://cseweb.ucsd.edu/~avattani/papers/cache_stampede.pdf | Lấy lại sớm một cách ngẫu nhiên"
---

# 1. Bảng menu dán ở cửa
> Khách nào cũng hỏi "hôm nay có món gì". Dán tờ giấy ở cửa, đầu bếp khỏi trả lời 200 lần.

:::hoi doan-1 tay
Món cá hết lúc 12 giờ, tờ giấy vẫn ghi "có cá". Đây là vấn đề gì của cache?
- [ ] Cache chậm: người ta đọc giấy lâu hơn là hỏi bếp :: Nó rất nhanh, và sai rất nhanh.
- [x] Dữ liệu cũ: bản nhớ không còn khớp với sự thật :: Câu hỏi quan trọng nhất khi dùng cache là: **được phép cũ bao lâu?** Menu thì 5 phút, số dư thì không giây nào.
- [ ] Tờ giấy nhỏ quá :: Đó là chuyện dung lượng.
:::

:::hoi nhac-1 tay
Nhắc bài Hash table. Redis về bản chất là gì?
- [x] Một hash table rất lớn trong RAM, để nhiều máy cùng dùng qua mạng :: Có thêm hạn sống cho từng khóa và vài cấu trúc dữ liệu khác như list, set có thứ tự.
- [ ] Một database SQL chạy trong RAM, có bảng và khóa ngoại như PostgreSQL :: Không có bảng, không có JOIN.
- [ ] Một file trên đĩa :: Có thể ghi ra đĩa, nhưng dữ liệu sống trong RAM.
:::

# 2. Vì sao không nhớ trong biến Python
> Mỗi quầy một cuốn sổ riêng thì khách hỏi quầy A và quầy B được hai câu trả lời.

Một máy chủ web thường chạy vài tiến trình, và có vài máy. Dict trong Python là của **riêng một tiến trình**. Cần chung cho tất cả: phiên đăng nhập, đếm số lần gọi để giới hạn tốc độ, khóa chống trùng, hàng đợi, cache. Đó là việc của Redis: chậm hơn dict (nửa mili giây so với một phần mười triệu giây) nhưng **ai cũng thấy**.

# 3. Bốn quyết định
> Mỗi lần thêm cache là trả lời bốn câu này.

## Redis là gì

Redis là một chương trình giữ **một dict khổng lồ trong RAM**, và mọi máy của bạn đều nối vào được qua mạng.

```
SET  phien:a81f  "lan"  EX 3600     # ghi, tự xóa sau 3600 giây
GET  phien:a81f                      # đọc
INCR goi:lan:2026-12-23              # tăng một đơn vị, an toàn khi nhiều người cùng tăng
```

Vì sao `INCR` quan trọng? Đọc ra 5, cộng 1, ghi 6: hai người cùng làm thì mất một lượt, y như chuyện rút tiền ở bài trước. `INCR` làm cả ba việc trong **một** lệnh.

**Cache** là cất kết quả đã tính để khỏi tính lại. **Trúng** (*hit*) là có sẵn, **trượt** (*miss*) là phải đi tính. **TTL** (*time to live*) là thời gian sống.

## Tính tay

Gọi LLM mất 3 giây, đọc cache mất 5 ms, trúng 40%:

$$
0{,}4 \times 0{,}005 + 0{,}6 \times 3 = 1{,}8 \text{ giây}
$$

Trung bình giảm từ 3 còn 1,8 giây, và tiền giảm 40%.


**1. Khóa gồm những gì?** Mọi thứ ảnh hưởng tới kết quả: câu hỏi, model, phiên bản prompt, và **quyền của người hỏi**. Quên cái cuối là Nam đọc được câu trả lời của Lan.

**2. Sống bao lâu (*TTL*)?** Ngắn thì hay trượt, dài thì hay cũ. Dữ liệu đổi thì chủ động xóa khóa, còn TTL là lưới đỡ khi quên xóa.

**3. Đầy thì bỏ ai?** Redis dùng LRU gần đúng: bốc vài khóa ngẫu nhiên, bỏ khóa lâu không dùng nhất.

**4. Lúc hết hạn thì ai đi lấy lại?** Khóa nóng có 1 000 lượt mỗi giây, hết hạn, và cả nghìn lượt cùng thấy trống, cùng gọi LLM. Gọi là **bầy đàn giẫm đạp** (*cache stampede*). Ba cách chặn:
- Chỉ một người đi lấy, những người khác **chờ kết quả của người đó**.
- Trả luôn **bản cũ** trong lúc một người đi lấy bản mới.
- TTL có **xê dịch ngẫu nhiên**, để 10 000 khóa nạp cùng lúc không chết cùng lúc.

**Cache-aside** là cách dùng phổ biến nhất:

```
v = await redis.get(khoa)
if v is None:
    v = await tinh()
    await redis.set(khoa, v, ex=300 + random.randint(0, 60))
```

Khi ghi: sửa database **trước**, rồi **xóa** khóa, đừng ghi giá trị mới vào cache. Hai người ghi cùng lúc thì ghi vào cache dễ sai thứ tự, còn xóa thì xóa mấy lần cũng như nhau.

:::hoi vi-sao tay
Redis sập. Ứng dụng nên làm gì?
- [ ] Báo lỗi 500 cho tới khi Redis chạy lại, vì không có cache thì câu trả lời có thể sai :: Cache là để nhanh hơn, không phải để sống còn.
- [x] Bỏ qua cache, đi thẳng vào nguồn, và **giới hạn** số lượt đi thẳng :: Vế sau quan trọng: database quen được cache che chở, nhận 100% lượt là sập theo.
- [ ] Chờ Redis sống lại :: Người dùng không chờ.
:::

# 4. Khóa nóng vừa hết hạn
> Lấy lại mất 4 nhịp. Trong lúc đó request vẫn tới đều.

:::thuat
## Ai đi lấy lại
goi: chay(cach, so)
nhap: cach = "ai cũng lấy" :: "ai cũng lấy", "một người lấy" hoặc "trả bản cũ"
nhap: so = 8 :: Số request, mỗi nhịp hai cái
mau: Một người lấy, còn lại chờ | cach="một người lấy"
mau: Trả bản cũ trước | cach="trả bản cũ"
kiem: cach in ("ai cũng lấy", "một người lấy", "trả bản cũ") and 1 <= so <= 14 :: Một trong ba cách, tới 14 request.
ve: bang nk | cot=["nhịp", "request", "thấy gì", "chờ mấy nhịp"] | o=(len(nk) - 1, 2) if nk else None | ten=Các request tới sau khi khóa hết hạn
ve: tu {"lần đập vào database": db, "tổng nhịp chờ": cho, "bản mới có ở nhịp": co_luc} | ten=Thiệt hại
---
LAY = 4
#%%
def chay(cach, so):
    nk, db, cho, co_luc = [], 0, 0, None
    for r in range(so):  #= Một request tới
        t = r // 2
        if co_luc is not None and t >= co_luc:
            nk.append([t, r, "bản mới trong cache", 0])
            continue  #= Đã có bản mới  #: Nhịp {t}: request {r} lấy ngay từ cache.
        if co_luc is None or cach == "ai cũng lấy":
            db += 1
            co_luc = co_luc or t + LAY
            c = 0 if cach == "trả bản cũ" else LAY
            nk.append([t, r, "trống, tự đi lấy" if c else "bản cũ, và nhờ lấy lại ở phía sau", c])  #= Thấy trống nên đi lấy  #: Nhịp {t}: request {r} đập vào database. Đây là lần thứ {db}.
        else:
            c = 0 if cach == "trả bản cũ" else co_luc - t
            nk.append([t, r, "bản cũ" if c == 0 else "chờ người đang lấy", c])  #= Đã có người đi lấy rồi  #: Nhịp {t}: request {r} {'nhận bản cũ ngay, không chờ' if c == 0 else 'không đi lấy nữa, chờ ' + str(c) + ' nhịp cùng kết quả'}.
        cho += c
    return db  #: {cach}: đập vào database {db} lần, tổng cộng chờ {cho} nhịp.
:::

# 5. Tự code: cache không bị giẫm đạp
> Hạn có xê dịch, chỉ một người đi lấy, và trả bản cũ khi nguồn hỏng.

:::code cache-aside
:::

# 6. Trong AI: cache cho chatbot
> Câu hỏi thật phân bố rất lệch: vài câu được hỏi hoài. Cache bao nhiêu thì đáng?

:::chay cache_chatbot.py
import random
from collections import OrderedDict
r = random.Random(0)
N = 5000  #: 5000 câu hỏi khác nhau.
w = [1 / (i + 1) ** 0.9 for i in range(N)]  #: Câu đầu được hỏi rất nhiều, càng về sau càng hiếm. Lượt truy cập ngoài đời hầu như luôn lệch kiểu này.
cau = r.choices(range(N), w, k=40000)  #: 40 nghìn lượt hỏi.
def lru(co):  #: Đầy thì bỏ câu lâu không ai hỏi nhất.
    c, trung = OrderedDict(), 0
    for x in cau:
        if x in c:
            c.move_to_end(x)  #: Vừa được hỏi thì đưa về cuối hàng.
            trung += 1
        else:
            c[x] = 1
            if len(c) > co:
                c.popitem(False)  #: Bỏ câu ở đầu hàng.
    return trung / len(cau)
def gan_dung(co, mau=5):  #: Cách của Redis: bốc 5 câu ngẫu nhiên, bỏ câu cũ nhất trong 5 câu đó. Khỏi phải giữ thứ tự.
    luc, ds, trung = {}, [], 0
    for t, x in enumerate(cau):
        if x in luc:
            trung += 1
        else:
            if len(ds) >= co:
                i = min((r.randrange(len(ds)) for _ in range(mau)), key=lambda i: luc[ds[i]])
                del luc[ds[i]]
                ds[i] = ds[-1]  #: Lấp chỗ trống bằng phần tử cuối, đỡ phải dồn cả list.
                ds.pop()
            ds.append(x)
        luc[x] = t
    return trung / len(cau)
print(f"{'nhớ bao nhiêu câu':>18}{'trúng (LRU)':>13}{'trúng (kiểu Redis)':>20}{'tiền LLM còn':>14}{'trung bình chờ':>16}")
for co in (0, 50, 250, 1000, 5000):
    a = lru(co) if co else 0
    b = gan_dung(co) if co else 0
    cho = a * 5 + (1 - a) * 3000  #: Trúng thì 5 ms, trượt thì 3 giây.
    print(f"{co:18}{a:13.0%}{b:20.0%}{1 - a:14.0%}{cho:13.0f} ms")
:::

Nhớ 250 câu, tức 5% số câu khác nhau, đã trúng hơn 40% số lượt. Cách gần đúng của Redis chỉ kém LRU thật một chút, mà không tốn công giữ danh sách thứ tự.

# 7. Lỗi hay gặp
> Rò dữ liệu qua cache là loại lỗi khó thấy nhất: chỉ hiện ra khi đúng hai người hỏi cùng một câu.

:::hoi loi-1 tay
Khóa cache là `sha256(câu hỏi)`. Lan hỏi "Đơn của tôi đâu?", được trả lời, lưu lại. Nam hỏi y hệt. Nam thấy gì?
- [x] Đơn của Lan :: Câu trả lời phụ thuộc người hỏi thì khóa phải có người hỏi. An toàn hơn: chỉ cache những câu không dùng dữ liệu riêng.
- [ ] Đơn của Nam :: Cache không biết ai đang hỏi.
- [ ] Báo lỗi :: Không có lỗi nào. Đó mới là chuyện đáng sợ.
:::

:::hoi loi-2
Nhớ cả câu trả lời "không có". In ra gì?
```
kho, dem = {}, 0
def tim(k):
    global dem
    v = kho.get(k)
    if v is None:
        dem += 1
        v = kho[k] = {"a": 1}.get(k)
    return v
for _ in range(5): tim("z")
print(dem)
```
- [x] 5 :: "z" không tồn tại nên `None` được lưu, mà `None` lại trông như chưa có. Kẻ xấu hỏi toàn mã không tồn tại là đập thẳng vào database. Dùng một giá trị riêng để đánh dấu "đã tìm, không có".
- [ ] 1 :: Chỉ khi phân biệt được None với chưa có.
- [ ] 0 :: Lần đầu chắc chắn phải tìm.
:::

# 8. Bài tập
> Bài cuối là giới hạn tốc độ đúng cho nhiều máy chủ cùng lúc.

:::baitap xe-dich-ttl lru-gan-dung cua-so-truot
:::

# 9. Kiểm tra
> Nhớ tờ menu dán ở cửa.

:::giaithich giai-thich
Đồng nghiệp muốn "thêm Redis cho nhanh". Bạn hỏi lại những gì trước khi đồng ý?
- Dữ liệu được phép cũ bao lâu, và khi nó đổi thì ai xóa khóa.
- Khóa có đủ mọi thứ ảnh hưởng tới kết quả chưa, nhất là quyền của người hỏi.
- Khóa nóng hết hạn thì có bị cả đám cùng xông vào nguồn không: một người đi lấy, trả bản cũ, xê dịch hạn.
- Redis sập thì hệ thống có còn chạy không.
:::

:::hoi kt-1 tay
Vừa sửa hồ sơ người dùng trong database. Nên ghi giá trị mới vào cache, hay xóa khóa?
- [ ] Ghi giá trị mới để lần sau đỡ phải lấy :: Hai người sửa gần nhau: người ghi database sau có thể ghi cache trước, và cache giữ bản cũ tới hết hạn.
- [x] Xóa khóa, lần đọc sau tự lấy bản đúng :: Xóa hai lần cũng như một, không sợ sai thứ tự.
- [ ] Không làm gì, chờ hết hạn :: Người dùng vừa đổi tên xong mà vẫn thấy tên cũ sẽ nghĩ là hỏng.
:::
