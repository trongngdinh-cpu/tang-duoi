---
title: Log, metric và trace
phase: 12
order: 7
summary: Khách kêu chậm. Trung bình thì đẹp. Muốn biết chậm ở đâu, với ai, từ bao giờ thì cần đúng ba loại dấu vết, và phải ghi từ trước khi có chuyện.
pattern: metric báo có chuyện, trace chỉ chỗ, log nói vì sao
needs: [ci-cd, quan-sat, phan-phoi]
mainTask: histogram
lab:
  id: do-luong
  title: Đếm vào ngăn
  text: Không giữ một triệu con số. Chỉ đếm vào vài ngăn mà vẫn đoán được p95.
videos:
  - "lJ8ydIuPFeU | \"How NOT to Measure Latency\" by Gil Tene | Strange Loop Conference | Cả video | Bài nói kinh điển về vì sao trung bình và cả p99 vẫn hay lừa mình. | Coordinated omission là gì?"
sources:
  - "Prometheus, Histograms and summaries | https://prometheus.io/docs/practices/histograms/ | Vì sao không được lấy trung bình của các p95"
  - "W3C Trace Context | https://www.w3.org/TR/trace-context/ | Dạng của header traceparent"
---

# 1. Phòng khám đông khách
> "Trung bình mỗi người chờ 9 phút." Người chờ 2 tiếng ngồi cạnh bạn không vui.

:::hoi doan-1 tay
99 người chờ 1 phút, một người chờ 800 phút. Trung bình khoảng 9 phút. Con số đó mô tả ai?
- [ ] Đa số :: Đa số chờ 1 phút.
- [x] Không ai cả :: Dùng phân vị: p50 là 1 phút, p99 trở lên mới thấy người khổ. Trung bình trộn hai thế giới vào một con số vô nghĩa.
- [ ] Người chờ lâu nhất :: Người đó chờ 800 phút.
:::

:::hoi nhac-1 tay
Nhắc bài Quan sát. Mã nối các bước của cùng một lượt chat dùng để làm gì?
- [x] Từ một lời phàn nàn lần ra đúng chuỗi việc đã xảy ra: tìm gì, gọi model nào, mất bao lâu :: Hôm nay mã đó đi xuyên qua **nhiều dịch vụ**: web, worker, database.
- [ ] Để cuối tháng cộng số token của từng lượt, tính ra tiền cho mỗi khách rồi gửi hóa đơn :: Tiện thể thì được, nhưng không phải lý do chính.
- [ ] Để xếp thứ tự log :: Giờ giấc cũng xếp được, nhưng không tách được hai lượt chạy xen kẽ.
:::

# 2. Đồng hồ xe, camera hành trình, nhật ký thợ máy
> Đèn đỏ trên bảng đồng hồ: có chuyện. Camera: chuyện xảy ra ở khúc nào. Nhật ký: con ốc nào lỏng.

| | Trả lời | Giá |
|---|---|---|
| **Metric** | Có chuyện không, từ lúc nào, nặng cỡ nào | Rất rẻ, chỉ là vài con số mỗi phút |
| **Trace** | Chậm ở bước nào, của dịch vụ nào | Vừa, thường chỉ giữ một phần |
| **Log** | Cụ thể đã xảy ra gì | Đắt nhất khi nhiều khách |

Thiếu metric thì khách báo trước bạn. Thiếu trace thì các nhóm đổ lỗi cho nhau. Thiếu log thì biết chỗ mà không biết vì sao.

# 3. Ghi thế nào cho dùng được
> Quy tắc chung: ghi để máy lọc, không phải để người đọc từng dòng.

## Vì sao không dùng trung bình

100 lượt: 95 lượt mất 1 giây, 5 lượt mất 30 giây. Trung bình là $(95 + 150)/100 = 2{,}45$ giây. Con số đó không tả được ai cả: đa số nhanh hơn nhiều, còn 5 người kia chờ 30 giây và đã bỏ đi.

**Phân vị** (*percentile*): **p50** là 1 giây (một nửa số lượt nhanh hơn mức này). **p99** là 30 giây (99% nhanh hơn hoặc bằng). Nhìn p50 để biết người bình thường, nhìn p95 hoặc p99 để biết người khổ nhất.

## Tính tay: p95 từ histogram

| Ngăn | Số lượt | Cộng dồn |
|---|---|---|
| 0 tới 1 giây | 80 | 80 |
| 1 tới 3 giây | 18 | 98 |
| trên 3 giây | 2 | 100 |

Người thứ 95 nằm trong ngăn 1 tới 3 giây. Trong ngăn đó có 18 người, và ta cần người thứ $95 - 80 = 15$. Coi như họ rải đều: $1 + 2 \times 15/18 \approx$ **2,67 giây**.

Không giữ từng con số nào cả, chỉ ba con số đếm.


**Log có cấu trúc.** Mỗi dòng một JSON, có mã lượt, tên sự kiện, số liệu. `{"su_kien": "goi_llm", "ms": 2140, "token": 812, "luot": "a81f"}` lọc được. `"Gọi xong LLM rồi nhé, hơi lâu"` thì không. Đừng ghi mật khẩu, khóa, nội dung riêng tư.

**Bốn metric cho mỗi dịch vụ:** bao nhiêu lượt, bao nhiêu lỗi, chậm cỡ nào (phân vị), đầy cỡ nào (CPU, hồ kết nối, tuổi việc trong hàng). Dịch vụ AI thêm: token, tiền, tỉ lệ từ chối.

**Histogram.** Không giữ từng con số. Đặt sẵn vài ngăn: dưới 0,1 giây, dưới 0,3, dưới 1, dưới 3, còn lại, và đếm. Muốn p95 thì tìm ngăn chứa người thứ 95%, rồi chia đều bên trong ngăn. Lợi lớn nhất: hai máy thì **cộng** hai bảng đếm lại là đúng. Còn trung bình của hai con số p95 thì **không là gì cả**.

**Cẩn thận với nhãn.** Mỗi tổ hợp nhãn là một dãy số riêng. Nhãn `duong` có 20 giá trị thì tốt. Nhãn `ma_khach` có một triệu giá trị thì sập hệ thống đo. Thứ đó để cho log và trace.

**Trace đi qua dịch vụ** bằng một header chuẩn:

```
traceparent: 00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01
             bản  mã cả chuyến đi                  mã bước cha      có ghi
```

Mỗi dịch vụ giữ nguyên mã chuyến đi, thay mã bước bằng của mình rồi gửi tiếp. **Lấy mẫu ở đuôi** (*tail sampling*): chờ xong cả chuyến mới quyết định giữ, để luôn giữ được chuyến lỗi và chuyến chậm.

:::hoi vi-sao tay
Vì sao cần metric khi đã có log đầy đủ, đếm từ log cũng ra?
- [x] Đếm từ hàng tỉ dòng log thì chậm và đắt, còn metric thì luôn sẵn và rẻ như nhau dù khách đông gấp trăm :: Cảnh báo phải dựa trên thứ có ngay lập tức.
- [ ] Log hay sai :: Log không sai hơn metric.
- [ ] Không cần thật. Có log đầy đủ thì muốn con số nào cũng đếm ra được, thêm metric chỉ tốn chỗ lưu và tốn công giữ :: Hôm đông khách nhất, hệ thống log thường là thứ trễ nhất.
:::

# 4. Từ bảng đếm ra p95
> Đổi các ngăn để thấy độ chính xác phụ thuộc vào đâu.

:::thuat khoa=histogram
## Đếm rồi đoán phân vị
goi: p(ds, vach, q)
nhap: ds = [0.05, 0.2, 0.2, 0.4, 0.5, 0.7, 0.8, 1.2, 2.5, 9.0] :: Thời gian của từng request (giây)
nhap: vach = [0.1, 0.3, 1, 3, 10] :: Vạch trên của các ngăn
nhap: q = 0.9 :: Phân vị cần tìm
mau: Trung vị | q=0.5
mau: Ngăn quá rộng | vach=[1, 10]
kiem: 1 <= len(ds) <= 20 and vach == sorted(set(vach)) and 1 <= len(vach) <= 8 and max(ds) <= vach[-1] and 0 < q < 1 :: Tới 20 số không vượt vạch cuối, vạch tăng dần, phân vị giữa 0 và 1.
ve: bang [[f"tới {v}", n[j], luy[j] if luy[j] is not None else ""] for j, v in enumerate(vach)] | cot=["ngăn", "đếm", "cộng dồn"] | o=(o, 1) if o is not None else None | ten=Bảng đếm, thứ duy nhất được giữ lại
ve: tu {"đang xét": x, "cần người thứ": can, "đoán": du_doan, "đúng ra": that} | ten=Phân vị
---
def p(ds, vach, q):
    n, luy, o, x, can, du_doan = [0] * len(vach), [None] * len(vach), None, None, "?", "?"
    that = "?"
    for x in ds:
        o = next(j for j, v in enumerate(vach) if x <= v)
        n[o] += 1  #= Bỏ vào ngăn rồi quên con số đi  #: {x} giây vào ngăn "tới {vach[o]}".
    x, tong = None, 0
    can = round(q * len(ds), 2)
    for o in range(len(vach)):
        tong += n[o]
        luy[o] = tong  #= Cộng dồn từ ngăn đầu  #: Tới {vach[o]} giây có {tong} người. Cần người thứ {can}.
        if tong >= can:  #= Tới người cần tìm chưa  #: || Người đó nằm trong ngăn này. || Chưa tới.
            break
    duoi = vach[o - 1] if o else 0
    du_doan = round(duoi + (vach[o] - duoi) * (can - (tong - n[o])) / n[o], 2)
    that = sorted(ds)[max(0, -int(-can // 1) - 1)]
    return du_doan  #= Chia đều bên trong ngăn  #: Ngăn từ {duoi} tới {vach[o]} giây có {n[o]} người, đoán {du_doan} giây. Số thật là {that}. {'Lệch vì ngăn rộng: chỉ biết là nằm đâu đó bên trong.' if abs(du_doan - that) > 0.5 else 'Khá sát.'}
:::

# 5. Tự code: histogram cộng được
> Đếm, cộng nhiều máy, đoán phân vị. Đúng cách Prometheus làm.

:::code histogram
:::

# 6. Trong AI: trung bình của p95 là gì
> Ba máy phục vụ chatbot. Một máy bị chậm. Tính p95 theo ba cách.

:::chay p95_ba_may.py
import random
r = random.Random(0)
def pv(ds, q):  #: Phân vị tính đúng: xếp lại rồi lấy người ở vị trí `q`.
    return sorted(ds)[min(len(ds) - 1, int(q * len(ds)))]
may = {
    "máy 1": [r.lognormvariate(0, 0.4) for _ in range(9000)],
    "máy 2": [r.lognormvariate(0, 0.4) for _ in range(9000)],
    "máy 3 (chậm)": [r.lognormvariate(1.8, 0.5) for _ in range(900)],  #: Máy chậm, nhưng chỉ có ít khách.
}
for t, ds in may.items():
    print(f"{t:14} {len(ds):5} lượt   trung bình {sum(ds) / len(ds):5.2f}   p50 {pv(ds, 0.5):5.2f}   p95 {pv(ds, 0.95):6.2f}")
VACH = [0.25 * 1.5 ** i for i in range(12)]  #: Các vạch chia ngăn, mỗi vạch gấp rưỡi vạch trước.
def dem(ds):  #: Mỗi máy chỉ gửi về 13 con số đếm.
    return [sum(a < x <= b for x in ds) for a, b in zip([0] + VACH, VACH + [1e9])]
def tu_ngan(n, q):  #: Đoán phân vị từ bảng đếm, đúng cách tính tay ở trên.
    can, tong = q * sum(n), 0
    for i, c in enumerate(n):
        if tong + c >= can:
            duoi = VACH[i - 1] if i else 0
            tren = VACH[min(i, 11)]
            return duoi + (tren - duoi) * (can - tong) / c
        tong += c
tat = [x for ds in may.values() for x in ds]
gop = [sum(c) for c in zip(*map(dem, may.values()))]  #: Cộng ba bảng đếm, ngăn nào vào ngăn nấy.
sai = sum(pv(d, 0.95) for d in may.values()) / 3
print(f"\np95 thật của mọi khách         {pv(tat, 0.95):6.2f} giây")
print(f"trung bình ba con số p95       {sai:6.2f} giây, SAI")
print(f"cộng ba bảng đếm rồi mới tính  {tu_ngan(gop, 0.95):6.2f} giây, chỉ giữ 13 con số mỗi máy thay vì {len(tat)}")
:::

Lấy trung bình các p95 cho ra con số gấp đôi sự thật, vì máy chậm chỉ có ít khách mà được tính ngang phần. Cộng bảng đếm thì đúng gần như hoàn hảo.

# 7. Lỗi hay gặp
> Đo sai còn tệ hơn không đo.

:::hoi loi-1 tay
Bạn đo thời gian từ lúc hàm bắt đầu chạy tới lúc xong: 50 mili giây. Khách vẫn thấy 6 giây. Thời gian mất ở đâu?
- [x] Trong hàng chờ **trước khi** hàm chạy: hàng chờ kết nối, hàng chờ của máy chủ :: Đo ở chỗ gần khách nhất. Đồng hồ đặt sau hàng chờ thì không bao giờ thấy hàng chờ.
- [ ] Đồng hồ sai :: Đồng hồ đúng, đặt sai chỗ.
- [ ] Máy của khách quá chậm, mất tới gần 6 giây chỉ để vẽ xong kết quả lên màn hình :: Có thể một ít, không phải 6 giây.
:::

:::hoi loi-2
Mã lượt trong biến toàn cục, hai lượt async xen kẽ. In ra gì?
```
import asyncio
luot = None
async def xu_ly(ma):
    global luot
    luot = ma
    await asyncio.sleep(0)
    return luot
async def main(): print(await asyncio.gather(xu_ly("a"), xu_ly("b")))
asyncio.run(main())
```
- [x] ['b', 'b'] :: Log của lượt a mang mã của b. Dùng `contextvars.ContextVar`: mỗi task có bản riêng.
- [ ] ['a', 'b'] :: Biến toàn cục là chung cho mọi task.
- [ ] ['a', 'a'] :: b ghi đè sau cùng.
:::

# 8. Bài tập
> Bài cuối quyết định giữ chuyến nào khi không giữ nổi tất cả.

:::baitap log-cau-truc trace-w3c mau-duoi
:::

# 9. Kiểm tra
> Nhớ đèn đỏ, camera và nhật ký.

:::giaithich giai-thich
Khách báo "hôm nay bot chậm". Bạn dùng metric, trace và log theo thứ tự nào, mỗi thứ cho biết điều gì?
- Metric: phân vị độ trễ có tăng không, từ mấy giờ, ở dịch vụ nào, có trùng lúc phát hành không.
- Trace: mở một chuyến chậm, xem bước nào chiếm thời gian, tìm hay gọi model hay chờ hàng.
- Log: lọc theo mã chuyến đi để đọc chi tiết và lỗi cụ thể.
- Không dùng trung bình, không lấy trung bình các p95, và phải đo cả thời gian chờ trong hàng.
:::

:::hoi kt-1 tay
Bạn muốn thêm nhãn `ma_nguoi_dung` vào metric để xem ai bị chậm. Có nên không?
- [ ] Nên, nhãn càng chi tiết thì tìm ra người bị chậm càng nhanh :: Mỗi người một dãy số, một triệu người là một triệu dãy, nhân với số ngăn.
- [x] Không: để mã người dùng trong log và trace, metric chỉ có nhãn ít giá trị :: Tìm người bị chậm bằng cách lọc trace chậm.
- [ ] Nên, nhưng chỉ ban đêm :: Vẫn là một triệu dãy.
:::
