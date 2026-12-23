---
title: Khi khách đông gấp mười
phase: 12
order: 10
summary: Máy bận 80% thì ổn, 95% thì sập, dù chỉ thêm 15%. Vì sao hàng chờ nổ tung, tìm chỗ nghẽn thế nào, và chia khách cho các máy ra sao.
pattern: tìm chỗ nghẽn trước, chừa chỗ trống, rồi mới thêm máy
needs: [bao-mat, queue, he-phan-tan]
mainTask: can-bang-tai
lab:
  id: mo-rong
  title: Chia khách cho các máy
  text: Bốn máy, một máy chậm. Chia đều là cách tệ.
sources:
  - "Google SRE Book, Handling Overload | https://sre.google/sre-book/handling-overload/ | Từ chối bớt để không sập hẳn"
  - "The Power of Two Random Choices, Mitzenmacher | https://www.eecs.harvard.edu/~michaelm/postscripts/mythesis.pdf | Vì sao chỉ cần nhìn hai máy ngẫu nhiên"
---

# 1. Quầy thu ngân siêu thị
> Chiều thường: không phải chờ. Chiều 30 Tết: khách chỉ đông thêm một nửa, mà hàng dài gấp hai mươi.

:::hoi doan-1 tay
Một quầy phục vụ được 60 khách mỗi giờ. Có 54 khách tới mỗi giờ, đến lúc nào không báo trước. Trung bình có mấy người trong hàng?
- [ ] Gần như không ai, vì 54 nhỏ hơn 60 :: Đúng nếu khách tới đều như đồng hồ.
- [x] Khoảng 9 người :: Khách tới dồn cục. Lúc dồn thì ùn, lúc vắng thì thời gian rảnh **không để dành được**.
- [ ] 54 người :: Đó là cả giờ.
:::

:::hoi nhac-1 tay
Nhắc bài Hàng đợi. Thêm 90 worker mà hàng vẫn dài, database thì đỏ. Bài học?
- [x] Thêm máy ở chỗ không nghẽn thì chỉ đẩy đám đông tới chỗ nghẽn nhanh hơn :: Hôm nay học cách tìm ra chỗ nghẽn bằng phép tính.
- [ ] 90 worker là chưa đủ, phải thêm cỡ 900 worker nữa thì hàng mới ngắn lại :: Database sẽ chết hẳn.
- [ ] Database lúc nào cũng là chỗ nghẽn :: Với ứng dụng AI, thường là hạn mức LLM hoặc GPU.
:::

# 2. Ống nước và khúc hẹp nhất
> Thay ống to ở mọi nơi trừ khúc hẹp nhất thì nước vẫn chảy như cũ.

Mỗi hệ thống tại một thời điểm có **một** chỗ nghẽn. Nới chỗ đó thì chỗ nghẽn chuyển sang nơi khác. Mở rộng là một vòng lặp: đo, tìm chỗ hẹp nhất, nới, đo lại.

# 3. Ba công thức và bốn cách
> Toán ở đây ngắn, và dùng được cả đời.

## Tính tay: cần mấy máy

Chatbot có 30 lượt hỏi mỗi giây lúc cao điểm. Mỗi lượt mất 4 giây. Một máy xử lý được 25 lượt cùng lúc.

1. Luật Little: lúc nào cũng có $30 \times 4 = 120$ lượt đang chạy.
2. Chia cho sức chứa: $120 / 25 = 4{,}8$, tức là 5 máy thì **vừa khít**, bận 96%.
3. Nhìn công thức chờ: bận 96% thì chờ rất lâu. Muốn bận khoảng 70% thì cần $4{,}8 / 0{,}7 \approx 7$ máy.
4. Hỏng một máy còn 6, bận 80%, vẫn chịu được. Vậy **7 máy**.

Bốn dòng phép tính, làm trước khi mua gì.

**Không giữ trạng thái** (*stateless*) nghĩa là: request nào vào máy nào cũng được. Nếu lịch sử chat nằm trong biến Python của máy 1 thì lượt sau rơi vào máy 2 là mất sạch. Để lịch sử ở database hoặc Redis thì thêm bớt máy thoải mái.


**Luật Little.** Trong hệ thống ổn định, số việc đang có mặt bằng tốc độ tới nhân thời gian ở lại:

$$
L = \lambda \, W
$$

20 request mỗi giây, mỗi cái mất 3 giây thì lúc nào cũng có 60 cái đang chạy. Vậy cần 60 chỗ, không cần đoán.

**Máy bận tới đâu thì chờ bao lâu.** Với một máy, khách tới ngẫu nhiên, $\rho$ là phần thời gian máy bận, $S$ là thời gian phục vụ một khách:

$$
W = \frac{S}{1 - \rho}
$$

Bận 50% thì mất gấp 2 lần $S$. 80%: gấp 5. 90%: gấp 10. 95%: gấp 20. Đừng nhắm tới 100%. **Chừa 20 tới 40%** không phải là phí, đó là giá của việc trả lời nhanh.

**Bốn cách mở rộng, theo thứ tự nên thử:**
1. **Làm ít đi**: cache, prompt ngắn hơn, model nhỏ hơn, bỏ việc thừa.
2. **Máy to hơn**: đơn giản nhất, đủ cho rất nhiều sản phẩm.
3. **Nhiều máy hơn**: cần ứng dụng **không giữ trạng thái**, mọi thứ cần nhớ để ở Redis hoặc database.
4. **Chia dữ liệu** (*sharding*): khó nhất, để sau cùng.

**Chia khách** (*load balancing*): lần lượt từng máy thì đơn giản nhưng không biết máy nào đang kẹt. Tốt mà rẻ: **bốc hai máy ngẫu nhiên, chọn máy đang ít việc hơn**. Riêng với LLM còn nên gửi các câu có chung phần đầu về cùng một máy, để dùng lại KV cache.

**Quá sức thì từ chối.** Nhận hết rồi trả lời ai cũng muộn thì tệ hơn là phục vụ tốt 80% và báo ngay cho 20% còn lại.

:::hoi vi-sao tay
Người dùng thấy lỗi thì ứng dụng tự gọi lại 3 lần. Lúc hệ thống quá tải, chuyện gì xảy ra?
- [ ] Người dùng đỡ phải bấm lại, và vì đã tự thử lại nên tỉ lệ thành công lúc nào cũng tăng :: Lúc bình thường thì đúng.
- [x] Tải tăng gấp bốn đúng vào lúc yếu nhất, và hệ thống không tự gượng dậy được nữa :: Gọi là bão thử lại. Chữa bằng chờ tăng dần có ngẫu nhiên, hạn mức thử lại, và cầu dao.
- [ ] Không ảnh hưởng :: Mỗi lần gọi lại là một request thật.
:::

# 4. Một máy đang chậm
> Máy thứ tư chậm gấp bốn. Mỗi nhịp có hai khách mới.

:::thuat khoa=can-bang-tai
## Chia thế nào
goi: chia(cach, so_khach)
nhap: cach = "lần lượt" :: "lần lượt", "ít việc nhất" hoặc "bốc hai"
nhap: so_khach = 16 :: Số khách
mau: Nhìn hết rồi chọn máy ít việc nhất | cach="ít việc nhất"
mau: Bốc hai máy, chọn máy rảnh hơn | cach="bốc hai"
kiem: cach in ("lần lượt", "ít việc nhất", "bốc hai") and 1 <= so_khach <= 30 :: Một trong ba cách, tới 30 khách.
ve: cot xep | sang=[m] if m is not None else [] | ten=Số khách đang ở mỗi máy (máy cuối chậm gấp bốn)
ve: tu {"khách thứ": k, "nhịp": t, "nhìn thấy": nhin} | ten=Đang chia
ve: tu {"chờ lâu nhất": max(cho) if cho else 0, "chờ trung bình": round(sum(cho) / len(cho), 1) if cho else 0} | ten=Khách phải ở lại bao nhiêu nhịp
---
import random
CAN = [2, 2, 2, 8]
#%%
def chia(cach, so_khach):
    r, xong, xep, cho, m, k, t, nhin = random.Random(4), [[] for _ in CAN], [0] * 4, [], None, None, 0, ""
    for k in range(so_khach):
        t = k // 2
        m = None
        xep = [sum(x > t for x in ds) for ds in xong]  #= Một khách tới  #: Nhịp {t}. Đang có {xep} khách ở bốn máy.
        if cach == "lần lượt":
            m, nhin = k % 4, "không nhìn gì"
        elif cach == "ít việc nhất":
            m, nhin = xep.index(min(xep)), "cả bốn máy"
        else:
            a, b = r.sample(range(4), 2)
            m, nhin = (a if xep[a] <= xep[b] else b), f"máy {a + 1} và máy {b + 1}"
        dau = max([t] + xong[m])
        xong[m].append(dau + CAN[m])
        xep[m] += 1
        cho.append(xong[m][-1] - t)  #= Chọn máy  #: {cach}: vào máy {m + 1}, ở lại {cho[-1]} nhịp.{' Lại rơi vào máy chậm.' if m == 3 else ''}
    m = None
    return max(cho)  #: Trung bình {sum(cho) / len(cho):.1f} nhịp, lâu nhất {max(cho)}. {'Một phần tư số khách bị đẩy vào máy chậm.' if cach == 'lần lượt' else 'Máy chậm tự khắc nhận ít khách hơn, không ai phải báo là nó chậm.'}
:::

# 5. Tự code: bộ chia tải
> Bốc hai, bỏ máy hỏng, thử lại máy đã khỏe, và cho máy nghỉ tử tế.

:::code can-bang-tai
:::

# 6. Trong AI: bận bao nhiêu là vừa
> Mô phỏng hàng trăm nghìn request vào một cụm GPU, mỗi câu trả lời dài ngắn khác nhau.

:::chay ban_bao_nhieu.py
import heapq
import random
def mo_phong(may, ban, n=40000, S=2.0, hat=0):  #: `may` máy chung một hàng chờ, bận `ban` phần thời gian. Mỗi câu trả lời trung bình 2 giây.
    r = random.Random(hat)
    lam = ban * may / S  #: Số câu tới mỗi giây để đạt đúng mức bận đó.
    t = 0.0
    ranh = [0.0] * may  #: Heap: mỗi máy rảnh lúc mấy giờ.
    cho = []
    for _ in range(n):
        t += r.expovariate(lam)  #: Khách tới cách nhau ngẫu nhiên.
        dau = max(t, heapq.heappop(ranh))  #: Lấy máy rảnh sớm nhất. Chưa rảnh thì khách phải chờ tới lúc đó.
        xong = dau + r.expovariate(1 / S)  #: Câu trả lời dài ngắn khác nhau.
        heapq.heappush(ranh, xong)
        cho.append(xong - t)
    cho.sort()
    return sum(cho) / n, cho[int(0.95 * n)], lam
print(f"mỗi câu trả lời trung bình 2 giây\n{'máy bận':>8}{'1 máy: tb / p95':>20}{'8 máy: tb / p95':>20}{'8 máy phục vụ':>17}")
for ban in (0.5, 0.7, 0.8, 0.9, 0.95):
    a, b, _ = mo_phong(1, ban)
    c, d, lam = mo_phong(8, ban)
    print(f"{ban:8.0%}{a:11.1f} /{b:6.1f}s{c:11.1f} /{d:6.1f}s{lam:12.1f} câu/s")
:::

Hai điều cần nhớ. Gần đầy thì thời gian chờ dựng đứng. Và **tám máy chung một hàng** chịu được mức bận cao hơn hẳn tám hàng riêng: cùng bận 90%, chờ ngắn đi nhiều lần. Vì vậy siêu thị tốt chỉ có một hàng chung cho mọi quầy.

# 7. Lỗi hay gặp
> Kiểm thử tải cũng có thể tự lừa mình.

:::hoi loi-1 tay
Bạn thử tải bằng 10 luồng, mỗi luồng gửi, chờ trả lời, rồi mới gửi tiếp. Hệ thống bị treo 5 giây. Báo cáo cho thấy p99 vẫn đẹp. Vì sao?
- [x] Lúc hệ thống treo thì 10 luồng cũng ngừng gửi, nên chỉ ghi nhận 10 lượt chậm thay vì hàng trăm khách thật bị kẹt :: Khách thật không lịch sự chờ nhau. Phải gửi theo **đồng hồ**, bất kể đã trả lời chưa.
- [ ] Hệ thống thật sự tốt: p99 đẹp nghĩa là 99% số khách không bị ảnh hưởng, 5 giây treo đó chỉ rơi vào vài người :: Nó vừa treo 5 giây.
- [ ] p99 không dùng được :: Dùng được, nhưng đo sai cách.
:::

:::hoi loi-2
Chuyển sang nhiều máy. In ra gì?
```
class May:
    def __init__(self): self.phien = {}
a, b = May(), May()
a.phien["lan"] = "đã đăng nhập"
print([m.phien.get("lan") for m in (a, b, a)])
```
- [x] ['đã đăng nhập', None, 'đã đăng nhập'] :: Lan bị đăng xuất "lúc có lúc không", tùy máy nào nhận. Trạng thái phải ở chỗ chung.
- [ ] ['đã đăng nhập', 'đã đăng nhập', 'đã đăng nhập'] :: Mỗi máy một bộ nhớ riêng.
- [ ] [None, None, None] :: Máy a có.
:::

# 8. Bài tập
> Bài cuối tính chính xác chỗ nghẽn mà không cần chạy thử tải.

:::baitap little tu-co-gian tim-cho-nghen
:::

# 9. Kiểm tra
> Nhớ siêu thị chiều 30 Tết.

:::giaithich giai-thich
Tuần sau có sự kiện, dự kiến khách đông gấp năm. Bạn chuẩn bị thế nào?
- Đo hiện tại: bao nhiêu lượt mỗi giây, mỗi lượt giữ tài nguyên bao lâu, dùng luật Little tính số chỗ cần.
- Tìm chỗ nghẽn: máy web, database, hay hạn mức LLM. Nới đúng chỗ đó.
- Chừa chỗ trống vì gần đầy thì hàng chờ dựng đứng, và thử tải bằng cách gửi theo đồng hồ.
- Chuẩn bị cách từ chối bớt và giảm chất lượng có kiểm soát khi vẫn quá sức.
:::

:::hoi kt-1 tay
GPU bận 92%, p95 là 14 giây. Sếp muốn p95 dưới 5 giây mà không giảm khách. Hướng nào hợp lý?
- [ ] Tối ưu để GPU bận tới 99%, vì mỗi phần trăm rảnh rỗi là một phần sức mạnh đang bị bỏ phí :: Hàng chờ sẽ dài thêm nhiều lần.
- [x] Đưa mức bận xuống khoảng 70%: thêm GPU, hoặc rút ngắn mỗi câu trả lời, hoặc cache bớt :: Phần lớn 14 giây đó là đứng xếp hàng, không phải tính toán.
- [ ] Tăng thời gian chờ tối đa ở phía khách :: Con số p95 vẫn vậy, chỉ là khách phải chịu đựng lâu hơn.
:::
