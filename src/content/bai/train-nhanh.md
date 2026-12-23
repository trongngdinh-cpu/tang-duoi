---
title: Train nhanh trên GPU
phase: 6
order: 13
summary: Bộ nhớ đi đâu hết, số thực 16 bit, tích lũy gradient, và cách biết GPU đang bận hay đang chờ.
pattern: đo xem nghẽn ở đâu rồi mới tối ưu
needs: [rnn, cpu-gpu]
mainTask: tich-luy-gradient
lab:
  id: train-nhanh
  title: Batch lớn trên GPU nhỏ
  text: Chia batch thành nhiều phần, cộng dồn gradient, chỉ bước một lần.
videos:
  - "l8pRSuU81PU | Let's reproduce GPT-2 (124M) | Andrej Karpathy | Dài bốn tiếng. Tìm phần tăng tốc huấn luyện trong mục lục của video | Đo từng cách tăng tốc trên cùng một mô hình, có số trước và sau. | Cách nào cho lợi nhiều nhất mà chỉ sửa một dòng?"
sources:
  - "Mixed Precision Training | https://arxiv.org/abs/1710.03740 | Train bằng số 16 bit và loss scaling"
  - "PyTorch Performance Tuning Guide | https://docs.pytorch.org/tutorials/recipes/recipes/tuning_guide.html | Checklist tăng tốc chính thức"
---

# 1. CUDA out of memory
> Câu thông báo lỗi nổi tiếng nhất của ngành này.

:::hoi doan-1 tay
Model có 100 triệu tham số, mỗi số 4 byte, tức 400 MB. Train bằng Adam cần ít nhất bao nhiêu bộ nhớ, chưa tính dữ liệu?
- [ ] 400 MB :: Đó mới là để **chạy** nó.
- [ ] 800 MB :: Còn hai trung bình của Adam.
- [x] 1,6 GB :: Trọng số, gradient, và hai trung bình của Adam: bốn bản. Chưa kể các giá trị trung gian phải giữ cho lượt ngược, thường còn lớn hơn.
:::

:::hoi nhac-1 tay
Nhắc bài CPU và GPU. GPU nhanh nhờ đâu?
- [ ] Mỗi nhân của GPU chạy nhanh hơn nhiều lần so với một nhân của CPU :: Mỗi nhân của nó chậm hơn.
- [x] Hàng nghìn nhân làm cùng một phép tính trên nhiều dữ liệu :: Nên phải đưa cho nó cả batch lớn. Đưa từng mẫu một thì GPU ngồi chơi.
- [ ] Bộ nhớ lớn hơn :: Bộ nhớ GPU thường nhỏ hơn RAM.
:::

# 2. Bếp và người chạy bàn
> Bếp nấu 100 món một phút. Người chạy bàn mang ra được 20.

Mua thêm bếp chẳng ích gì. GPU là bếp, việc đọc file và xử lý ảnh là người chạy bàn. Mở `nvidia-smi` thấy GPU chỉ bận 30% thì đừng tối ưu model, hãy tăng `num_workers` của DataLoader.

**Luôn hỏi: đang nghẽn ở đâu?** Tính toán, chuyển dữ liệu, hay bộ nhớ?

# 3. Ba kỹ thuật dùng hằng ngày
> Mỗi cái một dòng code, tiết kiệm gấp đôi.

## Vì sao GPU nhanh

CPU có vài lõi rất khôn, giỏi làm việc phức tạp nối tiếp nhau. GPU có hàng nghìn lõi đơn giản, giỏi làm **cùng một phép tính** trên rất nhiều số. Nhân ma trận đúng là loại việc đó.

Nhưng GPU có bộ nhớ riêng, gọi là **VRAM**. Dữ liệu phải chép từ RAM sang, và chép thì chậm. VRAM cũng có hạn: 8 tới 24 GB trên máy cá nhân.

**Train một model tốn bao nhiêu bộ nhớ?** Lấy 1 tỉ tham số, float32, optimizer Adam:

| Thứ phải giữ | Dung lượng |
|---|---|
| Trọng số | 4 GB |
| Gradient | 4 GB |
| Hai con số của Adam cho mỗi tham số | 8 GB |
| Giá trị trung gian của lượt xuôi | tùy batch, thường nhiều nhất |

Tổng tối thiểu 16 GB, chưa kể phần cuối. Lúc chạy thật chỉ cần 4 GB, vì không có gradient hay Adam. Ba kỹ thuật dưới đây mỗi cái đánh vào một dòng của bảng.


**1. Mixed precision.** Tính bằng số 16 bit, giữ bản trọng số 32 bit. Nhanh hơn, tốn nửa bộ nhớ.

| | Bit mũ | Bit chính xác | Lớn nhất | Nhỏ nhất (thường) |
| --- | --- | --- | --- | --- |
| float32 | 8 | 23 | 3·10³⁸ | 10⁻³⁸ |
| float16 | 5 | 10 | 65 504 | 6·10⁻⁵ |
| bfloat16 | 8 | 7 | 3·10³⁸ | 10⁻³⁸ |

float16 có gradient nhỏ dễ thành 0, nên phải nhân loss lên trước khi `backward` (*loss scaling*) rồi chia lại. bfloat16 cùng khoảng giá trị với float32 nên không cần, chỉ kém chính xác. GPU đời mới đều dùng bfloat16.

**2. Tích lũy gradient.** Muốn batch 256 mà chỉ chứa nổi 64: chạy 4 lần 64, cộng dồn gradient, rồi mới `step()`. Nhớ chia loss cho 4.

$$
\nabla L = \frac{1}{4} \sum_{k=1}^{4} \nabla L_k
$$

**3. Checkpointing.** Không giữ hết giá trị trung gian, lúc đi ngược thì tính lại. Đổi thời gian (chậm hơn khoảng 30%) lấy bộ nhớ.

Với PyTorch:

```python
with torch.autocast("cuda", dtype=torch.bfloat16):
    loss = ham(model(x), y) / 4
loss.backward()
if (i + 1) % 4 == 0:
    opt.step(); opt.zero_grad()
```

:::hoi vi-sao tay
Vì sao `zero_grad()` phải gọi tay thay vì tự động? (câu hỏi treo từ bài Autograd)
- [ ] Do thiết kế cũ từ những bản đầu tiên, giờ có quá nhiều code nên không ai dám sửa :: Nó có ích thật.
- [x] Nhờ cộng dồn nên tích lũy gradient không cần thêm dòng code nào :: Gọi `backward()` bốn lần rồi mới `step()`. Cũng nhờ vậy một tham số dùng ở nhiều nơi nhận đủ gradient.
- [ ] Để tiết kiệm bộ nhớ :: Giữ gradient thì tốn bộ nhớ hơn.
:::

# 4. Cộng dồn từng phần
> Mô hình đoán w cho mọi mẫu. So gradient cộng dồn với gradient của cả batch.

:::thuat khoa=tich-luy-gradient
## Tích lũy gradient
goi: train(y, nho, chia)
nhap: y = [4, 8, 6, 2, 9, 7] :: Đáp án của 6 mẫu
nhap: nho = 2 :: Cỡ phần nhỏ vừa bộ nhớ
nhap: chia = 1 :: Có chia loss cho số phần không (1 có, 0 không)
mau: Quên chia | chia=0
mau: Từng mẫu một | nho=1
mau: Phần cuối bị lẻ | y=[4, 8, 6, 2, 9] | nho=2
kiem: 1 <= len(y) <= 12 and 1 <= nho <= len(y) and chia in (0, 1) and max(map(abs, y)) <= 20 :: 1 tới 12 mẫu, phần nhỏ không lớn hơn batch.
ve: day y | vung=(dau, min(dau + nho, len(y)) - 1) if dau is not None else None | ten=Cả batch, vùng sáng là phần đang ở GPU
ve: tu {"gradient đang cộng": g, "gradient cả batch": that} | ten=So với tính một lần
bien: w, phan
---
#%%
def train(y, nho, chia):
    w, g, dau, phan = 1, 0, None, 0
    that = round(sum(2 * (w - t) for t in y) / len(y), 3)
    so_phan = -(-len(y) // nho)
    for dau in range(0, len(y), nho):  #= Với mỗi phần nhỏ
        lo = y[dau:dau + nho]
        phan += 1
        g_lo = sum(2 * (w - t) for t in lo) / len(lo)  #= Xuôi và ngược trên phần này  #: Phần {phan}: mẫu {lo}, gradient trung bình của phần là {round(g_lo, 3)}.
        g = round(g + (g_lo / so_phan if chia else g_lo), 3)  #= Cộng dồn, chưa bước  #: Cộng dồn được {g}.
    dau = None
    w = round(w - 0.1 * g, 3)  #= Đủ các phần mới step một lần  #: Bước một lần: w = {w}. {"Khớp với gradient cả batch." if abs(g - that) < 0.01 else f"Lệch so với {that}: " + ("quên chia nên gradient to gấp " + str(so_phan) + " lần." if not chia else "phần cuối ít mẫu hơn mà được tính ngang hàng.")}
    return w
:::

Mẫu "phần cuối bị lẻ" là một lỗi thật từng nằm trong nhiều thư viện lớn: phải chia theo **số mẫu**, không chia theo số phần.

# 5. Tự code: tích lũy đúng
> Kết quả phải bằng đúng khi chạy cả batch, kể cả khi phần cuối bị lẻ.

:::code tich-luy-gradient
:::

# 6. Trong AI: số 16 bit mất gì
> Chạy ngay ở đây bằng NumPy.

:::chay so_16_bit.py
import numpy as np
print("gradient 1e-8 ở float16:", np.float16(1e-8))  #: Quá nhỏ, bị làm tròn thành 0. Gradient này coi như mất.
to = np.float16(1e-8 * 65536)  #: Nhân lên trước rồi mới cất vào 16 bit.
print("nhân loss với 65536 trước:", to, "rồi chia lại:", float(to) / 65536)  #: Chia lại ở 32 bit thì vẫn còn. Đó là *loss scaling*.
print("1 + 0.0001 ở float16:", np.float16(1) + np.float16(0.0001))  #: Quanh số 1, float16 chỉ phân biệt được cỡ 0,001. Cộng số nhỏ hơn thì không nhúc nhích.
w16, w32 = np.float16(1), np.float32(1)
for _ in range(10_000):  #: Mười nghìn bước chỉnh, mỗi bước 0,00001. Đáng ra phải giảm được 0,1.
    w16 = np.float16(w16 - np.float16(1e-5))
    w32 = np.float32(w32 - np.float32(1e-5))
print("sau 10 000 bước nhỏ: float16 =", w16, " float32 =", round(float(w32), 3))  #: Bản 16 bit đứng yên hoàn toàn. Vì vậy phải giữ một bản trọng số 32 bit.
a = np.random.default_rng(0).normal(size=(200, 200))
a16 = a.astype(np.float16)
print("sai số khi nhân ma trận bằng float16:", f"{np.abs(a16 @ a16 - a @ a).max():.3f}")  #: Còn phép nhân thì sai số nhỏ, chấp nhận được. Nên người ta tính bằng 16 bit, cất bằng 32 bit.
:::

Dòng thứ tư là lý do phải giữ bản trọng số 32 bit: bước chỉnh quá nhỏ so với trọng số thì cộng vào không thay đổi gì.

# 7. Lỗi hay gặp
> Hai lỗi làm chậm mà không ai báo cho bạn.

:::hoi loi-1 tay
Đo thời gian một phép nhân trên GPU bằng `time.time()` ra 0,02 mili giây. Vì sao con số này sai?
- [x] GPU chạy bất đồng bộ, lệnh trả về ngay khi mới **giao việc** :: Phải gọi `torch.cuda.synchronize()` trước khi bấm giờ ở cả hai đầu. Tương tự bài Asyncio: giao việc xong chưa phải là làm xong.
- [ ] Đồng hồ của Python kém chính xác, không đo được dưới một mili giây :: Đủ chính xác tới micro giây.
- [ ] GPU nhanh thật :: Chưa chắc, chưa đo được.
:::

:::hoi loi-2 tay
In `loss.item()` ở **mọi** bước làm train chậm hẳn. Vì sao?
- [ ] `print` là lệnh rất chậm, in một dòng lâu hơn cả một bước train :: Chỉ một phần nhỏ.
- [x] `.item()` bắt CPU chờ GPU làm xong mọi việc đang xếp hàng :: Mất đi việc hai bên làm gối nhau. In mỗi 50 bước là đủ.
- [ ] Loss tốn bộ nhớ :: Một con số thì không đáng kể.
:::

# 8. Bài tập
> Bài đầu là phép tính bạn sẽ làm trước khi thuê GPU.

:::baitap uoc-luong-bo-nho loss-scaler nghen-o-dau
:::

# 9. Kiểm tra
> Nhớ bếp và người chạy bàn.

:::giaithich giai-thich
Bạn cần batch 256 nhưng GPU chỉ chứa nổi 64. Làm thế nào, và vì sao kết quả như nhau?
- Chia thành 4 phần 64, chạy xuôi và ngược từng phần.
- Gradient tự cộng dồn, loss mỗi phần chia cho 4 để ra trung bình.
- Chỉ gọi step và zero_grad sau đủ 4 phần.
- Gradient của trung bình bằng trung bình các gradient, nên giống hệt batch 256. Riêng BatchNorm thì khác vì nó tính theo từng phần.
:::

:::hoi kt-1 tay
GPU chỉ bận 25%, bộ nhớ còn trống nhiều. Làm gì trước?
- [ ] Mua GPU mạnh hơn, vì cái đang dùng không theo kịp :: Nó còn đang ngồi chờ.
- [x] Tăng batch và số worker đọc dữ liệu :: GPU đang chờ dữ liệu. Đổi sang GPU nhanh hơn thì nó chỉ chờ nhanh hơn.
- [ ] Giảm số lớp :: GPU sẽ càng rảnh.
:::
