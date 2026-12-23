---
title: Hệ phân tán
phase: 2
order: 8
summary: Khi một máy không đủ và mạng hay hỏng. Thử lại an toàn, chia tải, và phải chọn giữa đúng với luôn trả lời.
pattern: khóa chống trùng, vòng băm, thử lại có chờ
needs: [mang-http, dong-thoi]
mainTask: khoa-chong-trung
lab:
  id: he-phan-tan
  title: Vòng băm
  text: Thêm bớt máy chủ, đếm bao nhiêu dữ liệu phải chuyển nhà.
books:
  - "Designing Data-Intensive Applications | Martin Kleppmann, Chris Riccomini | Các chương về replication và về sự cố của hệ phân tán | Cuốn hay nhất về chủ đề này. Đọc sau khi đã làm vài app có database. | https://dataintensive.net/"
videos:
  - "cQP8WApzIQQ | Lecture 1: Introduction | MIT 6.824: Distributed Systems | Khó. Xem nửa đầu, để dành phần MapReduce | Bài mở đầu của môn hệ phân tán ở MIT. | Vì sao thêm máy lại làm hệ thống dễ hỏng hơn?"
sources:
  - "AWS Builders Library, Timeouts, retries and backoff with jitter | https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ | Vì sao phải chờ lâu dần và thêm phần ngẫu nhiên"
  - "Stripe, Idempotent requests | https://docs.stripe.com/api/idempotent_requests | Khóa chống trùng trong một API trả tiền thật"
---

# 1. Bấm nút trả tiền hai lần
> Bạn bấm Trả tiền. Màn hình xoay rồi báo mất mạng.

:::hoi doan-1 tay
Bạn có biết tiền đã bị trừ hay chưa?
- [ ] Chưa, vì báo lỗi :: Có thể yêu cầu đã tới server và chạy xong, chỉ có câu trả lời bị mất trên đường về.
- [x] Không thể biết :: Đây là sự thật khó chịu nhất của hệ phân tán: **không nhận được trả lời** không có nghĩa là **không xảy ra**.
- [ ] Rồi, vì đã bấm nút :: Yêu cầu có thể đã mất trên đường đi.
:::

:::hoi nhac-1 tay
Nhắc bài Mạng. Vì sao mọi lời gọi mạng đều phải có `timeout`?
- [x] Vì server có thể im lặng mãi mãi :: Nhưng hết giờ rồi thì làm gì tiếp? Bài này trả lời.
- [ ] Để chương trình chạy nhanh hơn :: Nó không làm server trả lời nhanh hơn.
- [ ] Vì HTTP bắt buộc :: Không bắt buộc, đó là trách nhiệm của bạn.
:::

# 2. Nhóm làm bài tập chung, nhắn qua tin nhắn
> Có người hết pin, có tin tới trễ, hai người cùng sửa một slide.

Một máy thì hoặc chạy hoặc hỏng. Nhiều máy thì **hỏng một phần** là trạng thái thường ngày: máy này sống, máy kia chết, máy nọ sống mà mạng tới nó thì đứt. Và bạn không phân biệt được máy chết với máy chậm.

Vậy sao không dùng một máy thật khỏe? Vì ba lý do: một máy có giới hạn, một máy hỏng là hết, và người dùng ở xa thì chậm.

# 3. Ba công cụ cơ bản
> Mỗi cái giải quyết đúng một chuyện.

## Bốn điều hay tưởng nhầm

Người mới viết hệ nhiều máy thường ngầm tin những điều này, và cả bốn đều sai:

1. **Mạng luôn chạy.** Thật ra gói tin mất, dây đứt, máy chủ khởi động lại mỗi ngày.
2. **Gọi hàm từ xa như gọi hàm thường.** Gọi hàm trong máy mất vài chục ns. Gọi qua mạng mất vài ms, chậm hơn trăm nghìn lần, và có thể **không bao giờ** trả lời.
3. **Không trả lời nghĩa là chưa làm.** Có thể nó đã làm xong rồi mới mất mạng. Đây là gốc của chuyện trừ tiền hai lần.
4. **Đồng hồ các máy giống nhau.** Chúng lệch vài ms tới vài giây, nên không so giờ hai máy để biết việc nào trước.

Vì điều 3, mỗi lời gọi qua mạng có **ba** kết quả, không phải hai: thành công, thất bại, và **không biết**. Code tốt phải trả lời được câu: khi không biết thì làm gì?


**Thử lại, chờ lâu dần, có phần ngẫu nhiên.** Lần 1 chờ 1 giây, rồi 2, rồi 4. Thêm phần ngẫu nhiên để cả nghìn máy không cùng thử lại một lúc rồi đánh sập server vừa sống dậy.

**Khóa chống trùng** (idempotency key). Mỗi lần bấm nút sinh một mã duy nhất, thử lại vẫn gửi đúng mã đó. Server thấy mã cũ thì trả lại kết quả cũ, không làm lần nữa. Thao tác làm nhiều lần cũng như một lần gọi là **idempotent**.

**Chép dữ liệu ra nhiều máy** (replication). Một máy hỏng còn máy khác. Đổi lại, các bản sao có lúc khác nhau.

Từ đó sinh ra lựa chọn nổi tiếng, **CAP**: khi mạng giữa các máy bị đứt, hệ thống phải chọn một:

- *Đúng*: từ chối trả lời, vì có thể đang cũ. Ngân hàng chọn thế.
- *Luôn trả lời*: cho dữ liệu có thể đã cũ. Số lượt thích chọn thế.

:::hoi vi-sao tay
Thao tác nào **tự nó** đã idempotent, thử lại thoải mái?
- [ ] "Cộng thêm 100 vào tài khoản" :: Làm hai lần thì cộng 200.
- [x] "Đặt tên thành An" :: Làm mười lần vẫn là An. Viết lại thao tác về dạng "đặt thành" là một mẹo hay.
- [ ] "Gửi một email" :: Người nhận sẽ thấy hai email.
:::

# 4. Chia dữ liệu cho nhiều máy
> Key nào nằm ở máy nào? Và khi thêm một máy thì sao?

## Thế nào là nhất quán

Chép dữ liệu ra ba máy thì khi ghi, phải chờ mấy máy xác nhận mới báo "xong"?

- **Chờ cả ba**: đọc ở đâu cũng đúng, nhưng một máy chết là không ghi được nữa.
- **Chờ một**: nhanh, nhưng máy đó chết ngay sau khi báo xong thì mất dữ liệu.
- **Chờ quá bán** (*quorum*): ghi vào 2 trên 3, đọc cũng hỏi 2 trên 3. Hai nhóm này chắc chắn có ít nhất một máy chung, nên luôn thấy bản mới nhất, mà chịu được một máy chết. Phần lớn database phân tán chọn cách này.


Cách đơn giản: `hash(key) % số_máy`. Nhưng đổi từ 4 thành 5 máy thì **gần như mọi key** đổi chỗ. Với cache, đó là mất sạch cache trong một giây.

**Vòng băm** (consistent hashing): đặt cả máy lẫn key lên một vòng tròn theo giá trị hash. Mỗi key thuộc về máy đầu tiên gặp khi đi theo chiều kim đồng hồ. Thêm một máy thì chỉ những key nằm ngay trước nó đổi chủ.

:::thuat
## Chia lấy dư
goi: chay(may, them)
nhap: may = 3 :: Số máy lúc đầu
nhap: them = 1 :: Thêm bao nhiêu máy
mau: Bớt một máy | them=-1
kiem: 1 <= may <= 6 and 1 <= may + them <= 8 :: Từ 1 tới 8 máy.
ve: tu nha | sang=[m for m in nha if k in nha[m]] | ten=Mỗi máy giữ các key nào
ve: hang doi | ten=Các key phải chuyển nhà
---
def chay(may, them):
    key, k = list(range(10, 34, 2)), None
    nha = {f"máy {m}": [k for k in key if k % may == m] for m in range(may)}  #: {len(key)} key chia cho {may} máy bằng phép chia lấy dư.
    doi, moi = [], may + them
    nha.update({f"máy {m}": [] for m in range(may, moi)})
    for k in key:
        if k % may != k % moi:  #: Key {k}: {k} % {may} = {k % may}, {k} % {moi} = {k % moi}. || Phải chuyển nhà. || Ở yên.
            nha[f"máy {k % may}"].remove(k)
            nha.setdefault(f"máy {k % moi}", []).append(k)
            doi.append(k)  #+ key phải chuyển
    return doi  #: {len(doi)} trên {len(key)} key phải chuyển nhà.
## Vòng băm
goi: chay(may, them)
nhap: may = 3 :: Số máy lúc đầu
nhap: them = 1 :: Thêm bao nhiêu máy
kiem: 1 <= may <= 6 and 1 <= them <= 2 :: Từ 1 tới 6 máy, thêm 1 hoặc 2.
ve: tu nha | sang=[m for m in nha if k in nha[m]] | ten=Mỗi máy giữ các key nào
ve: tu {m: v for m, v in cho.items()} | ten=Chỗ đứng của mỗi máy trên vòng 0 tới 99
ve: hang doi | ten=Các key phải chuyển nhà
---
def chu(cho, x):
    return min(cho, key=lambda m: (cho[m] - x) % 100)

def _noi(m):
    return (m * 37 + 11) % 100

def chay(may, them):
    key, k = list(range(10, 34, 2)), None
    cho = {f"máy {m}": _noi(m) for m in range(may)}
    nha = {m: [k for k in key if chu(cho, k * 53 % 100) == m] for m in cho}  #: {len(key)} key và {may} máy cùng nằm trên một vòng tròn. Key thuộc về máy đầu tiên gặp phía trước.
    doi, cu = [], dict(cho)
    for m in range(may, may + them):
        cho[f"máy {m}"] = _noi(m)
        nha[f"máy {m}"] = []  #: Đặt máy {m} vào vị trí {_noi(m)} trên vòng.
    for k in key:
        x = k * 53 % 100
        a, b = chu(cu, x), chu(cho, x)
        if a != b:  #: Key {k} nằm ở vị trí {x}, chủ cũ là {a}, chủ mới là {b}. || Phải chuyển. || Ở yên.
            nha[a].remove(k)
            nha[b].append(k)
            doi.append(k)  #+ key phải chuyển
    return doi  #: Chỉ {len(doi)} trên {len(key)} key phải chuyển nhà.
:::

Để ý ở vòng băm: key chỉ chuyển **sang máy mới**, không xáo trộn giữa các máy cũ. Hệ thật đặt mỗi máy ở hàng trăm vị trí trên vòng để chia đều hơn.

# 5. Tự code: khóa chống trùng
> Cẩn thận trường hợp lần đầu làm hỏng giữa chừng.

:::code khoa-chong-trung
:::

# 6. Trong AI: gọi LLM lỗi thì thử lại
> API của mọi nhà cung cấp đều có lúc trả về 429 hoặc 529.

:::chay thu_lai.py
import random

def goi_voi_thu_lai(goi, toi_da=5, goc=1.0, tran=20.0, ngau=random.Random(0)):  #: `goi` là hàm cần gọi. `goc` là thời gian chờ đầu tiên, `tran` là mức chờ tối đa.
    tong_cho = 0  #: Cộng dồn để biết đã chờ bao lâu.
    for lan in range(toi_da):  #: Giới hạn số lần. Không bao giờ thử vô hạn.
        try:
            return goi(), tong_cho  #: Được thì trả về luôn, thoát cả vòng lặp.
        except ConnectionError as e:  #: Chỉ bắt lỗi tạm thời.
            if lan == toi_da - 1:  #: Lần cuối vẫn hỏng thì **để lỗi đi lên**. `raise` không ghi gì là ném lại đúng lỗi đó.
                raise
            cho = ngau.uniform(0, min(tran, goc * 2 ** lan))  #: Lấy ngẫu nhiên từ 0 tới mức trần, và mức trần gấp đôi mỗi lần: 1, 2, 4, 8... Kiểu này gọi là *full jitter*.
            tong_cho += cho  #: Code thật thì có thêm `time.sleep(cho)` ở đây.
            print(f"lần {lan + 1} hỏng ({e}), chờ {cho:.2f} giây")

ket_qua = iter([ConnectionError("429"), ConnectionError("529"), "Xin chào"])  #: Kịch bản: hỏng, hỏng, rồi được.
def llm_gia():  #: LLM giả, mỗi lần gọi lấy ra món tiếp theo trong kịch bản.
    x = next(ket_qua)
    if isinstance(x, Exception):  #: Món đó là một lỗi thì ném ra.
        raise x
    return x

print(goi_voi_thu_lai(llm_gia))
:::

Chỉ thử lại lỗi **tạm thời**: quá tải, hết giờ, mất mạng. Lỗi 400 vì prompt sai thì thử một nghìn lần vẫn sai. Và nếu agent của bạn có công cụ gửi email, thử lại mà không có khóa chống trùng thì khách nhận hai email.

# 7. Lỗi hay gặp
> Thử lại sai cách còn tệ hơn không thử.

:::hoi loi-1 tay
Server quá tải. 10 000 máy khách đều thử lại ngay lập tức, mỗi máy 5 lần. Chuyện gì xảy ra?
- [ ] Cuối cùng mọi yêu cầu đều thành công :: Server đang quá tải, giờ nhận gấp năm lần.
- [x] Server nhận gấp 5 lần yêu cầu và không gượng dậy nổi :: Gọi là retry storm. Phải chờ lâu dần, có ngẫu nhiên, và ngừng hẳn khi hỏng quá nhiều lần liên tiếp (circuit breaker).
- [ ] Không ảnh hưởng gì :: Ảnh hưởng rất nặng.
:::

:::hoi loi-2 tay
Sắp xếp sự kiện từ nhiều máy theo giờ đồng hồ của từng máy. Rủi ro là gì?
- [ ] Giờ địa phương khác nhau, nhưng đổi hết về giờ UTC là thứ tự sẽ đúng hoàn toàn :: Dùng UTC là hết chuyện này, nhưng còn chuyện khác.
- [x] Đồng hồ các máy lệch nhau, sự kiện xảy ra trước có thể mang giờ muộn hơn :: Lệch vài mili giây tới vài giây là bình thường. Cần thứ tự chắc chắn thì dùng số đếm tăng dần, không dùng đồng hồ.
- [ ] Tốn bộ nhớ để lưu giờ :: Không đáng kể.
:::

# 8. Bài tập
> Bốn mảnh ghép có trong hầu hết hệ thống lớn.

:::baitap cho-lau-dan vong-bam ngat-mach
:::

# 9. Kiểm tra
> Bắt đầu từ chuyện bấm nút trả tiền.

:::giaithich giai-thich
Vì sao cần khóa chống trùng khi cho phép thử lại?
- Hết giờ mà không có trả lời thì không biết server đã làm hay chưa.
- Thử lại có thể làm thao tác xảy ra hai lần, như trừ tiền hai lần.
- Gửi kèm một mã duy nhất, giữ nguyên khi thử lại.
- Server thấy mã đã xử lý thì trả lại kết quả cũ thay vì làm lại.
:::

:::hoi kt-1 tay
Mạng giữa hai trung tâm dữ liệu bị đứt. Hệ thống đặt vé máy bay nên chọn gì?
- [ ] Cứ cho đặt ở cả hai nơi :: Một ghế có thể bán cho hai người.
- [x] Từ chối đặt ở phía không chắc chắn :: Thà báo lỗi còn hơn bán trùng. Trang **xem** lịch bay thì vẫn nên trả lời, dù dữ liệu cũ vài phút.
- [ ] Tắt cả hệ thống :: Không cần cực đoan vậy.
:::
