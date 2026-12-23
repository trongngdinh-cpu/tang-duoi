---
title: Pretrain, đọc cả internet
phase: 7
order: 10
summary: Dữ liệu, số phép tính, tiền điện. Vì sao model lớn hơn thì giỏi hơn theo một đường thẳng rất đều.
pattern: ước lượng bằng một dòng công thức trước khi tiêu tiền
needs: [mini-gpt, train-nhanh]
mainTask: dong-goi
lab:
  id: pretrain
  title: Đóng gói tài liệu thành batch
  text: Ghép tài liệu dài ngắn khác nhau vào các hàng bằng nhau, không phí ô nào.
videos:
  - "zjkBMFhNj_g | [1hr Talk] Intro to Large Language Models | Andrej Karpathy | 20 phút đầu, phần train | Bức tranh toàn cảnh cho người chưa biết gì, rất dễ hiểu. | Vì sao nói LLM là bản nén của internet?"
sources:
  - "Training Compute-Optimal Large Language Models | https://arxiv.org/abs/2203.15556 | Bài báo Chinchilla"
  - "Scaling Laws for Neural Language Models | https://arxiv.org/abs/2001.08361 | Luật lũy thừa của loss"
  - "The FineWeb Datasets | https://arxiv.org/abs/2406.17557 | Quy trình lọc dữ liệu web, có giải thích từng bước"
---

# 1. Thư viện của một model
> Llama 3 đọc 15 nghìn tỉ token. Bạn đọc mỗi ngày một cuốn sách thì mất bao lâu?

:::hoi doan-1 tay
Một cuốn sách khoảng 100 nghìn token. Đọc hết 15 nghìn tỉ token, mỗi ngày một cuốn, mất bao nhiêu năm?
- [ ] Khoảng 400 năm :: Nhầm mất ba số không.
- [x] Khoảng 400 nghìn năm :: 150 triệu cuốn. Một đứa trẻ học nói chỉ với vài chục triệu từ. Con người học hiệu quả hơn LLM hàng trăm nghìn lần, và đây vẫn là câu hỏi mở.
- [ ] Khoảng 40 năm :: Thế thì ai cũng làm được.
:::

:::hoi nhac-1 tay
Nhắc bài Khối Transformer. Tham số của GPT xấp xỉ công thức nào?
- [x] 12 · L · d² :: Sẽ dùng lại ngay để tính số phép tính.
- [ ] L · d :: Mỗi ma trận có d² số.
- [ ] V · T :: Không liên quan tới số khối.
:::

# 2. Nấu nước dùng
> Đổ cả tấn nguyên liệu vào, lửa nhỏ, chờ hai tháng. Không nếm giữa chừng thì hỏng cả nồi.

Pretrain là công đoạn đắt nhất và chỉ làm một lần. Nguyên liệu bẩn thì nồi nào cũng hỏng, nên phần lớn công sức nằm ở **lọc dữ liệu**, không phải ở model:

1. Lấy web về, bỏ mã HTML, menu, quảng cáo.
2. Lọc theo ngôn ngữ, bỏ trang rác, bỏ thông tin cá nhân.
3. **Bỏ trùng lặp.** Một bài báo được chép lại 500 lần thì model học thuộc nó thay vì học ngôn ngữ.
4. Trộn theo tỉ lệ: web, sách, code, toán, nhiều ngôn ngữ.
5. Bỏ những gì trùng với đề thi dùng để chấm model.

# 3. Ba công thức bỏ túi
> Đủ để ước lượng một lần train trên khăn giấy.

## Ba giai đoạn của một LLM

| Giai đoạn | Dữ liệu | Kết quả |
|---|---|---|
| **Pretrain** (bài này) | Hàng nghìn tỉ token văn bản thường | *Base model*: biết ngôn ngữ và kiến thức, chỉ biết viết tiếp |
| **SFT**, instruction tuning | Hàng nghìn tới hàng triệu hội thoại mẫu | Biết trả lời câu hỏi |
| **RLHF, DPO, RL** | So sánh các câu trả lời, hoặc bài có đáp án | Trả lời hữu ích và đúng hơn |

Pretrain chiếm gần như toàn bộ chi phí. Hai giai đoạn sau rẻ hơn nhiều nhưng quyết định "tính nết".

**FLOP** là một phép tính số thực (cộng hoặc nhân). GPU đời mới làm được cỡ $10^{15}$ phép mỗi giây khi dùng số 16 bit.

## Tính tay một lần

Model 1 tỉ tham số ($N = 10^9$), đọc 20 tỉ token ($D = 2 \times 10^{10}$):

$$
6 \times 10^9 \times 2 \times 10^{10} = 1{,}2 \times 10^{20} \text{ phép tính}
$$

Một GPU đạt thật khoảng 40% của $10^{15}$, tức $4 \times 10^{14}$ mỗi giây. Mất $3 \times 10^5$ giây, khoảng **83 giờ**. Thuê 2 USD một giờ thì khoảng 170 USD. Model 1 tỉ tham số không còn là thứ chỉ công ty lớn mới train nổi.


**1. Số phép tính.** Với $N$ tham số, $D$ token:

$$
\text{FLOP} \approx 6 N D
$$

Lượt xuôi 2 phép tính mỗi tham số mỗi token, lượt ngược gấp đôi.

**2. Luật lũy thừa.** Loss giảm theo đường thẳng trên trục log-log, qua nhiều bậc độ lớn:

$$
L(C) \approx a \, C^{-b} + L_{\infty}
$$

$b$ rất nhỏ, nên muốn giảm đều thì phải tốn **gấp nhiều lần** chứ không phải thêm chút ít. $L_\infty$ là phần không ai đoán được, vì ngôn ngữ vốn có nhiều cách viết tiếp.

**3. Chinchilla.** Có ngân sách $C$ cố định thì chia thế nào giữa model to và dữ liệu nhiều?

$$
D \approx 20 N
$$

Trước năm 2022 người ta làm model quá to và cho đọc quá ít. Ngày nay thường cho đọc **nhiều hơn** mức này rất nhiều, vì model nhỏ thì chạy rẻ, mà chạy mới là khoản tốn lâu dài.

**Kết quả của pretrain** gọi là *base model*. Nó viết tiếp văn bản rất giỏi nhưng chưa biết trả lời. Hỏi "Thủ đô của Pháp là gì?", nó có thể viết tiếp "Thủ đô của Đức là gì?", vì trên mạng các câu hỏi hay đi thành danh sách.

:::hoi vi-sao tay
Vì sao học rate lại tăng dần lúc đầu (warmup) rồi giảm dần?
- [x] Lúc đầu trọng số ngẫu nhiên và Adam chưa có số liệu tin cậy, bước lớn thì văng. Về cuối thì cần bước nhỏ để hạ xuống đáy :: Hai lý do khác nhau cho hai đầu. Bỏ warmup là một cách nhanh để loss nổ ở những bước đầu tiên.
- [ ] Để tiết kiệm điện: lúc đầu GPU còn nguội nên chạy nhẹ, giữa chừng chạy hết công suất, tới gần cuối thì giảm dần cho máy nghỉ :: Bước nhỏ hay lớn tốn điện như nhau.
- [ ] Để GPU nóng máy dần :: Tên gọi nghe giống nhưng không phải vậy.
:::

# 4. Xếp hành lý
> Mỗi hàng chứa đúng T token. Dấu | ngăn hai tài liệu.

:::thuat khoa=dong-goi
## Đóng gói
goi: goi(tai_lieu, T)
nhap: tai_lieu = [[1, 1, 1], [2, 2], [3, 3, 3, 3, 3], [4]] :: Các tài liệu, mỗi token là một số
nhap: T = 5 :: Độ dài mỗi hàng
mau: Hàng ngắn | T=3
mau: Đệm từng tài liệu thì phí bao nhiêu | tai_lieu=[[1], [2], [3], [4, 4, 4, 4]]
kiem: 1 <= len(tai_lieu) <= 7 and all(1 <= len(t) <= 9 for t in tai_lieu) and 2 <= T <= 9 :: 1 tới 7 tài liệu, mỗi cái tới 9 token, hàng dài 2 tới 9.
ve: hang dong | sang=[len(dong) - 1] if dong else [] | ten=Dòng chảy token, nối mọi tài liệu lại
ve: bang [[str(v) for v in h] + [""] * (T - len(h)) for h in hang] | hang=[f"hàng {k}" for k in range(len(hang))] | ten=Các hàng của batch
ve: tu {"nếu đệm từng tài liệu, phí": f"{phi_dem:.0%}", "đóng gói, phí": f"{phi_goi:.0%}"} | ten=So hai cách
---
#%%
def goi(tai_lieu, T):
    dong, hang, phi_dem, phi_goi, k = [], [], 0, 0, None
    for k, t in enumerate(tai_lieu):  #= Nối từng tài liệu vào một dòng dài
        dong += [*t, "|"]  #= Thêm dấu hết tài liệu ở cuối  #: Tài liệu {k} có {len(t)} token, thêm dấu | để model biết chỗ kết thúc.
    while len(dong) - len(hang) * T >= T:  #= Cắt thành từng hàng dài đúng T
        a = len(hang) * T
        hang.append(dong[a:a + T])  #: Hàng {len(hang) - 1}: {hang[-1]}.{" Tài liệu bị cắt ngang, phần sau sang hàng kế." if hang[-1][-1] != "|" else ""}
    du = len(dong) - len(hang) * T
    that = sum(len(t) + 1 for t in tai_lieu)
    o = sum(-(-(len(t) + 1) // T) * T for t in tai_lieu)
    phi_dem, phi_goi = (o - that) / o, 0
    return hang  #: Còn dư {du} token, để dành cho lần sau. Không ô nào bị phí, còn đệm từng tài liệu thì phí {phi_dem:.0%} số ô.
:::

# 5. Tự code: đóng gói có mặt nạ
> Hai tài liệu nằm chung một hàng thì không được nhìn nhau.

:::code dong-goi
:::

# 6. Trong AI: ước lượng trên khăn giấy
> Các con số bạn có thể kiểm tra lại bằng máy tính bỏ túi.

:::chay tren_khan_giay.py
def uoc(ten, N, D, gpu, flops, hieu_suat=0.4, gia_gio=2.0):  #: `N` tham số, `D` token. Hiệu suất 40% là mức thực tế hay gặp.
    flop = 6 * N * D  #: Công thức 1.
    gio = flop / (flops * hieu_suat) / 3600  #: Tổng số giờ GPU, nếu chỉ có một cái.
    ngay = gio / gpu / 24  #: Chia cho số GPU thì ra thời gian chờ thật.
    print(f"{ten:18} {flop:.1e} phép tính, {gio:12,.0f} giờ GPU, {ngay:7.1f} ngày với {gpu:6,} GPU, khoảng {gio * gia_gio:12,.0f} USD")
H100 = 1e15  #: Khoảng một triệu tỉ phép tính mỗi giây với bfloat16.
uoc("Mini GPT Kiều", 3.5e5, 5000 * 48 * 96, 1, H100)  #: 5000 bước, mỗi bước 48 câu, mỗi câu 96 ký tự.
uoc("GPT-2 nhỏ", 1.24e8, 1e10, 8, H100)
uoc("Model 7 tỉ", 7e9, 2e12, 1024, H100)
uoc("Model 70 tỉ", 7e10, 1.5e13, 16384, H100)
N = (1e24 / 120) ** 0.5  #: Thay D = 20N vào C = 6ND thì được C = 120N². Giải ra N.
print(f"Chinchilla cho 1e24 phép tính: N = {N:.1e} tham số, D = {20 * N:.1e} token")
:::

Giá thuê và hiệu suất thay đổi theo thời gian, hãy thay số của bạn vào. Điều đáng nhớ là **cách tính**: sai số gấp đôi vẫn đủ để biết một ý tưởng tốn 50 USD hay 5 triệu USD.

# 7. Lỗi hay gặp
> Sai ở đây thì phải nấu lại cả nồi.

:::hoi loi-1 tay
Model mới đạt 95% ở một bộ đề công khai, hơn hẳn mọi model khác. Nghi ngờ đầu tiên?
- [x] Đề thi đã lọt vào dữ liệu train :: Bộ đề nằm đầy trên web. Phải tìm các đoạn trùng giữa đề và dữ liệu, và chấm thêm bằng đề mới viết. Lỗi này gọi là *contamination*.
- [ ] Bộ đề đó quá dễ so với các model bây giờ :: Các model khác cũng làm đề đó.
- [ ] Không có gì để nghi :: Tốt bất thường thì phải nghi trước.
:::

:::hoi loi-2
Tính hash để bỏ trùng. In ra gì?
```
a = "Hà Nội mưa to."
b = "Hà Nội mưa to. "
print(len({hash(a), hash(b)}))
```
- [ ] 1 :: Thừa một dấu cách ở cuối là hash khác hẳn.
- [x] 2 :: Hash chỉ bắt được bản chép y nguyên. Bản sửa vài chữ thì phải so độ giống nhau, ví dụ MinHash ở bài tập.
- [ ] 0 :: Tập có ít nhất một phần tử.
:::

# 8. Bài tập
> Bài giữa đoán loss của model chưa ai train.

:::baitap uoc-luong-train khop-luat-luy-thua minhash
:::

# 9. Kiểm tra
> Nhớ nồi nước dùng.

:::giaithich giai-thich
Pretrain một LLM gồm những việc gì? Vì sao xong rồi mà nó vẫn chưa phải một trợ lý?
- Gom và lọc dữ liệu rất lớn, bỏ rác và trùng lặp, trộn nhiều nguồn.
- Train để đoán token tiếp theo trên hàng nghìn GPU trong nhiều tuần.
- Ước lượng trước bằng số phép tính và luật lũy thừa.
- Kết quả chỉ biết viết tiếp văn bản, chưa được dạy là phải trả lời câu hỏi hay từ chối.
:::

:::hoi kt-1 tay
Model 1 tỉ tham số, 20 tỉ token. Bao nhiêu phép tính?
- [x] 1,2 · 10²⁰ :: 6 · 10⁹ · 2·10¹⁰.
- [ ] 2 · 10¹⁹ :: Quên số 6.
- [ ] 1,2 · 10¹¹ :: Phải nhân tham số với số token.
:::
