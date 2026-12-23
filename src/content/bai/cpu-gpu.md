---
title: CPU và GPU
phase: 2
order: 4
summary: Vài đầu bếp giỏi hay hàng nghìn người thái rau. Vì sao AI cần GPU, và khi nào GPU vô dụng.
pattern: chia việc song song, giới hạn của phần không chia được
needs: [bo-nho]
mainTask: amdahl
lab:
  id: cpu-gpu
  title: Tuần tự và song song
  text: Cùng một phép cộng mảng, một người làm và bốn người cùng làm.
videos:
  - "_cyVDoyI6NE | CPU vs GPU (What's the Difference?) - Computerphile | Computerphile | Cả video | Người làm chip kể vì sao phải có hai loại bộ xử lý. | Việc nào trong máy bạn không nên đưa lên GPU?"
sources:
  - "NVIDIA CUDA Programming Guide, Introduction | https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/introduction.html | GPU dành phần lớn diện tích chip cho các đơn vị tính toán"
  - "Making Deep Learning Go Brrrr | https://horace.io/brrr_intro.html | Phân biệt ba nút thắt: tính toán, băng thông bộ nhớ, và phần thừa của Python"
---

# 1. Thái 10 000 củ hành
> Một đầu bếp giỏi, hay 1 000 người mỗi người 10 củ?

:::hoi doan-1 tay
Việc nào giao cho 1 000 người thì **không** nhanh hơn được bao nhiêu?
- [ ] Thái 10 000 củ hành :: Củ nào cũng độc lập, chia đều là xong.
- [x] Nấu một nồi phở 8 tiếng :: Thêm người không làm nồi nước dùng nhanh nhừ hơn. Bước sau phải chờ bước trước.
- [ ] Rửa 5 000 cái bát :: Độc lập với nhau, chia được.
:::

:::hoi nhac-1 tay
Nhắc bài Bộ nhớ. Với một LLM đang trả lời một người, nút thắt thường là gì?
- [ ] Tốc độ nhân của chip :: Chip thường phải ngồi chờ dữ liệu.
- [x] Băng thông bộ nhớ :: Mỗi token phải kéo toàn bộ tham số qua. Vì vậy GPU cho AI có bộ nhớ rất nhanh, không chỉ nhiều nhân.
- [ ] Ổ đĩa :: Tham số đã nằm sẵn trong bộ nhớ.
:::

# 2. Đầu bếp và dây chuyền
> Hai cách thiết kế cho hai loại việc.

**CPU** có vài tới vài chục nhân, mỗi nhân rất thông minh: đoán trước nhánh `if`, đổi thứ tự lệnh, chạy việc gì cũng nhanh.

**GPU** có hàng nghìn nhân đơn giản. Chúng không làm việc riêng lẻ mà đi theo đội: cả đội cùng làm **một phép tính** trên **nhiều dữ liệu khác nhau**. Gặp `if`, người rẽ trái phải đứng chờ người rẽ phải.

Mạng neural gần như chỉ gồm nhân ma trận: hàng triệu phép nhân cộng độc lập với nhau. Đó đúng là việc của GPU.

# 3. Định luật Amdahl
> Phần không chia được sẽ quyết định tất cả.

## Vài từ cần biết

- **Nhân** (*core*): một bộ phận tự chạy được một dòng lệnh. Laptop có khoảng 8 tới 16 nhân CPU.
- **SIMD**: một lệnh làm trên nhiều số cùng lúc. CPU hiện đại cộng được 8 hoặc 16 số thực chỉ bằng một lệnh. Đây là một lý do NumPy nhanh.
- **VRAM**: bộ nhớ riêng nằm trên card đồ họa. Muốn GPU tính thì dữ liệu phải được chép từ RAM sang đó trước. Hết VRAM là lỗi `CUDA out of memory`, lỗi bạn sẽ gặp nhiều nhất khi train.
- **CUDA**: bộ công cụ của NVIDIA để viết chương trình chạy trên GPU. PyTorch gọi nó hộ bạn.

**Vì sao nhân ma trận hợp với GPU?** Mỗi ô của kết quả là một tích vô hướng, và ô này **không cần biết** ô kia ra bao nhiêu. Một triệu ô là một triệu việc độc lập, chia cho bao nhiêu nhân cũng được. Ngược lại, tính số Fibonacci thứ n bằng cách cộng dần thì bước sau phải chờ bước trước, có nghìn nhân cũng vô ích.


Chương trình mất 100 giây. 90 giây chia được cho nhiều nhân, 10 giây thì không. Dùng 9 nhân: 90 giây còn 10, cộng 10 giây kia là 20. Nhanh gấp 5.

Dùng **vô số** nhân thì sao? Phần chia được về 0, còn 10 giây. Nhanh nhất cũng chỉ gấp **10 lần**.

> Tốc độ tăng = 1 / (phần không chia được + phần chia được / số nhân)

Bài học: trước khi mua thêm GPU, tìm xem phần nào đang bắt mọi người đứng chờ. Trong train model, thường là đọc dữ liệu từ ổ đĩa.

:::hoi vi-sao tay
Chép dữ liệu từ RAM sang GPU mất 5 ms, tính trên GPU mất 0,1 ms, tính trên CPU mất 2 ms. Nên tính ở đâu?
- [ ] GPU, vì nhanh gấp 20 lần :: Phải cộng cả lúc chép.
- [x] CPU :: 2 ms so với 5,1 ms. GPU chỉ đáng khi khối lượng tính đủ lớn để bù thời gian chép, hoặc dữ liệu đã nằm sẵn trên GPU.
- [ ] Như nhau :: Chênh nhau hơn hai lần.
:::

# 4. Một người làm, bốn người làm
> Mỗi nhịp, một nhân làm được một phép.

:::thuat
## Một nhân
goi: cong(a, b, 1)
nhap: a = [1, 2, 3, 4, 5, 6, 7, 8] :: Mảng a
nhap: b = [10, 20, 30, 40, 50, 60, 70, 80] :: Mảng b
kiem: 1 <= len(a) == len(b) <= 12 :: Hai mảng cùng độ dài, tối đa 12 số.
ve: day a | sang=dang | ten=a
ve: day b | sang=dang | ten=b
ve: day c | xong=[i for i, x in enumerate(c) if x != ""] | ten=c = a + b
---
def cong(a, b, so_nhan):
    c, dang = [""] * len(a), []
    for dau in range(0, len(a), so_nhan):
        dang = range(dau, min(dau + so_nhan, len(a)))
        for i in dang:
            c[i] = a[i] + b[i]
        dang = list(dang)  #+ nhịp  #: Nhịp {dem["nhịp"]}: tính ô {", ".join(map(str, dang))}.
    return c
## Bốn nhân
goi: cong(a, b, 4)
nhap: a = [1, 2, 3, 4, 5, 6, 7, 8] :: Mảng a
nhap: b = [10, 20, 30, 40, 50, 60, 70, 80] :: Mảng b
mau: Lẻ một ô | a=[1, 2, 3, 4, 5] | b=[1, 1, 1, 1, 1]
kiem: 1 <= len(a) == len(b) <= 12 :: Hai mảng cùng độ dài, tối đa 12 số.
ve: day a | sang=dang | ten=a
ve: day b | sang=dang | ten=b
ve: day c | xong=[i for i, x in enumerate(c) if x != ""] | ten=c = a + b
---
def cong(a, b, so_nhan):
    c, dang = [""] * len(a), []
    for dau in range(0, len(a), so_nhan):
        dang = range(dau, min(dau + so_nhan, len(a)))
        for i in dang:
            c[i] = a[i] + b[i]
        dang = list(dang)  #+ nhịp  #: Nhịp {dem["nhịp"]}: {len(dang)} nhân cùng làm các ô {", ".join(map(str, dang))}.{" Các nhân còn lại ngồi chơi." if len(dang) < so_nhan else ""}
    return c
## Cộng dồn thì khó chia hơn
goi: tong(a)
nhap: a = [3, 1, 4, 1, 5, 9, 2, 6] :: Mảng cần cộng
kiem: 1 <= len(a) <= 12 :: Tối đa 12 số.
ve: day a | ten=Các số còn lại, mỗi nhịp cộng từng cặp
---
def tong(a):
    n = len(a)  #: Cộng dồn {n} số. Lần lượt thì cần {n - 1} nhịp. Thử cộng từng cặp cùng lúc.
    while len(a) > 1:
        a = [sum(a[i:i + 2]) for i in range(0, len(a), 2)]  #+ nhịp  #: Mọi cặp cộng cùng lúc, còn {len(a)} số: {a}.
    return a[0]
:::

Cộng dồn tuần tự cần n − 1 nhịp. Cộng từng cặp chỉ cần khoảng log₂ n nhịp. Nhiều việc tưởng phải làm lần lượt vẫn chia được, nếu đổi cách nghĩ. Đó là thứ tự tính của phép giảm (reduce) trên GPU.

# 5. Tự code: thêm nhân có đáng không
> Tính tốc độ tăng, rồi tìm số nhân vừa đủ.

:::code amdahl
:::

# 6. Trong AI: vì sao gom batch
> Một câu hay 32 câu, GPU mất gần như cùng một lúc.

:::chay batch.py
# Mô hình đơn giản: mỗi lần chạy tốn một khoản cố định, cộng phần theo số câu
CO_DINH, MOI_CAU = 40, 0.5  #: 40 ms luôn phải trả cho mỗi lần chạy, cộng 0.5 ms cho mỗi câu. Hai số này là giả định để minh họa.

for batch in (1, 4, 16, 64):  #: Thử gom 1, 4, 16, 64 câu một lần.
    ms = CO_DINH + MOI_CAU * batch  #: Tổng thời gian của một lần chạy.
    print(f"batch {batch:>2}: {ms:5.1f} ms, {batch / ms * 1000:6.0f} câu mỗi giây")  #: Số câu chia cho thời gian là **thông lượng** (*throughput*). Batch 64 chậm hơn batch 1 chưa tới hai lần mà làm được gấp 64 lần việc.
:::

Khoản cố định gồm việc gọi GPU, đọc tham số ra khỏi bộ nhớ. Gom nhiều câu thì chia đều được khoản đó. Đổi lại, người tới trước phải chờ. Bài Queue đã gặp đánh đổi này.

# 7. Lỗi hay gặp
> GPU ngồi chơi mà hóa đơn vẫn chạy.

:::hoi loi-1 tay
Train model, `nvidia-smi` báo GPU chỉ bận 15%. Khả năng cao nhất là gì?
- [ ] GPU quá yếu, cần mua cái mạnh hơn :: GPU mạnh hơn sẽ còn rảnh hơn.
- [x] GPU đang chờ dữ liệu từ CPU hoặc ổ đĩa :: Tăng số tiến trình đọc dữ liệu, chuẩn bị sẵn batch tiếp theo trong lúc GPU tính.
- [ ] Learning rate sai :: Learning rate ảnh hưởng kết quả học, không ảnh hưởng độ bận của GPU.
:::

:::hoi loi-2 tay
Trong vòng lặp train, mỗi bước in `loss.item()`. Vì sao có thể làm chậm hẳn?
- [ ] `print` cũng dùng GPU nên phải xếp hàng chờ phép tính của model :: `print` chạy trên CPU.
- [x] `.item()` bắt CPU chờ GPU làm xong rồi chép số về :: Bình thường CPU xếp việc trước cho GPU. Mỗi lần `.item()` là một lần cả hai phải dừng chờ nhau. In mỗi 100 bước là đủ.
- [ ] Vì loss là số thực :: Kiểu số không liên quan.
:::

# 8. Bài tập
> Bài khó là lập kế hoạch thật cho một lần train.

:::baitap gpu-hay-cpu cong-tung-cap chia-tham-so
:::

# 9. Kiểm tra
> Không dùng chữ "nhanh hơn" mà không nói vì sao.

:::giaithich giai-thich
Vì sao mạng neural chạy trên GPU nhanh hơn CPU nhiều lần, còn một chương trình đầy `if` thì không?
- Nhân ma trận gồm rất nhiều phép nhân cộng độc lập, không ai phải chờ ai.
- GPU có hàng nghìn nhân cùng làm một phép tính trên nhiều dữ liệu.
- Chương trình nhiều rẽ nhánh thì mỗi dữ liệu đi một đường, các nhân phải chờ nhau.
- Phần phải làm lần lượt không nhanh lên dù thêm bao nhiêu nhân.
:::

:::hoi kt-1 tay
Một chương trình có 25% phải chạy tuần tự. Dùng vô số nhân thì nhanh nhất gấp mấy lần?
- [ ] Vô hạn :: Phần 25% vẫn còn nguyên.
- [x] 4 lần :: 1 / 0,25 = 4.
- [ ] 75 lần :: Không có công thức nào như vậy.
:::
