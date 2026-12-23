---
title: Bộ nhớ và cache
phase: 2
order: 3
summary: Từ thanh ghi tới ổ đĩa, chỗ nào càng gần CPU càng nhanh và càng nhỏ. Cùng Big O mà nhanh hơn 10 lần là vì vậy.
pattern: đọc liền mạch, dùng lại dữ liệu vừa đọc
needs: [big-o, nhi-phan]
mainTask: cache-lru-dem
lab:
  id: bo-nho-cache
  title: CPU cache
  text: Đọc mảng theo hàng hoặc theo cột, đếm số lần phải ra tới RAM.
books:
  - "Computer Systems: A Programmer's Perspective | Randal Bryant, David O'Hallaron | Chương 6, The Memory Hierarchy | Có đủ hình và số đo cho từng tầng bộ nhớ. | https://csapp.cs.cmu.edu/"
videos:
  - "WDIkqP4JbkE | code::dive conference 2014 - Scott Meyers: Cpu Caches and Why You Care | NOKIA Technology Center Wrocław | Nửa đầu là đủ cho bài này | Cùng một phép cộng, chỉ đổi thứ tự duyệt mà nhanh chậm hẳn. Ví dụ bằng C++ nhưng đọc hiểu được. | Duyệt ma trận theo cột chậm hơn theo hàng, vì sao?"
sources:
  - "Latency numbers every programmer should know | https://gist.github.com/jboner/2841832 | Bảng độ trễ kinh điển của từng tầng, các con số chỉ mang tính bậc lớn"
  - "numpy.ndarray internals | https://numpy.org/doc/stable/dev/internals.html | Mảng NumPy cất liền nhau theo hàng (C order)"
---

# 1. Lấy sữa ở đâu
> Tủ lạnh nhà bạn, siêu thị đầu ngõ, hay nông trại ở Mộc Châu.

:::hoi doan-1 tay
Đọc từ cache trong CPU mất khoảng 1 nano giây. Đọc từ RAM mất khoảng bao nhiêu?
- [ ] Cũng khoảng 1 nano giây :: RAM nằm ngoài CPU, xa hơn hẳn.
- [x] Khoảng 100 nano giây :: Chậm hơn chừng 100 lần. Trong lúc chờ đó CPU làm được vài trăm phép tính, nếu có dữ liệu.
- [ ] Khoảng 1 giây :: Quá lâu. Ổ cứng quay cũng chỉ mất khoảng 10 phần nghìn giây.
:::

:::hoi nhac-1 tay
Nhắc bài Big O. Hai đoạn code cùng O(n) mà một đoạn chạy nhanh hơn 10 lần. Big O sai à?
- [ ] Sai, hai đoạn cùng O(n) thì thời gian phải gần bằng nhau :: Big O không hứa hai đoạn cùng loại thì nhanh như nhau.
- [x] Không sai, Big O bỏ qua hằng số :: Hôm nay bạn sẽ thấy cái hằng số đó đến từ đâu.
- [ ] Không thể xảy ra :: Rất hay xảy ra.
:::

# 2. Bàn học, kệ sách, thư viện
> Đang học thì sách để trên bàn. Bàn chỉ để được vài cuốn.

| Tầng | Như là | Dung lượng | Thời gian lấy |
|---|---|---|---|
| Thanh ghi | Đang cầm trên tay | vài trăm byte | dưới 1 ns |
| Cache L1 | Trên bàn | khoảng 64 KB | khoảng 1 ns |
| Cache L2, L3 | Kệ trong phòng | vài MB tới vài chục MB | 4 tới 40 ns |
| RAM | Kho dưới nhà | 8 tới 64 GB | khoảng 100 ns |
| SSD | Thư viện trong phố | hàng TB | khoảng 100 000 ns |
| Mạng | Đặt từ nước ngoài | không giới hạn | hàng triệu ns |

Mỗi lần xuống kho, bạn không lấy một cuốn mà bê cả một chồng. CPU cũng vậy: mỗi lần ra RAM, nó mang về **64 byte liền nhau**, gọi là một *cache line*.

# 3. Hai thói quen giúp chương trình nhanh
> Phần cứng đoán bạn sắp cần gì. Hãy để nó đoán đúng.

## Vì sao phải có nhiều tầng

Bộ nhớ nhanh thì đắt và phải nằm sát CPU, nên chỉ làm được ít. Bộ nhớ rẻ thì to nhưng ở xa. Không có loại nào vừa nhanh, vừa to, vừa rẻ. Giải pháp là **xếp tầng**: giữ thứ hay dùng ở tầng nhanh, phần còn lại ở tầng chậm.

Cách này chỉ hiệu quả nhờ một sự thật về chương trình: chúng **không** đọc bộ nhớ lung tung. Đọc ô này thì rất có thể sắp đọc ô bên cạnh, và sắp đọc lại chính nó. Hai tính chất này gọi là **spatial locality** và **temporal locality**.

- **Cache hit** (*trúng*): thứ cần tìm có sẵn trong cache.
- **Cache miss** (*trượt*): không có, phải ra tầng dưới. CPU đứng chờ khoảng 100 ns, đủ thời gian để làm vài trăm phép cộng.
- **Đuổi** (*eviction*): cache đầy thì bỏ bớt. Quy tắc phổ biến là bỏ thứ **lâu nhất chưa dùng**, viết tắt là LRU.


**Dùng thứ nằm cạnh nhau.** Đọc một ô thì bảy ô bên cạnh đã được mang về cùng lúc, đọc tiếp chúng gần như miễn phí. Đi từng ô của mảng thì chỉ một trên tám lần phải ra RAM.

**Dùng lại thứ vừa dùng.** Dữ liệu vừa đọc còn nằm trong cache. Để lâu thì bị thứ khác đẩy ra.

Vì vậy mảng thắng danh sách liên kết khi duyệt, dù cùng O(n): các nút nằm rải rác, mỗi nút một lần ra RAM.

:::hoi vi-sao tay
Vì sao list của Python không hưởng lợi nhiều từ cache như mảng NumPy?
- [ ] Vì ô của list nằm rải rác khắp bộ nhớ, không ô nào cạnh ô nào :: Các ô của list nằm liền nhau, nhưng mỗi ô chỉ chứa một mũi tên.
- [x] Vì ô của list chỉ là mũi tên tới object nằm rải rác :: Đọc giá trị phải đi theo mũi tên. Mảng NumPy cất thẳng các con số cạnh nhau.
- [ ] Vì Python không dùng cache :: Mọi chương trình đều đi qua cache.
:::

# 4. Đếm số lần ra RAM
> Mỗi lần trượt cache, cả một dòng được mang về.

## Ma trận nằm trong bộ nhớ ra sao

Bộ nhớ chỉ là **một dãy ô dài**, không có hàng và cột. Ma trận 2 chiều phải được trải ra thành một dãy. NumPy và C trải theo hàng: hết hàng 0 rồi tới hàng 1.

```
[[a b c]
 [d e f]]     →  a b c d e f
```

Phần tử ở hàng `i`, cột `j` nằm ở vị trí `i × số_cột + j`. Đi ngang một hàng là đi qua các ô **liền nhau**. Đi dọc một cột là mỗi bước **nhảy cả một hàng**. Con số nhảy đó gọi là *stride*.


:::thuat
## Duyệt theo hàng
goi: duyet(hang, cot, True)
nhap: hang = 4 :: Số hàng
nhap: cot = 8 :: Số cột
kiem: 1 <= hang <= 6 and 4 <= cot <= 8 :: 1 tới 6 hàng, 4 tới 8 cột.
ve: bang luoi | o=(i, j) | tu=[(k // cot, k % cot) for d in cache for k in range(d * DONG, d * DONG + DONG) if k < hang * cot] | ten=Ma trận trong RAM. Ô viền xanh là đang có trong cache
ve: hang [f"ô {d * DONG}–{d * DONG + DONG - 1}" for d in cache] | ten=Cache chứa được 2 dòng, mỗi dòng 4 ô
---
DONG, CHO = 4, 2

def duyet(hang, cot, theo_hang):
    i = j = 0
    luoi = [[r * cot + c for c in range(cot)] for r in range(hang)]
    thu_tu = [(r, c) for r in range(hang) for c in range(cot)] if theo_hang else [(r, c) for c in range(cot) for r in range(hang)]
    cache = []
    for i, j in thu_tu:
        d = luoi[i][j] // DONG
        if d in cache:  #: Đọc ô {luoi[i][j]}. || Có sẵn trong cache. || Không có, phải ra RAM.
            cache.remove(d)  #+ trúng cache
        elif len(cache) == CHO:
            cache.pop(0)
            cache.append(d)  #+ ra RAM  #: Mang về các ô {d * DONG} tới {d * DONG + DONG - 1}, đẩy dòng cũ nhất ra.
            continue
        else:
            cache.append(d)  #+ ra RAM  #: Mang về các ô {d * DONG} tới {d * DONG + DONG - 1}.
            continue
        cache.append(d)
    return cache  #: Xong. Trúng cache {dem["trúng cache"]} lần, ra RAM {dem["ra RAM"]} lần.
## Duyệt theo cột
goi: duyet(hang, cot, False)
nhap: hang = 4 :: Số hàng
nhap: cot = 8 :: Số cột
kiem: 1 <= hang <= 6 and 4 <= cot <= 8 :: 1 tới 6 hàng, 4 tới 8 cột.
ve: bang luoi | o=(i, j) | tu=[(k // cot, k % cot) for d in cache for k in range(d * DONG, d * DONG + DONG) if k < hang * cot] | ten=Vẫn ma trận đó, vẫn 32 lần đọc
ve: hang [f"ô {d * DONG}–{d * DONG + DONG - 1}" for d in cache] | ten=Cache chứa được 2 dòng, mỗi dòng 4 ô
---
DONG, CHO = 4, 2

def duyet(hang, cot, theo_hang):
    i = j = 0
    luoi = [[r * cot + c for c in range(cot)] for r in range(hang)]
    thu_tu = [(r, c) for r in range(hang) for c in range(cot)] if theo_hang else [(r, c) for c in range(cot) for r in range(hang)]
    cache = []
    for i, j in thu_tu:
        d = luoi[i][j] // DONG
        if d in cache:  #: Đọc ô {luoi[i][j]}. || Có sẵn trong cache. || Không có, phải ra RAM.
            cache.remove(d)  #+ trúng cache
        elif len(cache) == CHO:
            cache.pop(0)
            cache.append(d)  #+ ra RAM  #: Mang về các ô {d * DONG} tới {d * DONG + DONG - 1}, đẩy dòng cũ nhất ra.
            continue
        else:
            cache.append(d)  #+ ra RAM  #: Mang về các ô {d * DONG} tới {d * DONG + DONG - 1}.
            continue
        cache.append(d)
    return cache  #: Xong. Trúng cache {dem["trúng cache"]} lần, ra RAM {dem["ra RAM"]} lần.
:::

Cùng 32 lần đọc, cùng kết quả. Theo hàng ra RAM 8 lần, theo cột ra RAM cả 32 lần: vừa mang một dòng về thì chưa kịp dùng hết đã bị đẩy ra.

## Tự đo trên máy bạn

```
import numpy as np, time
a = np.zeros((5000, 5000))
t = time.perf_counter(); [a[i, :].sum() for i in range(5000)]; print("hàng", time.perf_counter() - t)
t = time.perf_counter(); [a[:, j].sum() for j in range(5000)]; print("cột ", time.perf_counter() - t)
```

Lưu thành file rồi chạy trong terminal. Theo cột thường chậm hơn vài lần, tùy máy.

# 5. Tự code: đếm số lần trượt cache
> Viết một cái cache giả lập, bỏ dòng lâu không dùng nhất.

:::code cache-lru-dem
:::

# 6. Trong AI: chở dữ liệu tốn hơn tính toán
> LLM sinh mỗi token phải đọc lại toàn bộ tham số của model.

:::chay bang_thong.py
tham_so_gb = 14  #: 7 tỷ tham số × 2 byte = 14 GB.
for ten, gb_moi_giay in [("RAM laptop", 60), ("GPU chơi game", 500), ("GPU máy chủ", 3000)]:  #: Ba loại máy, khác nhau ở **băng thông**: mỗi giây chở được bao nhiêu GB từ bộ nhớ tới chip.
    print(f"{ten:>14}: nhiều nhất {gb_moi_giay / tham_so_gb:6.1f} token mỗi giây")  #: Mỗi token phải đọc hết 14 GB một lần, nên lấy băng thông chia cho 14 là ra số token tối đa. Thực tế luôn thấp hơn.
:::

Con số này không nhắc gì tới tốc độ tính của chip. Với một người dùng, nút thắt là **băng thông bộ nhớ**: mỗi token phải kéo 14 GB qua ống. Vì vậy nén model xuống 4 bit không chỉ tiết kiệm chỗ mà còn nhanh hơn gần bốn lần.

# 7. Lỗi hay gặp
> Cả hai đều cho kết quả đúng.

:::hoi loi-1 tay
Bạn đọc 1 triệu dòng từ file, mỗi lần đọc **một byte** từ ổ đĩa. Vấn đề là gì?
- [ ] Tốn RAM, vì mỗi byte đọc lên đều được giữ lại thành một object riêng :: Đọc từng byte thì gần như không tốn RAM.
- [x] Mỗi lần gọi ra ổ đĩa đều đắt, nên phải đọc cả khối lớn một lần :: Đó là lý do `open()` của Python tự đọc sẵn vài KB vào bộ đệm, dù bạn chỉ xin một dòng.
- [ ] Không có vấn đề gì :: Chênh lệch có thể tới hàng nghìn lần.
:::

:::hoi loi-2 tay
Chương trình dùng nhiều RAM hơn máy có. Nó không báo lỗi mà chậm đi cả nghìn lần. Vì sao?
- [ ] CPU nóng lên vì làm việc liên tục nên máy tự giảm tốc độ xuống :: Không liên quan.
- [x] Hệ điều hành đang chuyển bớt dữ liệu ra ổ đĩa rồi lại đọc vào :: Gọi là swap. SSD chậm hơn RAM khoảng nghìn lần nên mọi thứ như đứng hình. Mở trình quản lý tác vụ xem RAM trước khi nghi code.
- [ ] Python đang dọn rác :: Dọn rác không chậm tới mức đó.
:::

# 8. Bài tập
> Luôn hỏi: lần đọc này có phải đi xa không?

:::baitap thoi-gian-trung-binh chuyen-khoi chon-cach-chua
:::

# 9. Kiểm tra
> Dùng hình ảnh cái bàn học.

:::giaithich giai-thich
Hai vòng lặp cùng đọc đủ mọi ô của một ma trận lớn, một đi theo hàng, một đi theo cột. Vì sao tốc độ khác nhau?
- Ma trận nằm trong bộ nhớ theo từng hàng liền nhau.
- Mỗi lần ra RAM, CPU mang về cả một cụm ô nằm cạnh nhau.
- Đi theo hàng thì dùng hết cụm đó. Đi theo cột thì mỗi ô nằm ở một cụm khác nhau.
- Số phép tính như nhau, nhưng số lần phải chờ RAM khác nhau nhiều lần.
:::

:::hoi kt-1 tay
Sắp theo tốc độ, từ nhanh tới chậm?
- [ ] RAM, cache, SSD, mạng :: Cache nhanh hơn RAM khoảng 100 lần.
- [x] Cache, RAM, SSD, mạng :: Càng gần CPU càng nhanh và càng nhỏ.
- [ ] Cache, SSD, RAM, mạng :: SSD chậm hơn RAM khoảng nghìn lần.
:::
