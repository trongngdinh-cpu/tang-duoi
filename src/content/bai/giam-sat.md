---
title: Canh hệ thống khi đã ra đời thật
phase: 11
order: 9
summary: Test xanh hết, ba tuần sau chất lượng tụt mà không ai sửa gì. Người dùng đổi, dữ liệu đổi, nhà cung cấp đổi. Phải có người canh.
pattern: so hôm nay với bình thường, chấm mẫu nhỏ, thả từ từ
needs: [red-team, quan-sat]
mainTask: psi
lab:
  id: giam-sat
  title: Thả bản mới từ từ
  text: Bản mới nhận 1% khách, rồi 5%, 25%, 100%. Có chuyện thì lùi ngay.
sources:
  - "Google SRE Workbook, Alerting on SLOs | https://sre.google/workbook/alerting-on-slos/ | Cảnh báo theo tốc độ đốt ngân sách lỗi"
  - "Google SRE Workbook, Canarying Releases | https://sre.google/workbook/canarying-releases/ | Thả từng phần nhỏ và so với nhóm đối chứng"
---

# 1. Chim hoàng yến trong mỏ than
> Thợ mỏ mang theo một con chim. Khí độc làm chim gục trước, người còn kịp chạy.

:::hoi doan-1 tay
Chatbot tuyển sinh chạy tốt cả năm. Tháng 7, tỉ lệ trả lời hữu ích tụt từ 85% xuống 60%. Không ai sửa code. Vì sao?
- [ ] Máy chủ chạy cả năm không khởi động lại nên chậm dần, câu trả lời bị cắt giữa chừng :: Máy hỏng thì lỗi 500, không phải trả lời kém.
- [x] Mùa tuyển sinh: phụ huynh vào hỏi "điểm chuẩn", "học bổng", kho tài liệu thì toàn quy chế cho sinh viên :: Gọi là trôi dữ liệu (*data drift*): hệ thống vẫn vậy, thế giới đổi.
- [ ] Model tự quên :: Tham số không tự đổi. Nhưng nhà cung cấp có thể đổi model sau lưng bạn.
:::

:::hoi nhac-1 tay
Nhắc bài Quan sát. Mỗi lượt gọi LLM ghi lại gì?
- [x] Prompt, câu trả lời, model, token, thời gian, và mã nối các bước của cùng một lượt :: Không có nó thì hôm nay không có gì để canh.
- [ ] Chỉ ghi khi có lỗi, vì ghi hết mọi lượt thì vừa tốn chỗ vừa khó tìm :: Chất lượng tụt thì không có lỗi nào để ghi.
- [ ] Chỉ câu trả lời :: Thiếu prompt thì không tái hiện được.
:::

# 2. Đo nhiệt độ hằng ngày
> 37,2 độ là sốt hay không? Phải biết bình thường của người đó là bao nhiêu.

Canh hệ thống là so **hôm nay** với **bình thường**. Bình thường không phải một con số mà là một **khoảng**, và thay đổi theo giờ, theo thứ trong tuần. Báo động khi vượt khỏi khoảng đó đủ lâu, không phải mỗi lần nhích.

# 3. Bốn lớp canh
> Từ rẻ và nhanh tới đắt và chậm.

## Vì sao điểm lúc thử chưa đủ

Lúc thử, bot đạt 91%. Ba tháng sau khách bắt đầu hỏi về học kỳ hè, một chủ đề không có trong tài liệu lẫn bộ vàng. Không có dòng lỗi nào, máy chủ xanh hết, mà khách thì nhận toàn câu trả lời vô ích.

**Trôi** (*drift*) là khi đầu vào ngày hôm nay khác với đầu vào lúc bạn thử. Có hai loại: khách hỏi chuyện khác, hoặc cùng câu hỏi mà đáp án đúng đã đổi (học phí tăng).

## Tính tay PSI

Ba chủ đề, tháng trước và hôm nay:

| | Trước $e$ | Nay $a$ | $(a - e)\ln(a/e)$ |
|---|---|---|---|
| Học phí | 0,5 | 0,3 | $-0{,}2 \times -0{,}51 = 0{,}102$ |
| Lịch thi | 0,4 | 0,4 | 0 |
| Học kỳ hè | 0,1 | 0,3 | $0{,}2 \times 1{,}10 = 0{,}220$ |

PSI = 0,322, trên 0,25: đầu vào đã đổi hẳn. Mỗi dòng đều ra số dương, vì tăng hay giảm đều là lạ. Dòng góp nhiều nhất cho biết chuyện gì đang xảy ra: học kỳ hè.


**1. Số liệu máy.** Lỗi, độ trễ, tiền. Biết sau vài giây.

**2. Dấu hiệu gián tiếp.** Người dùng hỏi lại cùng một ý, bấm không thích, đòi gặp người, câu trả lời "không có trong tài liệu" tăng. Miễn phí, biết sau vài phút.

**3. Chấm mẫu.** Lấy 1% cuộc trò chuyện cho LLM giám khảo chấm. Lấy **nhiều hơn** ở chỗ đáng ngờ. Biết sau vài giờ.

**4. Người đọc.** Mỗi tuần 50 cuộc. Chậm nhất, và là lớp duy nhất tìm ra loại lỗi **chưa ai đặt tên**.

**Đo trôi bằng PSI.** Chia đầu vào thành các ngăn (độ dài, chủ đề), so tỉ lệ từng ngăn hồi trước $e_i$ với hôm nay $a_i$:

$$
\text{PSI} = \sum_i (a_i - e_i)\ln\frac{a_i}{e_i}
$$

Kinh nghiệm hay dùng: dưới 0,1 là yên, 0,1 tới 0,25 nên xem, trên 0,25 là đã đổi hẳn.

**Thả từ từ (*canary*).** Bản mới nhận 1% khách, chạy **song song cùng lúc** với bản cũ. So hai bên. Ổn thì tăng 5%, 25%, 100%. Tệ thì lùi, chỉ 1% khách bị ảnh hưởng. Một khách phải luôn gặp cùng một bản: chia theo `hash(mã khách)`, không tung đồng xu mỗi lượt.

**Báo động theo ngân sách lỗi.** Hứa 99% lượt ổn trong 30 ngày thì được hỏng 1%. Đang đốt nhanh gấp 14 lần thì hết ngân sách trong hai ngày: gọi dậy ngay. Đốt gấp 1,2 lần: sáng mai xem.

:::hoi vi-sao tay
So bản mới tuần này với bản cũ tuần trước có được không?
- [ ] Được, cùng một hệ thống và cùng một loại khách :: Tuần này có thể là tuần thi, khách khác hẳn.
- [x] Không nên: phải chạy cùng lúc trên khách chia ngẫu nhiên :: Có thế thì khác biệt duy nhất mới là phiên bản.
- [ ] Được nếu đủ nhiều khách :: Nhiều tới đâu cũng vẫn là hai tuần khác nhau.
:::

# 4. Thả từng nấc
> Đổi tỉ lệ hỏng của bản mới để xem bao nhiêu khách bị ảnh hưởng trước khi lùi.

:::thuat
## Canary bốn nấc
goi: tha(hong_moi)
nhap: hong_moi = 0.12 :: Bản mới hỏng
mau: Bản mới tốt | hong_moi=0.04
mau: Bản mới hỏng nặng | hong_moi=0.6
kiem: 0 <= hong_moi <= 1 :: Từ 0 tới 1.
ve: hang NAC | sang=[i] if i is not None else [] | ten=Phần trăm khách nhận bản mới
ve: bang nk | cot=["nấc", "khách bản mới", "hỏng", "tỉ lệ", "cận dưới", "quyết định"] | o=(len(nk) - 1, 5) if nk else None | ten=Nhật ký thả
ve: tu {"khách gặp bản hỏng": hai, "bản đang chạy": ban} | ten=Hậu quả
---
NAC = [1, 5, 25, 100]
MOI_NAC = 4000
CU = 0.05
#%%
def tha(hong_moi):
    nk, hai, ban, i = [], 0, "cũ 100%", None
    for i, pt in enumerate(NAC):
        n = MOI_NAC * pt // 100
        h = round(n * hong_moi)
        hai += h
        ban = f"mới {pt}%"  #= Mở cho thêm khách  #: {pt}% khách, tức {n} người trong một giờ, nhận bản mới.
        p = h / n
        duoi = max(0, p - 1.64 * (p * (1 - p) / n) ** 0.5)
        nk.append([f"{pt}%", n, h, f"{p:.1%}", f"{duoi:.1%}", "?"])  #= Đo sau một giờ  #: Hỏng {h}/{n}. Kể cả tính may rủi thì tỉ lệ hỏng ít nhất là {duoi:.1%}, bản cũ là 5%.
        if duoi > CU:
            nk[-1][5] = "LÙI"
            ban = "cũ 100%"
            return hai  #= Chắc chắn tệ hơn: lùi  #: Lùi ở nấc {pt}%. Chỉ {hai} khách gặp lỗi, thay vì {round(MOI_NAC * hong_moi)} mỗi giờ nếu thả hết ngay.
        nk[-1][5] = "tiếp"  #= Chưa thấy tệ hơn  #: Đi nấc tiếp theo.
    i = None
    return hai  #: Thả xong. {'Chưa bắt được vì chênh quá nhỏ.' if hong_moi > CU else 'Bản mới thay bản cũ.'}
:::

# 5. Tự code: máy dò trôi
> PSI cho cả số lẫn nhãn, và chỉ ra ngăn nào gây ra.

:::code psi
:::

# 6. Trong AI: ai báo trước
> 60 ngày chạy. Từ ngày 31, khách bắt đầu hỏi chủ đề mới. Lớp canh nào thấy sớm nhất?

:::chay ai_bao_truoc.py
import math
import random
r = random.Random(0)
CD = ["học phí", "lịch thi", "ký túc xá", "điểm chuẩn"]
DUNG = {"học phí": 0.92, "lịch thi": 0.9, "ký túc xá": 0.88, "điểm chuẩn": 0.35}  #: Bot trả lời rất kém về điểm chuẩn, vì chưa ai nạp tài liệu đó.
def ngay(d):  #: 800 câu hỏi của ngày thứ `d`. Từ ngày 31, phần hỏi về điểm chuẩn tăng dần.
    m = min(0.4, max(0, (d - 30) * 0.02))
    w = [0.4 * (1 - m), 0.35 * (1 - m), 0.25 * (1 - m), m + 0.005]
    return [r.choices(CD, w)[0] for _ in range(800)]
def psi(a, b):
    tong = 0
    for c in CD:
        x = (a.count(c) + 0.5) / (len(a) + 2)  #: Cộng 0.5 để không bao giờ lấy log của 0.
        y = (b.count(c) + 0.5) / (len(b) + 2)
        tong += (x - y) * math.log(x / y)
    return tong
def lech(ds, dau):  #: Trung bình 7 ngày gần nhất có lệch hẳn khỏi 21 ngày đầu không. `dau` là chiều đáng lo.
    if len(ds) <= 21:
        return False
    dau_ky = ds[:21]
    tb = sum(dau_ky) / 21
    s = math.sqrt(sum((x - tb) ** 2 for x in dau_ky) / 20) / math.sqrt(7)
    return dau * (sum(ds[-7:]) / 7 - tb) > 3 * s
goc = [c for d in range(1, 15) for c in ngay(d)]  #: Hai tuần đầu làm mốc "bình thường".
bao = {"PSI trên 0,1": None, "chấm mẫu 5%, tụt dưới khoảng thường": None, "khách bấm không thích (3% chịu bấm)": None, "lỗi máy chủ": None}
cham, bam, that = [], [], []
for d in range(1, 61):
    h = ngay(d)
    ok = [r.random() < DUNG[c] for c in h]
    that.append(sum(ok) / len(ok))  #: Chất lượng thật, ngoài đời không ai thấy con số này.
    cham.append(sum(r.sample(ok, 40)) / 40)  #: Chấm mẫu 40 câu mỗi ngày.
    bam.append(sum(not x and r.random() < 0.03 for x in ok))  #: Gặp câu dở, chỉ 3% khách chịu bấm nút.
    keu = (psi(h, goc) > 0.1, lech(cham, -1), lech(bam, 1), False)  #: Lỗi máy chủ thì không bao giờ kêu: về mặt kỹ thuật mọi thứ đều chạy.
    for ten, k in zip(bao, keu):
        if k and bao[ten] is None:
            bao[ten] = d
print(f"chất lượng thật: ngày 1-30 {sum(that[:30]) / 30:.0%}, ngày 40 {that[39]:.0%}, ngày 60 {that[59]:.0%}\n")
for ten, d in bao.items():
    print(f"{ten:40} " + (f"ngày {d}, lúc đó chất lượng còn {that[d - 1]:.0%}" if d else "không bao giờ"))
:::

Nhìn **đầu vào** thấy trước cả khi chất lượng tụt rõ, vì không cần chờ ai chấm. Còn bảng lỗi máy chủ thì xanh suốt 60 ngày.

# 7. Lỗi hay gặp
> Báo động kêu cả ngày thì không ai nghe.

:::hoi loi-1 tay
Kênh cảnh báo có 200 tin mỗi ngày, 198 tin là vô hại. Hôm có chuyện thật, không ai để ý. Sửa gì?
- [ ] Họp cả nhóm, yêu cầu mọi người đọc kỹ từng tin, và phân công mỗi ngày một người ngồi xem hết 200 tin đó :: Không ai đọc kỹ 200 tin mỗi ngày.
- [x] Chỉ gọi người khi **phải làm gì đó ngay**; gộp tin trùng, đòi vượt ngưỡng đủ lâu, còn lại đưa vào báo cáo sáng :: Mỗi cảnh báo phải kèm việc cần làm. Không có việc gì để làm thì xóa cảnh báo.
- [ ] Tắt hết cảnh báo :: Rồi khách báo cho bạn.
:::

:::hoi loi-2
Chia khách vào canary. In ra gì?
```
import random
random.seed(1)
ban = lambda khach: "mới" if random.random() < 0.5 else "cũ"
print(len({ban("Lan") for _ in range(20)}))
```
- [x] 2 :: Cùng một khách lúc gặp bản mới lúc gặp bản cũ. Câu trả lời đổi giọng giữa chừng, và không so được hai nhóm. Dùng hash của mã khách.
- [ ] 1 :: Không có gì giữ Lan ở một bản.
- [ ] 20 :: Chỉ có hai bản.
:::

# 8. Bài tập
> Bài cuối là cách báo động mà các đội vận hành lớn dùng.

:::baitap chia-canary chon-de-cham dot-ngan-sach
:::

# 9. Kiểm tra
> Nhớ con chim trong mỏ.

:::giaithich giai-thich
Hệ thống AI của bạn đã qua mọi test và vừa lên mạng. Từ mai bạn canh nó thế nào?
- Thả từ từ: một phần nhỏ khách trước, chạy song song với bản cũ, tệ hơn thì lùi.
- Canh nhiều lớp: số liệu máy, dấu hiệu gián tiếp từ người dùng, chấm mẫu, người đọc hằng tuần.
- Theo dõi đầu vào có trôi khỏi bình thường không, vì chất lượng tụt mà không có lỗi nào.
- Báo động theo tốc độ đốt ngân sách lỗi, mỗi cảnh báo có việc phải làm, và mỗi lỗi thật thành một ca trong bộ vàng.
:::

:::hoi kt-1 tay
PSI của độ dài câu hỏi vọt lên 0,4. Chất lượng chấm mẫu vẫn như cũ. Làm gì?
- [ ] Bỏ qua, chất lượng vẫn tốt thì không có gì phải xem :: Có thể sắp tụt, hoặc bộ chấm không nhìn ra.
- [x] Đi đọc vài chục câu ở ngăn tăng mạnh nhất :: Có thể là một nhóm khách mới, một con bot, hoặc giao diện vừa đổi. Trôi là lời nhắc đi xem, chưa phải là lỗi.
- [ ] Lùi phiên bản ngay :: Đầu vào đổi do khách, lùi code không giúp gì.
:::
