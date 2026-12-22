---
title: Asyncio
phase: 1
order: 20
summary: Một luồng, nhiều việc cùng chờ. Vì sao gọi 20 API một lúc mà không cần 20 luồng.
pattern: chờ đồng thời, giới hạn số việc
needs: [context-manager]
mainTask: goi-cung-luc
videos:
  - id: "oAkLSJNr5zY"
    title: "Python Tutorial: AsyncIO - Complete Guide to Asynchronous Programming with Animations"
    range: "Xem cả video, khá dài nên có thể chia hai lần"
    why: "Có hình động cho thấy event loop chuyển việc lúc nào."
    ask: "Khi nào nên dùng process thay cho asyncio?"
lab:
  id: event-loop
  title: Event loop
  text: So sánh làm lần lượt với asyncio.gather, đổi thời gian chờ của từng việc.
sources:
  - title: Coroutines and Tasks
    url: https://docs.python.org/3/library/asyncio-task.html
    note: await lần lượt thì chậm, gather giữ thứ tự kết quả, return_exceptions, TaskGroup và timeout
    checked: "2026-12-22"
---

# 1. Mất bao lâu
> `asyncio.sleep(1)` giả làm việc chờ mạng một giây.

:::hoi doan-1 tay
Đoạn này mất khoảng bao lâu?
```
async def main():
    await asyncio.sleep(1)
    await asyncio.sleep(1)
    await asyncio.sleep(1)
```
- [ ] 1 giây, vì có async :: `await` nghĩa là chờ cái này xong rồi mới đi tiếp. Viết ba `await` nối nhau vẫn là làm lần lượt.
- [x] 3 giây :: Có chữ `async` không tự làm mọi thứ chạy cùng lúc. Muốn chờ cùng lúc thì phải dùng `gather` hoặc tạo task.
- [ ] Gần như ngay lập tức :: `sleep` vẫn phải đủ một giây.
:::

:::hoi nhac-1
Nhắc bài generator. In ra gì?
```
def f():
    print("a")
    yield
    print("b")
g = f()
next(g)
print("c")
```
- [x] a c :: Chạy tới `yield` thì dừng, trả quyền lại cho người gọi. `async` dựa trên đúng khả năng này.
- [ ] a b c :: Phải gọi `next` lần nữa thì mới chạy qua `yield`.
- [ ] c :: `next(g)` có chạy phần đầu của hàm.
:::

# 2. Một đầu bếp, ba nồi
> Chờ nước sôi thì đi thái rau.

Một đầu bếp nấu ba món. Cách dở: đặt nồi một, đứng nhìn tới khi sôi, rồi mới đặt nồi hai. Cách khôn: đặt cả ba nồi, rồi nồi nào sôi thì quay lại làm tiếp nồi đó. Vẫn **một người**, nhưng nhanh gấp gần ba.

- **Coroutine**: công thức của một món, viết bằng `async def`.
- **await**: "chỗ này phải chờ, ai cần thì cứ dùng tôi".
- **Event loop**: cái đầu của người đầu bếp, nhớ nồi nào đang chờ gì.

Cách này chỉ có ích khi phần lớn thời gian là **chờ** (mạng, file, database). Nếu cả ba việc đều phải thái rau liên tục thì một người vẫn chỉ là một người.

# 3. Vì sao không dùng nhiều luồng
> Được, nhưng mỗi luồng tốn bộ nhớ và dễ giẫm chân nhau.

| Bạn đang | Dùng |
|---|---|
| Chờ mạng, nhiều việc nhỏ | `asyncio` |
| Chờ, nhưng thư viện không hỗ trợ async | Luồng (thread) |
| Tính toán nặng | Nhiều tiến trình (process), hoặc NumPy, GPU |

Với luồng, hệ điều hành có thể ngắt bạn ở **bất kỳ** dòng nào. Với asyncio, bạn chỉ bị ngắt ở chỗ có chữ `await`. Nhìn code là biết chỗ nào có thể đổi việc, nên ít lỗi hơn nhiều.

# 4. Nhìn event loop làm việc
> Đổi thời gian chờ rồi so hai cách.

:::khung AsyncLab
:::

Khung code bạn sẽ dùng mãi:

```
import asyncio

async def tai(url):
    await asyncio.sleep(1)      # chỗ này thật ra là gọi mạng
    return f"nội dung {url}"

async def main():
    kq = await asyncio.gather(tai("a"), tai("b"), tai("c"))
    print(kq)

asyncio.run(main())
```

`gather` trả kết quả theo **thứ tự bạn đưa vào**, không theo thứ tự ai xong trước. `asyncio.run` khởi động event loop, chỉ gọi một lần ở ngoài cùng.

# 5. Tự code: gọi nhiều việc cùng lúc
> Code của bạn chạy bằng asyncio thật, ngay trong trang này.

:::code goi-cung-luc
:::

# 6. Trong AI: hỏi model 6 câu, tối đa 2 câu một lúc
> API nào cũng giới hạn số lần gọi. Gọi ào ào là bị chặn.

:::chay gioi_han.py
import asyncio
import time

async def hoi_model(cau, cua, bat_dau):
    async with cua:                       # chỉ 2 người được ở bên trong
        t = time.perf_counter() - bat_dau
        print(f"{t:.1f}s gửi  {cau}")
        await asyncio.sleep(0.3)
    return f"trả lời {cau}"

async def main():
    cua = asyncio.Semaphore(2)
    bat_dau = time.perf_counter()
    viec = [hoi_model(f"câu {i}", cua, bat_dau) for i in range(1, 7)]
    kq = await asyncio.gather(*viec)
    print(f"{time.perf_counter() - bat_dau:.1f}s xong cả {len(kq)} câu")

asyncio.run(main())
:::

`Semaphore(2)` là cái cửa có 2 vé. Hết vé thì người sau chờ. Làm lần lượt thì mất 1.8 giây, đi từng cặp thì khoảng 0.9 giây.

# 7. Lỗi hay gặp
> Quên await là lỗi đầu tiên của mọi người.

:::hoi loi-1 tay
Đoạn này in ra gì?
```
async def lay():
    return 5
async def main():
    x = lay()
    print(x)
```
- [ ] 5 :: Thiếu `await`. Gọi hàm async chỉ tạo ra coroutine, thân hàm chưa chạy, y như generator.
- [x] `<coroutine object lay ...>`, kèm cảnh báo "never awaited" :: Phải viết `x = await lay()`. Thấy chữ "coroutine object" thì tìm chỗ thiếu `await`.
- [ ] None :: Bạn nhận được một object, không phải None.
:::

:::hoi loi-2 tay
Trong hàm async có dòng `time.sleep(5)`. Chuyện gì xảy ra?
- [ ] Chỉ hàm đó chờ 5 giây, việc khác vẫn chạy :: Đó là `await asyncio.sleep(5)`.
- [x] Mọi việc khác đứng yên 5 giây :: `time.sleep` giữ luôn cả luồng, event loop không được quay lại. Tính toán nặng cũng gây ra chuyện này.
- [ ] Python báo lỗi :: Không báo gì. Bạn chỉ thấy chương trình chậm lạ thường.
:::

:::hoi loi-3
In ra gì?
```
import asyncio
async def viec(t):
    await asyncio.sleep(t)
    print(t)
    return t
async def main():
    print(await asyncio.gather(viec(0.2), viec(0.1)))
asyncio.run(main())
```
- [ ] 0.2, 0.1, [0.2, 0.1] :: Việc chờ ít hơn xong trước nên in trước.
- [x] 0.1, 0.2, [0.2, 0.1] :: In theo thứ tự xong. Nhưng list kết quả thì theo thứ tự bạn đưa vào.
- [ ] 0.1, 0.2, [0.1, 0.2] :: `gather` không xếp kết quả theo ai xong trước.
:::

# 8. Bài tập
> Bài khó tự viết một event loop bé xíu bằng generator.

:::baitap lan-luot-hay-cung-luc gioi-han-goi loop-mini
:::

# 9. Kiểm tra
> Dùng hình ảnh đầu bếp nếu thích.

:::giaithich giai-thich
Vì sao asyncio giúp gọi 20 API nhanh hơn nhiều, nhưng không giúp gì khi phải nhân hai ma trận lớn?
- Gọi API thì phần lớn thời gian là chờ, CPU rảnh.
- Lúc chờ, event loop chuyển sang chạy việc khác trên cùng một luồng.
- Nhân ma trận thì CPU bận liên tục, không có lúc nào để nhường.
- Tính toán nặng cần nhiều tiến trình, thư viện như NumPy, hoặc GPU.
:::

:::hoi kt-1 tay
Khi nào event loop được phép chuyển từ việc này sang việc khác?
- [ ] Bất cứ lúc nào, sau vài mili giây :: Đó là cách của luồng, do hệ điều hành quyết định.
- [x] Chỉ khi việc đang chạy gặp `await` thật sự phải chờ, hoặc chạy xong :: Vì vậy giữa hai `await`, code của bạn không bị ai chen vào.
- [ ] Khi gọi một hàm khác :: Gọi hàm thường thì không nhường quyền cho ai.
:::
