---
title: Lập kế hoạch rồi mới làm
phase: 9
order: 3
summary: ReAct đi từng bước. Kế hoạch cho phép chạy song song và nhìn trước chi phí. Khi nào dùng cái nào, và khi nào phải lập lại.
pattern: việc là đồ thị, chạy những gì đã đủ điều kiện
needs: [agent-la-gi, topo-sort, asyncio]
mainTask: chay-ke-hoach
lab:
  id: lap-ke-hoach
  title: Kế hoạch là một đồ thị
  text: Việc nào đủ điều kiện thì chạy cùng lúc. Một việc hỏng kéo theo những việc nào?
sources:
  - "ReAct | https://arxiv.org/abs/2210.03629 | Suy nghĩ, hành động, quan sát xen kẽ"
  - "Plan-and-Solve Prompting | https://arxiv.org/abs/2305.04091 | Lập kế hoạch trước rồi làm theo"
  - "An LLM Compiler for Parallel Function Calling | https://arxiv.org/abs/2312.04511 | Kế hoạch thành đồ thị để gọi hàm song song"
---

# 1. Nấu ba món cho bữa tối
> Cơm 30 phút, canh 20 phút, rau 5 phút. Một bếp ba lò.

:::hoi doan-1 tay
Làm xong từng món rồi mới nghĩ món kế tiếp. Mất bao lâu?
- [x] 55 phút :: Trong khi cắm cơm rồi nấu canh song song thì 30 phút là xong hết. Muốn vậy phải **nhìn trước cả bữa**.
- [ ] 30 phút :: Chỉ khi biết làm song song.
- [ ] 5 phút :: Chưa kịp chín cơm.
:::

:::hoi nhac-1 tay
Nhắc bài Topological Sort. Việc nào được chạy trước?
- [x] Việc có số phụ thuộc còn lại bằng 0 :: Xong một việc thì giảm bộ đếm của những việc chờ nó. Hôm nay dùng lại y hệt.
- [ ] Việc ngắn nhất :: Ngắn mà chưa đủ nguyên liệu thì vẫn phải chờ.
- [ ] Việc được viết ra đầu tiên trong danh sách :: Thứ tự viết không nói gì về phụ thuộc.
:::

# 2. Đi chợ có danh sách và không có
> Không danh sách: đi tới đâu mua tới đó, về nhà nhớ ra thiếu hành, quay lại.

Có danh sách: chia cho ba người đi ba quầy, xong sớm. Nhưng tới nơi thấy hết cá, danh sách không biết phải làm gì. Phải có người đứng đó **sửa danh sách**.

Agent tốt làm cả hai: có danh sách, và sẵn sàng sửa khi thực tế khác dự tính.

# 3. Ba kiểu
> Đánh đổi giữa linh hoạt và nhìn xa.

## Kế hoạch là một đồ thị

Việc: so giá vé Hà Nội đi Huế và Hà Nội đi Đà Nẵng, rồi viết tóm tắt.

```
A: tìm vé Huế        (2 giây)
B: tìm vé Đà Nẵng    (3 giây)
C: so sánh, cần A và B   (1 giây)
D: viết tóm tắt, cần C   (2 giây)
```

Làm lần lượt: $2 + 3 + 1 + 2 = 8$ giây. A và B không cần nhau nên chạy cùng lúc: $\max(2, 3) + 1 + 2 = 6$ giây.

Đây đúng là **topological sort** của Phase 3: mỗi đợt lấy ra những việc mà mọi thứ nó cần đã xong. Khác một chỗ: việc có thể hỏng. B hỏng thì C không có đủ đầu vào, nên C và D phải bỏ, còn A thì vẫn giữ được kết quả.


**ReAct.** Mỗi vòng: suy nghĩ một câu, làm một việc, nhìn kết quả. Linh hoạt nhất. Chậm vì mỗi bước một lần gọi model, và dễ quên mục tiêu ban đầu khi đường dài.

```
Thought: Cần biết giá vé trước.
Action: tim_ve[Hà Nội, Huế]
Observation: 850 nghìn
```

**Lập kế hoạch rồi làm.** Gọi model một lần để ra cả danh sách việc kèm phụ thuộc, code chạy hết, gọi model lần nữa để tổng hợp. Nhanh, rẻ, người dùng xem trước được. Yếu khi thực tế khác dự tính.

**Có kế hoạch, sửa khi cần.** Làm theo kế hoạch, việc nào hỏng hoặc ra điều bất ngờ thì đưa phần **đã xong** và phần còn lại cho model lập lại.

Chạy song song thì thời gian không phải là tổng mà là **đường dài nhất** trong đồ thị:

$$
T = \max_{\text{đường đi}} \sum_{v \,\in\, \text{đường}} t_v
$$

Một mẹo đơn giản và rất hiệu quả: cho agent một **file việc cần làm**, bắt nó cập nhật sau mỗi bước. Mục tiêu luôn nằm ở cuối context, không bị trôi đi.

:::hoi vi-sao tay
Kế hoạch có 12 việc, việc thứ 3 trả về kết quả khác hẳn dự đoán. Nên làm gì?
- [ ] Làm tiếp 9 việc còn lại cho đủ :: Đổ công vào một kế hoạch đã sai.
- [ ] Bỏ hết kết quả đang có, lập kế hoạch mới từ đầu :: Phí những gì đã đúng.
- [x] Giữ kết quả đã có, hỏi model lập lại phần còn lại :: Nhưng phải giới hạn số lần lập lại, không thì nó ngồi lập kế hoạch cả ngày.
:::

# 4. Chạy theo từng đợt
> Đổi việc bị hỏng để xem hiệu ứng dây chuyền.

:::thuat khoa=chay-ke-hoach
## Đồ thị việc
goi: chay(can, hong)
nhap: can = {"tìm vé": [], "tìm khách sạn": [], "thời tiết": [], "so giá": ["tìm vé", "tìm khách sạn"], "lịch trình": ["so giá", "thời tiết"]} :: Mỗi việc cần những việc nào
nhap: hong = "" :: Việc sẽ bị hỏng
mau: Khách sạn không tìm được | hong="tìm khách sạn"
mau: Hỏng một việc phụ | hong="thời tiết"
mau: Kế hoạch có vòng tròn | can={"a": ["c"], "b": ["a"], "c": ["b"], "d": []}
kiem: isinstance(can, dict) and 1 <= len(can) <= 8 and all(c in can for cs in can.values() for c in cs) :: Tới 8 việc, và việc nào được nhắc tới cũng phải có trong danh sách.
ve: dt {v: [k for k in can if v in can[k]] for v in can} | dang=dot | da=xong | cho=bo | ten=Cam đang chạy, việc bị bỏ có viền riêng
ve: tu {v: ("xong" if v in xong else "hỏng" if v in loi else "bỏ qua" if v in bo else "đang chạy" if v in dot else "chờ") for v in can} | sang=dot | ten=Trạng thái
---
#%%
def chay(can, hong):
    xong, loi, bo, dot, lan = [], [], [], [], 0
    while True:
        dot = [v for v in can if v not in xong + loi + bo and all(c in xong for c in can[v])]  #= Tìm mọi việc đã đủ điều kiện  #: {'Đủ điều kiện: ' + ', '.join(dot) + '. Chạy cùng lúc.' if dot else 'Không còn việc nào chạy được.'}
        if not dot:
            break
        lan += 1
        loi += [v for v in dot if v == hong]
        xong += [v for v in dot if v != hong]  #= Chạy cả đợt, chờ hết  #: Hết đợt {lan}. {f'"{hong}" hỏng!' if hong in dot else 'Mọi việc trong đợt đều xong.'}
        dot = []
        them = [v for v in can if v not in bo + loi and any(c in loi + bo for c in can[v])]
        while them:
            bo += them  #= Bỏ mọi việc phụ thuộc vào việc hỏng  #: Không làm được nữa: {', '.join(them)}.
            them = [v for v in can if v not in bo + loi and any(c in loi + bo for c in can[v])]
    con = [v for v in can if v not in xong + loi + bo]
    return xong  #: {'Kế hoạch có vòng tròn: ' + ', '.join(con) + ' chờ lẫn nhau mãi. Phải kiểm tra trước khi chạy.' if con else f'{len(can)} việc trong {lan} đợt.' + (' Đưa phần còn lại cho model lập lại.' if loi else '')}
:::

# 5. Tự code: bộ chạy kế hoạch
> Model đưa ra JSON, code của bạn chạy song song.

:::code chay-ke-hoach
:::

# 6. Trong AI: đo ba kiểu
> 3 000 nhiệm vụ ngẫu nhiên, mỗi việc có 8% hỏng.

:::chay ba_kieu.py
import random
r = random.Random(0)
MODEL, HAM = 2.0, 1.5  #: Giây cho một lần gọi model, và cho một lần chạy hàm.
def nhiem_vu():  #: Một nhiệm vụ là 4 tới 10 việc, mỗi việc có thể cần vài việc đứng trước.
    n = r.randint(4, 10)
    return {i: [j for j in range(i) if r.random() < 0.3] for i in range(n)}
def react(can):  #: Từng bước: mỗi việc một lần gọi model và một lần chạy hàm. Hỏng thì làm lại ngay.
    t = goi = 0
    for _ in can:
        while True:
            t += MODEL + HAM
            goi += 1
            if r.random() > 0.08:
                break
    return True, t + MODEL, goi + 1
def ke_hoach(can, sua):  #: `sua` là số lần được phép lập lại kế hoạch.
    t, goi, xong = MODEL, 1, set()  #: Gọi model một lần để ra kế hoạch.
    while True:
        hong = False
        while not hong:
            dot = [v for v in can if v not in xong and set(can[v]) <= xong]  #: Những việc đã đủ điều kiện để chạy.
            if not dot:
                break
            t += HAM  #: Cả đợt chạy **song song** nên chỉ tốn thời gian của một việc.
            for v in dot:
                if r.random() > 0.08:
                    xong.add(v)
                else:
                    hong = True
        if not hong:
            return True, t + MODEL, goi + 1  #: Gọi model lần cuối để viết kết luận.
        if goi > sua:
            return False, t, goi
        t += MODEL  #: Có việc hỏng: gọi model lập lại phần còn thiếu, giữ nguyên phần đã xong.
        goi += 1
bo = [nhiem_vu() for _ in range(3000)]  #: Cùng một bộ 3000 nhiệm vụ cho cả ba kiểu, để so cho công bằng.
cach = [
    ("ReAct, từng bước", react),
    ("kế hoạch cứng", lambda c: ke_hoach(c, 0)),
    ("kế hoạch, lập lại tối đa 3 lần", lambda c: ke_hoach(c, 3)),
]
for ten, f in cach:
    kq = [f(c) for c in bo]
    xong, giay, goi = (sum(k[i] for k in kq) / len(kq) for i in range(3))
    print(f"{ten:32} xong {xong:4.0%}   {giay:5.1f} giây   {goi:.1f} lần gọi model")
:::

Mô phỏng này giả định kế hoạch ban đầu luôn đúng. Ngoài đời thì không, nên ReAct vẫn thắng ở những việc phải mò mẫm.

# 7. Lỗi hay gặp
> Kế hoạch đẹp trên giấy.

:::hoi loi-1 tay
Model đưa ra kế hoạch gọi hàm `dat_ve_may_bay`, nhưng bạn không có hàm đó. Khi nào nên phát hiện?
- [x] Trước khi chạy bất cứ việc nào :: Kiểm tra cả kế hoạch: hàm có thật, tham chiếu có thật, không vòng tròn. Gửi danh sách lỗi cho model sửa. Rẻ hơn nhiều so với hỏng ở bước 7.
- [ ] Khi chạy tới việc đó :: Đã tốn 6 việc, có thể đã gửi email cho khách.
- [ ] Không cần, model biết các hàm mình có :: Nó vẫn có thể bịa.
:::

:::hoi loi-2
Song song với `gather`. In ra gì?
```
import asyncio
async def viec(ten, hong):
    await asyncio.sleep(0.01)
    if hong: raise ValueError(ten)
    return ten
async def chinh():
    r = await asyncio.gather(viec("a", False), viec("b", True), return_exceptions=True)
    return [type(x).__name__ for x in r]
print(asyncio.run(chinh()))
```
- [x] ['str', 'ValueError'] :: Lỗi nằm trong list kết quả. Quên kiểm tra là bạn đưa một ngoại lệ vào việc kế tiếp như dữ liệu.
- [ ] Báo lỗi ValueError :: Đó là khi không có return_exceptions.
- [ ] ['str'] :: Kết quả luôn đủ hai phần tử.
:::

# 8. Bài tập
> Bài cuối là lập kế hoạch kiểu cổ điển, không cần LLM.

:::baitap doc-react kiem-ke-hoach tim-ke-hoach
:::

# 9. Kiểm tra
> Nhớ bữa tối ba món và danh sách đi chợ.

:::giaithich giai-thich
So sánh cách đi từng bước (ReAct) với cách lập kế hoạch trước. Bạn chọn theo tiêu chí nào?
- ReAct quyết định sau mỗi kết quả nên linh hoạt, nhưng gọi model nhiều và chạy lần lượt.
- Lập kế hoạch cho thấy trước mọi việc, chạy song song được, ít lần gọi model hơn.
- Kế hoạch dễ hỏng khi thực tế khác dự tính, nên cần lập lại phần còn thiếu, có giới hạn số lần.
- Đường đi rõ thì lập kế hoạch, phải mò mẫm thì đi từng bước.
:::

:::hoi kt-1 tay
Kế hoạch: A (3 giây), B (5 giây), C cần A và B (2 giây), D cần A (1 giây). Chạy song song mất bao lâu?
- [ ] 11 giây :: Đó là chạy lần lượt.
- [x] 7 giây :: Đường dài nhất là B rồi C: 5 + 2.
- [ ] 5 giây :: Còn C phải chờ B.
:::
