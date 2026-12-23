---
title: Hỏng hóc, thử lại và cầu dao
phase: 9
order: 6
summary: Phân loại lỗi, chờ có tính toán, ngắt mạch khi bên kia sập, và hoàn tác khi hỏng giữa chừng.
pattern: thử lại thứ tạm thời, dừng ngay thứ vĩnh viễn, hoàn tác thứ đã lỡ làm
needs: [trang-thai, goi-llm]
mainTask: cau-dao
lab:
  id: loi-thu-lai
  title: Cầu dao tự ngắt
  text: Dịch vụ sập một lúc rồi sống lại. Xem cầu dao đỡ được bao nhiêu lần gọi vô ích.
sources:
  - "AWS Builders Library, Timeouts, retries and backoff with jitter | https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ | Vì sao thử lại có thể làm mọi thứ tệ hơn"
  - "Circuit Breaker | https://martinfowler.com/bliki/CircuitBreaker.html | Mẫu thiết kế cầu dao"
---

# 1. Gọi điện không ai bắt máy
> Gọi lại ngay 20 lần liên tiếp? Hay chờ 10 phút? Hay thôi, nhắn tin?

:::hoi doan-1 tay
API trả về lỗi 400 "thiếu trường email". Thử lại 5 lần thì sao?
- [ ] Lần thứ năm có thể được, vì máy chủ lúc đó đã bớt bận hơn :: Request vẫn thiếu trường email.
- [x] Năm lần cùng một lỗi, phí thời gian và tiền :: Lỗi **của mình** thì sửa request. Chỉ thử lại lỗi **tạm thời** của bên kia: 429, 5xx, quá giờ.
- [ ] Máy chủ tự điền giúp :: Không bao giờ.
:::

:::hoi nhac-1 tay
Nhắc bài Gọi LLM. Vì sao thời gian chờ giữa các lần thử phải có phần **ngẫu nhiên**?
- [x] Để 1 000 máy cùng bị lỗi không cùng quay lại đúng một giây :: Quay lại cùng lúc thì đánh sập máy chủ vừa mới sống lại.
- [ ] Để kẻ xấu khó đoán được lúc nào máy của mình gọi lại máy chủ :: Không phải mục đích.
- [ ] Để chờ ít hơn :: Trung bình có thể ít hơn, nhưng không phải lý do chính.
:::

# 2. Cầu dao điện trong nhà
> Chập điện thì cầu dao nhảy. Không ai đứng bật tắt liên tục cho tới khi cháy nhà.

Cầu dao có ba trạng thái:

- **Đóng**: điện chạy bình thường.
- **Ngắt**: hỏng liên tiếp vài lần thì ngắt. Mọi yêu cầu bị từ chối **ngay lập tức**, không cần chờ quá giờ.
- **Thử**: sau một lúc, cho **một** yêu cầu đi qua. Được thì đóng lại, hỏng thì ngắt tiếp.

Lợi cả hai bên: bạn không phải chờ 30 giây cho mỗi yêu cầu chắc chắn hỏng, bên kia có khoảng lặng để đứng dậy.

# 3. Bốn lớp phòng thủ
> Từ trong ra ngoài.

## Phân loại lỗi trước khi thử lại

| Lỗi | Ví dụ | Thử lại? |
|---|---|---|
| **Tạm thời** | 429 quá nhanh, 503 quá tải, mạng chập chờn | Có, chờ rồi thử |
| **Do mình** | 400 sai tham số, 401 sai khóa | Không, thử nghìn lần vẫn vậy |
| **Không rõ** | Quá giờ mà chưa nhận trả lời | Cẩn thận: có thể bên kia **đã làm rồi** |

Dòng cuối là chỗ nguy hiểm. "Chuyển 500 nghìn", quá giờ, gửi lại, thành 1 triệu. Chỉ được thử lại khi việc đó **idempotent** (*làm nhiều lần cũng như một lần*), hoặc có kèm khóa chống trùng để bên kia nhận ra.

## Tính tay chờ gấp đôi

Chờ 1, 2, 4, 8 giây: bốn lần thử lại mất 15 giây. Vì sao cộng thêm phần ngẫu nhiên? Một nghìn máy khách cùng hỏng lúc 10:00:00 thì cùng thử lại lúc 10:00:01, rồi 10:00:03. Máy chủ vừa đứng dậy lại bị đạp ngã. Rải ngẫu nhiên thì tải dàn đều ra.


**1. Giới hạn thời gian** cho mọi lời gọi ra ngoài. Không có nó thì một kết nối treo làm agent đứng hình mãi mãi.

**2. Thử lại có chọn lọc.** Chỉ lỗi tạm thời, chờ gấp đôi mỗi lần cộng phần ngẫu nhiên, và có **ngân sách thử lại chung**: khi hơn 10% lưu lượng là thử lại thì ngừng thử. Để ý phép nhân: ba tầng, mỗi tầng thử 3 lần là

$$
3 \times 3 \times 3 = 27
$$

lần gọi xuống tầng cuối. Chỉ nên thử lại ở **một** tầng.

**3. Cầu dao** cho từng dịch vụ.

**4. Hoàn tác.** Đặt vé máy bay được, đặt khách sạn hỏng. Không có nút Undo chung, nên mỗi bước đi kèm một **bước bù**: hủy vé. Hỏng ở đâu thì chạy các bước bù theo thứ tự **ngược lại**. Cách này gọi là *saga*.

**Riêng với agent**, còn một lựa chọn nữa: đưa lỗi cho model đọc. Lỗi "ngày phải sau hôm nay" thì nó tự sửa được. Lỗi "máy chủ quá tải" thì không, đừng tốn một lượt gọi model cho nó.

:::hoi vi-sao tay
Hàm `dat_khach_san` quá giờ. Đã đặt được hay chưa?
- [ ] Chưa đặt được, vì hàm đã báo lỗi quá giờ, nên cứ gọi lại thêm lần nữa là an toàn thôi :: Quá giờ chỉ nói là **bạn** không nhận được câu trả lời.
- [ ] Rồi :: Cũng không chắc.
- [x] Không biết. Phải hỏi lại bằng khóa chống trùng, hoặc tra trạng thái đặt phòng :: Đây là lỗi khó nhất. Thử lại mà không có khóa thì có thể thành hai phòng.
:::

# 4. Cầu dao hoạt động
> 1 là gọi được, 0 là bên kia đang sập.

:::thuat khoa=cau-dao
## Ba trạng thái
goi: chay(ben_kia, nguong, nghi)
nhap: ben_kia = [1, 0, 0, 0, 0, 0, 0, 1, 1, 1] :: Tình trạng bên kia ở từng giây
nhap: nguong = 2 :: Hỏng liên tiếp mấy lần thì ngắt
nhap: nghi = 3 :: Ngắt trong bao nhiêu giây
mau: Lỗi lặt vặt, không nên ngắt | ben_kia=[1, 0, 1, 1, 0, 1, 1, 0, 1, 1]
mau: Quá nhạy | nguong=1 | ben_kia=[1, 0, 1, 1, 1, 1, 0, 1, 1, 1]
mau: Sập luôn | ben_kia=[1, 0, 0, 0, 0, 0, 0, 0, 0, 0]
kiem: 1 <= len(ben_kia) <= 16 and all(x in (0, 1) for x in ben_kia) and 1 <= nguong <= 5 and 1 <= nghi <= 8 :: Tới 16 giây, chỉ gồm 0 và 1.
ve: hang ben_kia | sang=[t] if t is not None else [] | ten=Bên kia: 1 sống, 0 sập
ve: hang kq | sang=[len(kq) - 1] if kq else [] | ten=Kết quả từng yêu cầu
ve: tu {"cầu dao": tt, "hỏng liên tiếp": hong, "chờ vô ích": cho} | sang=["cầu dao"] | ten=Trạng thái
---
#%%
def chay(ben_kia, nguong, nghi):
    tt, hong, mo_luc, kq, cho, t = "đóng", 0, 0, [], 0, None
    for t, song in enumerate(ben_kia):  #= Có một yêu cầu
        if tt == "ngắt" and t - mo_luc >= nghi:
            tt = "thử"  #= Nghỉ đủ rồi, cho một yêu cầu đi thử  #: Đã ngắt {nghi} giây. Thử một lần xem sao.
        if tt == "ngắt":  #= Đang ngắt?  #: || Từ chối ngay, không gọi. {'Tiết kiệm một lần chờ quá giờ.' if not song else 'Bên kia đã sống lại rồi, nhưng cầu dao chưa biết.'} || Cho đi qua.
            kq.append("chặn")
            continue
        if song:
            tt, hong = "đóng", 0
            kq.append("ok")  #= Gọi được, đóng cầu dao  #: Giây {t}: thành công. Bộ đếm về 0.
            continue
        hong += 1
        cho += 1
        kq.append("lỗi")  #= Gọi hỏng, phải chờ tới lúc quá giờ  #: Giây {t}: hỏng, {hong} lần liên tiếp.
        if tt == "thử" or hong >= nguong:
            tt, mo_luc = "ngắt", t  #= Ngắt cầu dao  #: {'Thử mà vẫn hỏng, ngắt tiếp.' if hong > nguong else f'Đủ {nguong} lần, ngắt.'} Nghỉ tới giây {t + nghi}.
    t = None
    return kq  #: Bên kia sập {ben_kia.count(0)} giây, chỉ phải chờ vô ích {cho} lần.
:::

# 5. Tự code: cầu dao
> Bọc quanh bất kỳ hàm nào gọi ra ngoài.

:::code cau-dao
:::

# 6. Trong AI: thử lại giết chết máy chủ như thế nào
> Máy chủ chịu 100 yêu cầu mỗi giây. Có một cú vấp 5 giây.

:::chay bao_thu_lai.py
import random
from collections import Counter
r = random.Random(0)
def mo_phong(kieu, giay=60, moi=90, suc=100):  #: Mỗi giây 90 yêu cầu mới, máy chủ chịu được 100.
    lich = {t: [0] * moi for t in range(giay * 3)}  #: Mỗi giây có những yêu cầu nào tới. Con số là đã thử mấy lần.
    xong, tai = Counter(), []
    for t in range(giay):
        den = lich[t]
        r.shuffle(den)
        if 10 <= t < 15:  #: Cú vấp: 5 giây không phục vụ được ai.
            duoc = 0
        elif len(den) <= suc * 1.5:
            duoc = suc
        else:  #: Quá tải nặng thì máy chủ còn làm được **ít hơn** bình thường.
            duoc = suc // 3
        tai.append(len(den))
        xong[t] = min(duoc, len(den))
        for lan in den[duoc:]:  #: Những yêu cầu không được phục vụ.
            if kieu == "không thử lại" or lan >= 6:
                continue
            if kieu == "thử lại ngay":
                cho = 1
            elif kieu == "chờ gấp đôi, ngẫu nhiên":
                cho = r.uniform(0, 2 ** (lan + 1))
            else:
                if r.random() > 0.1:  #: Ngân sách chung: chỉ 10% số yêu cầu hỏng được thử lại.
                    continue
                cho = r.uniform(1, 8)
            lich[t + max(1, round(cho))].append(lan + 1)
    return tai, sum(xong.values()) / (giay * moi)
for k in ("không thử lại", "thử lại ngay", "chờ gấp đôi, ngẫu nhiên", "có ngân sách 10%"):
    tai, p = mo_phong(k)
    ve = "".join(" ▁▂▃▄▅▆▇█"[min(8, v // 60)] for v in tai)  #: Mỗi cột là một giây, cột càng cao tải càng nặng.
    print(f"{k:26} phục vụ được {p:4.0%}   tải: {ve}")
:::

Cú vấp 5 giây thành sự cố kéo dài vì tải do thử lại giữ máy chủ quỳ mãi không dậy được. Để ý dòng thứ ba: máy chủ vốn đã chạy gần hết sức thì chờ gấp đôi có phần ngẫu nhiên cũng chỉ **dời** cơn bão ra xa. Phải có ngân sách chung mới chặn được.

# 7. Lỗi hay gặp
> Thứ định cứu lại thành thứ gây hại.

:::hoi loi-1 tay
SDK tự thử lại 2 lần, code của bạn thử lại 3 lần, hàng đợi chạy lại việc 3 lần. Một yêu cầu hỏng gọi model tối đa mấy lần?
- [ ] 8 :: Đó là phép cộng.
- [x] 36 :: (2 + 1) × (3 + 1) × 3. Biết SDK mình dùng có tự thử lại không, và chỉ giữ một tầng.
- [ ] 3 :: Các tầng nhân với nhau.
:::

:::hoi loi-2
Bắt lỗi quá rộng. In ra gì?
```
def goi():
    return {"a": 1}["b"]
for lan in range(3):
    try:
        goi(); break
    except Exception:
        print("mạng lỗi", end=" ")
```
- [x] mạng lỗi mạng lỗi mạng lỗi :: Đây là lỗi KeyError trong code của bạn, nhưng thông báo đổ cho mạng. Chỉ bắt đúng loại lỗi bạn biết cách xử lý.
- [ ] Báo lỗi KeyError :: Đã bị `except Exception` bắt.
- [ ] Không in gì :: `goi` luôn hỏng.
:::

# 8. Bài tập
> Bài cuối là hoàn tác khi hỏng giữa chừng.

:::baitap phan-loai-loi ngan-sach-thu-lai saga
:::

# 9. Kiểm tra
> Nhớ cầu dao điện.

:::giaithich giai-thich
Một hàm mà agent gọi thỉnh thoảng hỏng. Bạn quyết định thế nào: thử lại, đưa lỗi cho model, dừng, hay hoàn tác?
- Lỗi tạm thời như quá tải thì thử lại, chờ lâu dần có phần ngẫu nhiên, có giới hạn chung.
- Lỗi do đối số sai thì đưa cho model đọc để tự sửa, không thử lại y nguyên.
- Hỏng liên tiếp thì cầu dao ngắt để không chờ vô ích và cho bên kia hồi phục.
- Đã lỡ làm vài bước có hậu quả thì chạy các bước bù theo thứ tự ngược.
:::

:::hoi kt-1 tay
Quy trình: trừ tiền, giữ vé, gửi vé. Hỏng ở "gửi vé". Các bước bù chạy theo thứ tự nào?
- [x] Bỏ giữ vé, rồi hoàn tiền :: Ngược với lúc làm, và chỉ bù những bước đã xong.
- [ ] Hoàn tiền, rồi bỏ giữ vé :: Thứ tự xuôi có thể để lộ trạng thái kỳ quặc: đã hoàn tiền mà vẫn giữ vé.
- [ ] Thu hồi vé, bỏ giữ vé, hoàn tiền :: Bước gửi vé chưa xong nên không có gì để thu hồi. Nếu không chắc thì bước bù phải chịu được chuyện đó.
:::
