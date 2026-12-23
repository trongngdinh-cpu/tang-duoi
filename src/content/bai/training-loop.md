---
title: Vòng lặp train và checklist gỡ lỗi
phase: 6
order: 6
summary: Năm dòng lặp đi lặp lại, và cách tìm ra vì sao mạng không học khi không có lỗi nào hiện lên.
pattern: khám theo thứ tự, từ đơn giản tới phức tạp
needs: [pytorch-co-ban, chia-tap]
mainTask: vong-lap-train
lab:
  id: training-loop
  title: Quên zero_grad thì sao
  text: Một tham số, một parabol. Bật tắt từng dòng của vòng lặp để thấy nó hỏng thế nào.
videos:
  - "jF43_wj_DCQ | Training with PyTorch | PyTorch Foundation | Cả video | Vòng lặp train do chính nhóm PyTorch trình bày. | Quên zero_grad thì gradient ra sao?"
sources:
  - "A Recipe for Training Neural Networks | https://karpathy.github.io/2019/04/25/recipe/ | Quy trình train và gỡ lỗi của Andrej Karpathy"
  - "PyTorch, Optimizing Model Parameters | https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html | Vòng lặp chuẩn trong tài liệu chính thức"
---

# 1. Mạng không học, không lỗi nào hiện ra
> Chương trình thường hỏng thì báo lỗi. Mạng neural hỏng thì vẫn chạy, chỉ kém đi.

:::hoi doan-1 tay
Bài toán 10 lớp, vừa khởi tạo xong, loss bước đầu in ra 28,7. Kết luận?
- [ ] Bình thường, mới bắt đầu thì loss phải cao, train vài epoch là xuống thôi :: Có một con số chuẩn cho lúc mới bắt đầu.
- [x] Có gì đó sai: mạng chưa học gì thì loss phải gần ln 10 ≈ 2,3 :: 28,7 nghĩa là nó đang **rất tự tin và rất sai**. Thường do trọng số lớp cuối quá lớn hoặc dữ liệu chưa chuẩn hóa.
- [ ] Learning rate quá lớn :: Chưa bước bước nào thì learning rate chưa tham gia.
:::

:::hoi nhac-1 tay
Nhắc bài Chia tập. Chọn epoch tốt nhất dựa trên tập nào?
- [ ] Train :: Loss train luôn giảm, epoch cuối luôn "tốt nhất".
- [x] Validation :: Rồi chấm trên test đúng một lần ở cuối.
- [ ] Test :: Chọn bằng test là đã dùng test để học.
:::

# 2. Bác sĩ khám bệnh
> Không ai mổ ngay. Đo nhiệt độ, huyết áp trước.

Người mới thấy loss không giảm thì đổi learning rate, thêm lớp, đổi optimizer, hết cả tối. Người có kinh nghiệm khám theo thứ tự, mỗi bước loại được một nhóm nguyên nhân, và bước rẻ nhất làm trước.

# 3. Năm dòng và bảy phép khám
> Năm dòng này nằm trong mọi dự án, từ MNIST tới GPT.

## Từ vựng

- **Batch**: một nhóm mẫu được xử lý cùng lúc, thường 32 tới 256.
- **Bước** (*step, iteration*): một lần chỉnh trọng số, ứng với một batch.
- **Epoch**: một lượt đi hết dữ liệu. 1000 mẫu, batch 100 thì một epoch có 10 bước.
- **Loader**: thứ chia dữ liệu thành batch và xáo trộn mỗi epoch.
- **Checkpoint**: bản lưu trọng số ra file, để dùng lại hoặc chạy tiếp.
- **Early stopping**: dừng khi loss trên val không giảm nữa sau vài epoch. Số epoch chịu chờ gọi là **patience**.

**Vì sao loss lúc đầu là $\ln K$?** Model chưa học gì thì chia đều xác suất cho $K$ lớp, mỗi lớp $1/K$. Loss là $-\ln(1/K) = \ln K$. Có 10 lớp thì 2,30. Nếu mới bắt đầu mà loss là 15, nghĩa là khởi tạo hoặc dữ liệu đầu vào có gì đó sai.

:::chay hoc_thuoc_mot_batch.py
import numpy as np
r = np.random.default_rng(0)
X, y = r.normal(size=(32, 20)), r.integers(0, 10, 32)  #: 32 mẫu, nhãn hoàn toàn ngẫu nhiên. Không có gì để hiểu, chỉ có thể học thuộc.
W1, W2 = r.normal(0, 0.3, (20, 64)), r.normal(0, 0.01, (64, 10))  #: Lớp cuối khởi tạo rất nhỏ, để lúc đầu các lớp gần như bằng điểm nhau.
for buoc in range(601):
    h = np.maximum(X @ W1, 0)
    s = h @ W2
    p = np.exp(s - s.max(1, keepdims=True))
    p /= p.sum(1, keepdims=True)
    if buoc % 200 == 0:
        print(buoc, round(float(-np.log(p[range(32), y]).mean()), 3))  #: Dòng đầu phải gần 2,30. Dòng cuối phải gần 0. Đủ cả hai thì code đi ngược gần như chắc chắn đúng.
    p[range(32), y] -= 1
    p /= 32
    g2, g1 = h.T @ p, X.T @ ((p @ W2.T) * (h > 0))
    W2 -= 0.5 * g2
    W1 -= 0.5 * g1
:::

Phép thử "học thuộc một batch" rẻ và mạnh: nếu mạng không nhớ nổi 32 mẫu thì đừng mong nó học được 32 nghìn mẫu.


```python
for xb, yb in loader:
    opt.zero_grad()          # xóa gradient cũ
    loss = ham(model(xb), yb)  # xuôi
    loss.backward()          # ngược
    opt.step()               # chỉnh
```

**Khám theo thứ tự:**

1. **Nhìn dữ liệu.** In vài mẫu cùng nhãn, đúng lúc nó đi vào model.
2. **Loss lúc đầu.** Phân $K$ lớp thì gần $\ln K$.
3. **Học thuộc một batch.** 32 mẫu, vài trăm bước, loss phải về gần 0. Không được thì code sai, đừng train tiếp.
4. **Learning rate.** Thử 1e-4, 1e-3, 1e-2, mỗi cái 100 bước.
5. **Train tốt, val kém**: overfit. Thêm dữ liệu, augmentation, dropout, weight decay.
6. **Train cũng kém**: underfit. Mạng lớn hơn, train lâu hơn.
7. **So với baseline** và ghi lại mọi lần chạy.

**`train()` và `eval()`** không train gì cả. Chúng chỉ gạt một công tắc cho dropout và batch norm. Quên `eval()` khi chấm thì điểm nhảy lung tung.

:::hoi vi-sao tay
Phép khám số 3 cố tình overfit 32 mẫu. Để làm gì?
- [ ] Để model giỏi hơn trên 32 mẫu khó nhất, rồi mới chuyển sang phần dữ liệu còn lại :: Model này sẽ bị vứt đi.
- [x] Để chứng minh đường đi từ dữ liệu tới gradient tới trọng số không bị đứt ở đâu :: Mạng nào cũng đủ sức thuộc lòng 32 mẫu. Không thuộc được thì lỗi nằm ở code, không phải ở dữ liệu.
- [ ] Để đo độ chính xác :: Độ chính xác trên 32 mẫu đã thuộc không nói lên gì.
:::

# 4. Quên một dòng
> Tìm đáy của (w - 3)². Bỏ `zero_grad` thì gradient cũ cứ dồn lại.

:::thuat khoa=vong-lap-train
## Vòng lặp train một tham số
goi: train(w, lr, xoa)
nhap: w = -2 :: Trọng số ban đầu
nhap: lr = 0.1 :: Learning rate
nhap: xoa = 1 :: Có gọi zero_grad không (1 có, 0 không)
mau: Quên zero_grad | xoa=0
mau: Learning rate quá lớn | lr=1.05
mau: Learning rate quá nhỏ | lr=0.01
kiem: abs(w) <= 10 and 0 < lr <= 1.2 and xoa in (0, 1) :: w từ -10 tới 10, learning rate tới 1,2.
ve: duong {"w": duong_w, "đáy": [3] * max(2, len(duong_w))} | ten=w sau từng bước, đáy ở 3
ve: duong {"loss": losses} | ten=Loss
ve: tu {"w": w, "w.grad": g} | ten=Trạng thái
bien: buoc, loss
---
#%%
def train(w, lr, xoa):
    g, loss, buoc, losses, duong_w = 0, None, 0, [], [w]
    for buoc in range(1, 13):  #= Lặp qua từng batch
        if xoa:
            g = 0  #= zero_grad: xóa gradient cũ  #: Bước {buoc}: xóa gradient về 0.
        loss = round((w - 3) ** 2, 3)
        losses.append(loss)  #= Xuôi: tính loss  #: w = {w}, loss = {loss}.
        g = round(g + 2 * (w - 3), 3)  #= backward: gradient mới được CỘNG vào chỗ cũ  #: Gradient mới là {round(2 * (w - 3), 3)}, cộng vào thành {g}.{"" if xoa or buoc == 1 else " Phần thừa là của các bước trước."}
        w = round(w - lr * g, 3)
        duong_w.append(w)  #= step: chỉnh trọng số  #: w chuyển tới {w}.
    return w  #: Sau 12 bước w = {w}, {"đã tới gần đáy" if abs(w - 3) < 0.5 else "chưa tới được đáy ở 3"}.
:::

# 5. Tự code: vòng lặp đầy đủ
> Có early stopping và giữ lại bản tốt nhất.

:::code vong-lap-train
:::

# 6. Trong AI: train thật bằng PyTorch
> Đủ các phép khám, early stopping, lưu và nạp lại.

:::notebook training-loop
:::

# 7. Lỗi hay gặp
> Đọc bệnh từ đường loss.

:::hoi loi-1 tay
Loss thành `nan` ở bước 40. Nguyên nhân thường gặp nhất?
- [ ] Dữ liệu quá ít, tới bước 40 thì hết mẫu nên không còn gì để tính :: Ít dữ liệu thì overfit, không ra nan.
- [x] Learning rate quá lớn làm trọng số nổ tung, hoặc log của 0 :: Giảm learning rate mười lần, thêm gradient clipping, và kiểm tra dữ liệu có sẵn nan không.
- [ ] Quên `eval()` :: Không gây nan.
:::

:::hoi loi-2
Tính loss trung bình của epoch bằng cách lấy trung bình các batch. In ra gì?
```
loss = [1.0, 1.0, 4.0]   # loss trung bình của từng batch
so = [32, 32, 4]         # batch cuối chỉ có 4 mẫu
print(sum(loss) / 3, round(sum(a * b for a, b in zip(loss, so)) / 68, 2))
```
- [ ] 2.0 2.0 :: Batch cuối nhỏ hơn hẳn.
- [x] 2.0 1.18 :: Batch cuối ít mẫu mà được tính ngang hàng thì kéo lệch con số. Phải nhân với số mẫu.
- [ ] 1.18 2.0 :: Ngược thứ tự.
:::

# 8. Bài tập
> Bài cuối là một "bác sĩ" đọc đường loss.

:::baitap dataloader do-learning-rate kham-loss
:::

## Làm thêm trên máy: PyTorch thật

Trình duyệt không chạy được PyTorch, nên bài này làm trên máy bạn hoặc trên Colab, không cần GPU. Bạn viết vòng lặp train có AdamW, đo val đúng cách, early stopping và lấy lại bản tốt nhất.

1. Tải repo về: `git clone https://github.com/trongngdinh-cpu/tang-duoi`, rồi vào thư mục `bai-tap-pytorch`.
2. Cài: `pip install torch pytest numpy`.
3. Mở [bt02_train.py](https://github.com/trongngdinh-cpu/tang-duoi/blob/main/bai-tap-pytorch/bt02_train.py), thay từng chỗ `raise NotImplementedError`.
4. Chấm: `pytest tests/test_bt02.py -q`. Test đỏ sẽ nói sai ở đâu bằng tiếng Việt.

Lời giải nằm ở thư mục `loi_giai`. Thử thật ít nhất hai lần rồi hãy mở.

# 9. Kiểm tra
> Giải thích như đang hướng dẫn một người bạn vừa bỏ cuộc vì loss không giảm.

:::giaithich giai-thich
Loss của bạn mình đứng im. Bạn sẽ bảo bạn ấy kiểm tra những gì, theo thứ tự nào, vì sao?
- Nhìn dữ liệu và nhãn ngay trước khi vào model.
- So loss lúc đầu với ln của số lớp.
- Thử học thuộc một batch nhỏ, không được thì lỗi ở code.
- Rồi mới thử vài learning rate và nghĩ tới kiến trúc.
:::

:::hoi kt-1 tay
Early stopping với kiên nhẫn 3. Loss val: 5, 4, 3, 3,5, 3,2, 3,1. Dừng sau epoch thứ mấy, dùng bản nào?
- [x] Dừng sau epoch 6, dùng bản của epoch 3 :: Ba epoch liền không tốt hơn 3. Bản cuối cùng không phải bản tốt nhất.
- [ ] Dừng sau epoch 4, dùng bản epoch 4 :: Còn phải kiên nhẫn thêm hai epoch.
- [ ] Không dừng :: Đã ba lần liền không phá được mốc 3.
:::
