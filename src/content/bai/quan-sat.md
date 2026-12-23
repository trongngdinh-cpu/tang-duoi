---
title: Quan sát hệ thống đang chạy
phase: 8
order: 12
summary: "Khách nói \"hôm qua bot trả lời bậy\". Bạn mở cái gì ra xem? Trace, span và bộ đánh giá chạy đều đặn."
pattern: ghi đủ để dựng lại được mọi lần chạy
needs: [chi-phi-do-tre, context-manager]
mainTask: ghi-vet
lab:
  id: quan-sat
  title: Dựng cây span từ nhật ký phẳng
  text: Mỗi dòng log chỉ biết cha của mình. Ghép lại thành cây để thấy giây nào đi đâu.
sources:
  - "OpenTelemetry, Traces | https://opentelemetry.io/docs/concepts/signals/traces/ | Trace, span và cách truyền ngữ cảnh"
  - "Your AI Product Needs Evals | https://hamel.dev/blog/posts/evals/ | Vì sao phải đọc log và chấm điểm đều đặn"
---

# 1. Hộp đen máy bay
> Máy bay gặp sự cố. Người ta không hỏi "anh nghĩ vì sao", người ta tìm hộp đen.

:::hoi doan-1 tay
Khách báo: "Hôm qua khoảng 3 giờ, bot bảo tôi được hoàn tiền 100%". Bạn cần gì để điều tra?
- [ ] Chỉ cần chạy lại đúng câu hỏi đó hôm nay. Model giống nhau thì sẽ trả lời y như lần trước, từ đó thấy ngay lỗi :: Có thể ra câu trả lời khác, chẳng chứng minh được gì.
- [x] Toàn bộ lần chạy đó: prompt cuối cùng, các đoạn được tìm thấy, lời gọi hàm, phiên bản prompt và model :: Thiếu một thứ là phải đoán. Ghi từ đầu thì mở ra là thấy.
- [ ] Hỏi model vì sao nó nói vậy :: Nó sẽ bịa ra một lý do nghe hợp lý.
:::

:::hoi nhac-1 tay
Nhắc bài Context manager. Đo thời gian một khối code kể cả khi nó ném lỗi thì ghi ở đâu?
- [x] Trong `finally`, hoặc `__exit__` :: Lần chạy hỏng mới là lần cần xem nhất.
- [ ] Ở dòng cuối khối `with` :: Ném lỗi thì không bao giờ tới dòng đó.
- [ ] Trong `except` :: Lần chạy tốt thì không được ghi.
:::

# 2. Theo dõi một kiện hàng
> Nhận lúc 8:00, tới kho 9:15, lên xe 9:20, giao 14:00.

Mỗi chặng có giờ vào, giờ ra, tình trạng. Nhìn vào là biết kiện hàng nằm ì ở kho hay kẹt trên xe. Không có sổ này, bạn chỉ biết "giao chậm".

Một câu trả lời của trợ lý AI cũng đi qua nhiều chặng: tìm tài liệu, gọi model, gọi hàm, gọi model lần nữa. Sổ hành trình của nó gọi là **trace**, mỗi chặng là một **span**.

# 3. Trace, span và ba câu hỏi
> Một request là một cây.

## Log, metric, trace khác nhau ra sao

| | Trả lời câu hỏi | Ví dụ |
|---|---|---|
| **Log** | Chuyện gì đã xảy ra? | `14:02:11 gọi hàm tra_kho lỗi timeout` |
| **Metric** | Nhìn chung thế nào? | tỉ lệ lỗi 2%, p95 là 3,1 giây |
| **Trace** | Request **này** đi qua đâu, chậm ở đâu? | cây các bước của một lần trả lời |

Với hệ thống LLM, trace quan trọng nhất, vì một câu trả lời sai có thể do tìm sai tài liệu, do gọi nhầm hàm, hoặc do model. Nhìn mỗi câu trả lời cuối thì không biết sửa chỗ nào.

## Tính tay một cây

```
tra_loi          0,0 → 5,0 giây
├─ tim           0,1 → 0,9
└─ viet          1,0 → 4,9
   └─ goi_model  1,1 → 4,8
```

Thời gian **riêng**: `tim` 0,8 / `goi_model` 3,7 / `viet` $3{,}9 - 3{,}7 = 0{,}2$ / `tra_loi` $5 - 0{,}8 - 3{,}9 = 0{,}3$.

Span dài nhất là `tra_loi`, nhưng nó gần như không làm gì. Thủ phạm là `goi_model`. Tối ưu bước tìm thì giỏi lắm cũng chỉ bớt được 0,8 giây.


Mỗi span ghi: tên, giờ bắt đầu, giờ kết thúc, **id của span cha**, và các thuộc tính (model, số token, tiền, lỗi).

**Chậm ở đâu?** Không phải span dài nhất, vì span cha luôn dài hơn con. Phải nhìn **thời gian riêng**:

$$
\text{riêng}(s) = \text{dài}(s) - \sum_{c \,\in\, \text{con}(s)} \text{dài}(c)
$$

(khi các con chạy lần lượt; chạy song song thì lấy phần hợp lại).

**Hỏng ở đâu?** Tìm span lỗi **sâu nhất**. Các span phía trên lỗi chỉ vì con nó lỗi.

**Tốt lên hay kém đi?** Trace không trả lời được. Cần **chấm điểm**: lấy mẫu vài chục lần chạy mỗi ngày, chấm bằng luật trong code, bằng người, hoặc bằng LLM khác, rồi vẽ theo ngày.

Vòng lặp của người làm nghề: đọc trace thật → đặt tên từng kiểu lỗi → viết kiểm tra cho kiểu lỗi nhiều nhất → sửa → đo lại.

**Cẩn thận**: log chứa lời người dùng. Che thông tin cá nhân trước khi ghi, đặt hạn xóa.

:::hoi vi-sao tay
Vì sao phải ghi cả **phiên bản prompt** trong mỗi trace?
- [ ] Để tính tiền :: Tiền tính theo token.
- [x] Để biết câu trả lời dở là của prompt cũ hay mới, và so được hai bản :: Prompt là code. Không biết code nào đã chạy thì không gỡ lỗi được.
- [ ] Để model đọc và biết mình đang dùng bản nào, nhờ vậy trả lời đúng hơn :: Trace là cho người đọc.
:::

# 4. Từ nhật ký phẳng tới cây
> Các span kết thúc lộn xộn: con xong trước cha.

:::thuat khoa=ghi-vet
## Ghép cây
goi: ghep(log)
nhap: log = [["tìm", "trả lời", 0, 3], ["gọi hàm", "agent", 5, 6], ["agent", "trả lời", 3, 11], ["trả lời", "", 0, 12]] :: Mỗi dòng: tên, cha, bắt đầu, kết thúc
mau: Chậm vì khâu tìm | log=[["nhúng", "tìm", 0, 1], ["quét kho", "tìm", 1, 9], ["tìm", "trả lời", 0, 9], ["model", "trả lời", 9, 11], ["trả lời", "", 0, 11]]
mau: Thời gian không ai nhận | log=[["model", "trả lời", 6, 8], ["trả lời", "", 0, 8]]
kiem: 1 <= len(log) <= 8 and all(len(d) == 4 and 0 <= d[2] <= d[3] <= 60 for d in log) and len({d[0] for d in log}) == len(log) and all(d[1] == "" or d[1] in {e[0] for e in log} for d in log) :: Tới 8 span, tên khác nhau, cha phải có trong danh sách hoặc để trống.
ve: bang [[t, c or "gốc", a, b] for t, c, a, b in log] | cot=["span", "cha", "bắt đầu", "kết thúc"] | tu=[(i, c) for c in range(4)] if i is not None else [] | ten=Nhật ký, theo thứ tự kết thúc
ve: tu {k: ", ".join(v) for k, v in con.items()} | sang=[cha] if cha in con else [] | ten=Mỗi cha có những con nào
ve: tu rieng | sang=[max(rieng, key=rieng.get)] if xong else [] | ten=Thời gian riêng
---
#%%
def ghep(log):
    con, rieng, i, cha, xong = {}, {}, None, None, False
    for i, (ten, cha, a, b) in enumerate(log):  #= Đọc một dòng
        if cha:
            con.setdefault(cha, []).append(ten)
        rieng[ten] = b - a  #= Treo vào cha, tạm ghi thời gian riêng bằng cả độ dài  #: "{ten}" dài {b - a} giây, là {f'con của "{cha}"' if cha else 'gốc của cây'}.
    i = cha = None
    dai = dict(rieng)
    for cha, cs in con.items():
        rieng[cha] -= sum(dai[c] for c in cs)  #= Trừ thời gian của các con  #: "{cha}" dài {dai[cha]}, các con chiếm {sum(dai[c] for c in cs)}, còn lại riêng nó {rieng[cha]} giây.
    cha, xong = None, True
    return rieng  #: Tốn nhất là "{max(rieng, key=rieng.get)}": {max(rieng.values())} giây. {'Mà nó là gốc: có việc gì đó chưa được bọc trong span nào.' if max(rieng, key=rieng.get) == 'trả lời' else 'Sửa chỗ này trước.'}
:::

# 5. Tự code: bộ ghi vết
> Một context manager, và một biến ngữ cảnh để tự biết cha là ai.

:::code ghi-vet
:::

# 6. Trong AI: từ trace tới con số mỗi ngày
> Chất lượng tụt âm thầm sau khi ai đó sửa prompt. Bao nhiêu mẫu thì thấy được?

:::chay phat_hien_tut.py
import math
import random
r = random.Random(1)
def that(ngay):  #: Chất lượng thật, thứ ta không nhìn thấy. Ngày 10 có người sửa prompt làm nó tụt từ 90% xuống 80%.
    return 0.90 if ngay < 10 else 0.80
def khoang(k, n, z=1.96):  #: Khoảng tin cậy 95% cho tỉ lệ `k/n`, công thức Wilson.
    p = k / n
    m = 1 + z * z / n
    giua = (p + z * z / (2 * n)) / m
    rong = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / m
    return giua - rong, giua + rong
for n in (20, 100, 400):  #: Mỗi ngày lấy ra bao nhiêu câu trả lời để chấm.
    print(f"\nchấm {n} mẫu mỗi ngày")
    for ngay in range(7, 14):
        k = sum(r.random() < that(ngay) for _ in range(n))
        a, b = khoang(k, n)
        ve = " " * int((a - 0.5) * 80) + "█" * max(1, int((b - a) * 80))  #: Vẽ khoảng tin cậy thành một thanh. Thanh càng dài càng mù mờ.
        print(f"  ngày {ngay:2}: {k / n:4.0%}  {ve}" + ("   dưới 90%" if b < 0.9 else ""))  #: Chỉ báo động khi **cả khoảng** nằm dưới 90%.
:::

20 mẫu mỗi ngày thì gần như mù: chênh 10 điểm mà vẫn lẫn trong nhiễu. Phase 11 sẽ tính sẵn cần bao nhiêu mẫu.

# 7. Lỗi hay gặp
> Ghi rất nhiều mà không dùng được gì.

:::hoi loi-1 tay
Hệ thống có 200 GB log dạng `print("xong bước 2")`. Vì sao không điều tra được?
- [x] Không có mã chung để gom các dòng của cùng một request, không có trường để lọc :: Ghi JSON có `trace_id`, tên bước, thời gian, model. Rồi lọc "mọi lần chạy có lỗi hôm qua" chỉ là một câu truy vấn.
- [ ] Vì 200 GB vẫn còn quá ít, phải in thêm nhiều dòng nữa thì mới đủ thông tin để tìm :: 200 GB là nhiều.
- [ ] Vì print chậm :: Chậm không phải vấn đề chính.
:::

:::hoi loi-2
Tính trung bình thời gian chỉ trên các lần thành công. In ra gì?
```
chay = [(1.0, "ok"), (1.2, "ok"), (30.0, "timeout")]
ok = [t for t, k in chay if k == "ok"]
print(sum(ok) / len(ok))
```
- [x] 1.1 :: Bảng theo dõi xanh mượt trong khi một phần ba người dùng chờ 30 giây rồi nhận lỗi. Luôn báo cáo tỉ lệ lỗi cạnh thời gian.
- [ ] 10.7 :: Đó là nếu tính cả timeout.
- [ ] 30.0 :: Đó là giá trị lớn nhất.
:::

# 8. Bài tập
> Bài cuối là một pipeline đánh giá nhỏ.

:::baitap thoi-gian-rieng tim-goc-loi danh-gia-dinh-ky
:::

# 9. Kiểm tra
> Nhớ sổ hành trình của kiện hàng.

:::giaithich giai-thich
Trace và span là gì? Bạn dùng chúng thế nào khi trợ lý AI trả lời chậm hoặc trả lời sai?
- Trace là toàn bộ hành trình của một request, span là từng chặng có giờ vào, giờ ra và cha.
- Chậm thì xem thời gian riêng của từng span, không phải span dài nhất.
- Sai thì mở đúng lần chạy đó, xem prompt thật, tài liệu tìm được, kết quả hàm, phiên bản prompt.
- Lấy mẫu trace để chấm điểm đều đặn, nhờ vậy thấy được chất lượng tụt.
:::

:::hoi kt-1 tay
Span "trả lời" dài 10 giây, hai con chạy **song song** đều từ giây 0 tới giây 8. Thời gian riêng của "trả lời"?
- [ ] -6 giây :: Cộng hai con thành 16 là sai vì chúng chồng lên nhau.
- [x] 2 giây :: Lấy phần hợp của các con là 8 giây.
- [ ] 10 giây :: Chưa trừ con.
:::
