---
title: Queue và deque
phase: 3
order: 8
summary: Vào trước ra trước. Vì sao list làm queue rất chậm, và vòng tròn ô nhớ giải quyết ra sao.
pattern: hàng đợi, ring buffer
needs: [stack]
mainTask: hang-doi-vong
lab:
  id: queue
  title: Ring buffer
  text: Hàng đợi chạy vòng trên một mảng cố định, không bao giờ phải dời phần tử.
videos:
  - "XuCbpw6Bj1U | Data structures: Introduction to Queues | mycodeschool | Cả video | Hình vẽ rõ, đi từ hàng người chờ tới các thao tác. | Vì sao dùng list.pop(0) làm hàng đợi thì chậm?"
sources:
  - "collections.deque | https://docs.python.org/3/library/collections.html#collections.deque | append và popleft ở cả hai đầu đều gần O(1), có maxlen để tự bỏ phần tử cũ"
---

# 1. Ai được phục vụ trước
> Các yêu cầu gửi tới một server LLM: A, rồi B, rồi C.

:::hoi doan-1
In ra gì?
```
from collections import deque
q = deque()
for x in "ABC":
    q.append(x)
print(q.popleft())
```
- [x] A :: `append` thêm vào cuối, `popleft` lấy ở đầu. Ai tới trước được phục vụ trước.
- [ ] C :: Đó là `pop()`, tức là stack.
- [ ] B :: Không có cách lấy nào ra phần tử ở giữa.
:::

:::hoi nhac-1 tay
Nhắc bài Stack. Server LLM xử lý yêu cầu theo kiểu stack thì chuyện gì xảy ra khi đông khách?
- [ ] Vẫn ổn, vì server xử lý hết mọi yêu cầu nên ai rồi cũng tới lượt :: Khi yêu cầu mới tới liên tục, yêu cầu cũ bị đè mãi ở dưới.
- [x] Người gửi đầu tiên có thể không bao giờ được trả lời :: Stack luôn phục vụ cái mới nhất. Vì vậy hàng chờ công bằng phải dùng queue.
- [ ] Nhanh gấp đôi :: Thứ tự phục vụ không đổi tổng khối lượng việc.
:::

# 2. Xếp hàng mua trà sữa
> Vào ở cuối hàng, ra ở đầu hàng.

Queue có hai đầu với hai việc khác nhau: thêm ở **cuối**, lấy ở **đầu**. Stack thì cả hai việc ở cùng một đầu.

Deque (đọc là "đếch") cho làm cả bốn việc: thêm và lấy ở cả hai đầu. Vì vậy một `deque` dùng làm stack hay queue đều được.

# 3. Vì sao không dùng list
> `ds.pop(0)` cho đúng kết quả. Vấn đề là cái giá.

Lấy phần tử đầu của list thì mọi phần tử còn lại dời lên một ô. Hàng dài 100 000 thì mỗi lần lấy là 100 000 lần dời.

Người xếp hàng thật thì ai cũng bước lên một bước. Nhưng trong bộ nhớ có cách hay hơn: **mọi người đứng yên, chỉ dời tấm biển "đầu hàng"**. Người đầu đi rồi thì biển chuyển sang ô kế tiếp.

Nhưng biển cứ chạy sang phải thì hết mảng, trong khi các ô bên trái đã trống. Cách sửa: tới ô cuối thì **vòng lại ô 0**. Đó là ring buffer.

## Làm thử bằng tay: ring buffer 4 ô

`dau` là ô của người đứng đầu, `n` là số người. Người mới đứng ở ô `(dau + n) % 4`.

| Việc | Mảng | dau | n |
|---|---|---|---|
| Thêm a, b, c | `a b c _` | 0 | 3 |
| Lấy ra a | `_ b c _` | 1 | 2 |
| Thêm d, vào ô (1+2)%4 = 3 | `_ b c d` | 1 | 3 |
| Thêm e, vào ô (1+3)%4 = **0** | `e b c d` | 1 | 4 |

Người `e` đứng ở ô 0 nhưng là người **cuối** hàng. Thứ tự hàng đợi không còn trùng với thứ tự trong mảng, và điều đó không sao cả, vì `dau` cho biết bắt đầu từ đâu.

Vì sao cất `n` mà không cất vị trí cuối? Vì khi đầu và cuối trùng ô, bạn không phân biệt được hàng **rỗng** với hàng **đầy**. Có `n` thì hết mập mờ.

:::chay do_queue.py
from collections import deque
import time
n = 40_000
for ten, tao, lay in (("list ", list, lambda q: q.pop(0)), ("deque", deque, lambda q: q.popleft())):  #: Hai cách làm hàng đợi, cùng một việc: lấy từng người ở đầu cho tới hết.
    q = tao(range(n))
    t = time.perf_counter()
    while q:
        lay(q)  #: `list.pop(0)` dời mọi phần tử còn lại. `deque.popleft` chỉ dời con trỏ.
    print(ten, f"{(time.perf_counter() - t) * 1000:.0f} ms")
:::

# 4. Hàng đợi chạy vòng
> Theo dõi ô "dau" và ô "cuoi" khi chúng vòng lại.

:::thuat khoa=hang-doi-vong
## Ring buffer
goi: chay(viec, suc_chua)
nhap: viec = ["A", "B", "C", "lấy", "lấy", "D", "E", "lấy", "F"] :: Thêm tên, hoặc "lấy"
nhap: suc_chua = 4 :: Số ô
mau: Hàng đầy | viec=["A", "B", "C", "D", "E"]
mau: Hàng rỗng | viec=["A", "lấy", "lấy"]
kiem: 1 <= suc_chua <= 10 and len(viec) <= 16 :: Từ 1 tới 10 ô, tối đa 16 việc.
ve: day o | tro=dau,cuoi | sang=[dau] if n else [] | bo=[i for i in range(suc_chua) if (i - dau) % suc_chua >= n] | ten=Mảng cố định, ô gạch là ô trống
ve: hang ra | ten=Các phần tử đã lấy ra, theo thứ tự
bien: dau, n, cuoi
---
def chay(viec, suc_chua):
    o, dau, n, ra = [""] * suc_chua, 0, 0, []  #= Mảng cố định, dau = 0, chưa có ai
    cuoi = 0  #: Mảng {suc_chua} ô, chưa có ai.
    for v in viec:
        if v == "lấy":
            if n == 0:
                continue  #= Hàng rỗng: không có gì để lấy  #: Hàng rỗng, không lấy được.
            ra.append(o[dau])
            dau = (dau + 1) % suc_chua  #= Lấy ở ô dau rồi dời dau tới một ô, hết thì vòng về 0  #? Đang lấy ở ô {truoc.dau}, mảng có {suc_chua} ô. dau dời tới ô nào? | Ô {(truoc.dau + 1) % suc_chua} | Ô {truoc.dau + 1 if truoc.dau + 1 == suc_chua else truoc.dau} | Ô {truoc.dau + 2}  #: Lấy {ra[-1]} ra. dau dời sang ô {dau}.
            n -= 1
        else:
            if n == suc_chua:
                continue  #= Hàng đầy: từ chối  #: Hàng đầy, không nhận {v}.
            cuoi = (dau + n) % suc_chua  #= Ô trống tiếp theo là dau + n, cũng vòng lại
            o[cuoi] = v
            n += 1  #: Đặt {v} vào ô {cuoi}. Đang có {n} người.
    return ra
:::

Phép `% suc_chua` là toàn bộ mẹo: ô 4 của mảng 4 ô chính là ô 0. Không có phần tử nào bị dời, nên thêm và lấy đều O(1).

| Thao tác | `list` | `deque` |
|---|---|---|
| Thêm cuối | O(1) | O(1) |
| Lấy đầu | O(n) | O(1) |
| Đọc phần tử ở giữa | O(1) | O(n) |

`deque` nhanh ở hai đầu nhưng chậm ở giữa. Cần nhảy tới ô bất kỳ thì vẫn dùng list.

# 5. Tự viết hàng đợi vòng
> Không được dời phần tử, không được dùng `pop(0)`.

:::code hang-doi-vong
:::

# 6. Trong AI: gom yêu cầu thành batch
> GPU xử lý 8 câu hỏi cùng lúc gần như nhanh bằng 1 câu.

:::chay gom_batch.py
from collections import deque

hang = deque([(0, "A"), (1, "B"), (2, "C"), (9, "D"), (10, "E")])  #: Mỗi yêu cầu là một cặp: tới lúc mấy ms, tên gì.
TOI_DA, CHO = 4, 5  #: Hai giới hạn: batch to nhất, và chờ lâu nhất.
bay_gio = 0  #: Đồng hồ giả lập.

while hang:
    batch = [hang.popleft()]  #: Luôn có ít nhất một yêu cầu: người đứng đầu hàng.
    han = max(bay_gio, batch[0][0]) + CHO  #: Hạn chót để gom: tính từ lúc máy rảnh hoặc lúc người đầu tiên tới, lấy cái muộn hơn, rồi chờ thêm 5 ms.
    while hang and len(batch) < TOI_DA and hang[0][0] <= han:  #: Ba điều kiện: còn người, batch chưa đầy, và người kế tiếp tới kịp trước hạn.
        batch.append(hang.popleft())  #: Cho người đó vào batch.
    bay_gio = han  #: Hết hạn thì chạy, dù batch chưa đầy.
    print(f"Lúc {bay_gio:>2} ms chạy batch:", [ten for _, ten in batch])
:::

Đây là dynamic batching, kỹ thuật cơ bản của mọi server LLM. Chờ lâu hơn thì batch to hơn, tốn ít GPU hơn, nhưng người dùng phải đợi. Lại là một đánh đổi.

`deque(maxlen=20)` cũng rất hay dùng: giữ đúng 20 tin nhắn gần nhất, tin cũ tự rơi ra.

# 7. Lỗi hay gặp
> Cả hai đều liên quan tới lúc hàng đầy.

:::hoi loi-1
In ra gì?
```
from collections import deque
q = deque(maxlen=3)
for i in range(5):
    q.append(i)
print(list(q))
```
- [ ] [0, 1, 2] :: `maxlen` không từ chối phần tử mới.
- [x] [2, 3, 4] :: Khi đầy, thêm vào cuối thì phần tử ở đầu tự rơi ra, không báo gì. Tiện cho lịch sử chat, nguy hiểm cho hàng đợi việc phải làm.
- [ ] Báo IndexError :: Không có lỗi nào.
:::

:::hoi loi-2 tay
Trong ring buffer chỉ lưu `dau` và `cuoi`, không lưu số phần tử. Khi `dau == cuoi` thì hàng đang thế nào?
- [ ] Chắc chắn đang rỗng, vì hai đầu gặp nhau :: Lúc đầy, `cuoi` cũng vòng lại đúng chỗ `dau`.
- [ ] Chắc chắn đầy :: Lúc mới tạo, cả hai cùng bằng 0 mà hàng rỗng.
- [x] Không phân biệt được rỗng với đầy :: Vì vậy phải lưu thêm số phần tử, hoặc luôn chừa một ô trống.
:::

# 8. Bài tập
> Bài cuối ghép queue với ý của monotonic stack.

:::baitap yeu-cau-gan-day queue-hai-stack max-cua-so
:::

# 9. Kiểm tra
> So sánh với stack khi trả lời.

:::giaithich giai-thich
Vì sao ring buffer lấy phần tử đầu trong O(1), còn list thì O(n)?
- List phải dời mọi phần tử còn lại lên một ô để lấp chỗ trống.
- Ring buffer không dời gì, chỉ tăng chỉ số `dau`.
- Chỗ trống ở đầu mảng được dùng lại nhờ phép chia lấy dư, nên mảng không bị trôi mãi.
:::

:::hoi kt-1 tay
Việc nào cần queue chứ không phải stack?
- [ ] Hoàn tác thao tác gần nhất :: Vào sau ra trước, là stack.
- [x] In tài liệu của nhiều người trên một máy in :: Ai gửi trước in trước.
- [ ] Kiểm tra thẻ HTML lồng nhau :: Thẻ mở sau phải đóng trước, là stack.
:::
