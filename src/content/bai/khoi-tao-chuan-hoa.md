---
title: Khởi tạo và chuẩn hóa
phase: 6
order: 7
summary: Giữ tín hiệu không tắt cũng không nổ khi đi qua hàng chục lớp. He init, BatchNorm, LayerNorm.
pattern: giữ độ lệch chuẩn quanh 1 ở mọi lớp
needs: [training-loop, phan-phoi]
mainTask: batchnorm
lab:
  id: khoi-tao-chuan-hoa
  title: Tín hiệu qua 12 lớp
  text: Đổi hệ số khởi tạo một chút, tín hiệu tắt hẳn hoặc nổ tung.
videos:
  - "P6sfmUTpUmc | Building makemore Part 3 - Activations & Gradients, BatchNorm | Andrej Karpathy | Từ đầu tới hết phần BatchNorm | Nhìn histogram của từng lớp để biết mạng khỏe hay ốm. | Loss lúc đầu bằng 27 nói lên điều gì?"
sources:
  - "Delving Deep into Rectifiers | https://arxiv.org/abs/1502.01852 | Khởi tạo He cho ReLU"
  - "Batch Normalization | https://arxiv.org/abs/1502.03167 | Bài báo BatchNorm"
  - "Layer Normalization | https://arxiv.org/abs/1607.06450 | Bài báo LayerNorm"
---

# 1. Trò truyền tin
> Mười hai người đứng thành hàng, mỗi người nói lại to gấp rưỡi.

:::hoi doan-1 tay
Người đầu nói 50 decibel. Mỗi người khuếch đại âm thanh 1,5 lần. Sau 12 người thì to gấp bao nhiêu?
- [ ] Khoảng 18 lần :: Đó là cộng. Ở đây là nhân dồn.
- [x] Khoảng 130 lần :: 1,5¹² ≈ 130. Nếu mỗi người nói nhỏ còn 0,7 thì cuối hàng chỉ còn 1,4%.
- [ ] 1,5 lần :: Đó mới là một người.
:::

:::hoi nhac-1 tay
Nhắc bài Phân phối. Cộng 100 số độc lập, mỗi số có phương sai 1. Phương sai của tổng?
- [ ] 1 :: Phương sai của các số độc lập thì cộng lại.
- [x] 100 :: Độ lệch chuẩn là 10. Vì vậy muốn tổng có phương sai 1 thì mỗi trọng số phải nhỏ đi √100 lần.
- [ ] 10 000 :: Đó là khi nhân hằng số 100.
:::

# 2. Nút âm lượng ở mỗi trạm
> Có hai cách: đặt âm lượng đúng từ đầu, hoặc gắn cho mỗi trạm một bộ tự chỉnh.

**Khởi tạo** là đặt nút đúng từ đầu. Nhưng khi train thì trọng số thay đổi, nút lại lệch.

**Chuẩn hóa** là bộ tự chỉnh: nghe xem đang to hay nhỏ, đưa về mức chuẩn, rồi mới nói tiếp. Lúc nào cũng đúng, bất kể trọng số ra sao.

# 3. Công thức
> Mỗi thứ một dòng.

## Vì sao tín hiệu nổ hoặc tắt

Một neuron cộng $n$ số ngẫu nhiên, mỗi số có độ lệch chuẩn 1. Tổng của chúng có độ lệch chuẩn $\sqrt{n}$, không phải $n$, vì số dương số âm bù trừ bớt.

Mạng rộng 100: qua một lớp, tín hiệu to lên **10 lần**. Qua 10 lớp, to lên $10^{10}$ lần. Nếu chia trọng số cho 100 thay vì cho 10 thì ngược lại, qua 10 lớp còn $10^{-10}$. Chia đúng cho $\sqrt{100} = 10$ thì giữ nguyên cỡ.

:::chay qua_cac_lop.py
import numpy as np
r = np.random.default_rng(0)
n = 100
for ten, co in [("để nguyên 1", 1.0), ("chia cho n", 1 / n), ("chia cho căn n", 1 / n ** 0.5)]:
    h = r.normal(size=(200, n))
    for _ in range(10):  #: Mười lớp tuyến tính nối nhau, chưa có hàm kích hoạt cho dễ thấy.
        h = h @ r.normal(0, co, (n, n))
    print(f"{ten:16} sau 10 lớp, độ lệch chuẩn = {h.std():.1e}")  #: Một cái nổ, một cái tắt, một cái giữ được cỡ ban đầu.
:::

ReLU tắt đi phần âm, tức là mất khoảng một nửa năng lượng mỗi lớp, nên phải nhân thêm $\sqrt 2$. Đó là toàn bộ sự khác nhau giữa Xavier và He.


Một neuron cộng $n$ đầu vào. Muốn đầu ra có cùng độ lệch chuẩn với đầu vào:

$$
\text{Xavier: } \sigma_W = \frac{1}{\sqrt{n}} \qquad \text{He: } \sigma_W = \sqrt{\frac{2}{n}}
$$

$\sigma_W$ là độ lệch chuẩn dùng để bốc trọng số ngẫu nhiên lúc đầu. He dành cho ReLU: nó tắt một nửa số neuron nên phải bù bằng số 2.

**Chuẩn hóa**, với $\mu$ và $\sigma$ tính từ dữ liệu, $\gamma$ và $\beta$ là tham số học được:

$$
\hat x = \frac{x - \mu}{\sqrt{\sigma^2 + \epsilon}} \qquad y = \gamma \hat x + \beta
$$

BatchNorm và LayerNorm chỉ khác nhau ở **tính $\mu$, $\sigma$ theo chiều nào** trên bảng (mẫu × đặc trưng):

| | Tính theo | Khi chạy thật |
| --- | --- | --- |
| BatchNorm | từng cột, qua các mẫu trong batch | dùng trung bình tích lũy lúc train |
| LayerNorm | từng hàng, trong một mẫu | như lúc train |
| RMSNorm | từng hàng, không trừ trung bình | như lúc train |

LLM dùng LayerNorm hoặc RMSNorm: kết quả của một câu không được phụ thuộc vào các câu khác trong batch, và batch bằng 1 vẫn phải chạy được.

:::hoi vi-sao tay
Chuẩn hóa xong rồi lại nhân γ cộng β. Chẳng phải làm hỏng công sức vừa rồi sao?
- [ ] Đúng là thừa, giữ lại chỉ vì công thức gốc viết như vậy :: Nó có ích.
- [x] Để mạng tự chọn mức phù hợp, kể cả bỏ chuẩn hóa nếu cần :: Khác biệt là: giờ độ lớn do **hai con số** điều khiển, thay vì bị cả đống trọng số phía trước đẩy qua đẩy lại.
- [ ] Để tránh chia cho 0 :: Việc đó là của ε.
:::

# 4. Độ lệch chuẩn qua từng lớp
> Mạng ReLU rộng 24, sâu 12 lớp. Hệ số 1,41 là He.

:::thuat
## Tín hiệu đi qua các lớp
goi: di_qua(he_so, chuan_hoa)
nhap: he_so = 1 :: Độ lệch chuẩn của trọng số × √n
nhap: chuan_hoa = 0 :: Chuẩn hóa sau mỗi lớp (0 hoặc 1)
mau: He, căn bậc hai của 2 | he_so=1.41
mau: Quá lớn | he_so=2.5
mau: Quá lớn nhưng có chuẩn hóa | he_so=2.5 | chuan_hoa=1
kiem: 0 < he_so <= 4 and chuan_hoa in (0, 1) :: Hệ số tới 4, chuẩn hóa là 0 hoặc 1.
ve: duong {"log10 độ lệch chuẩn": logs, "mức khỏe": [0] * max(2, len(logs))} | ten=0 là vừa, âm là tắt dần, dương là nổ
ve: cot [round(v, 2) for v in h[:12]] | ten=12 neuron đầu của lớp đang xét
bien: lop, do_lech
---
import random
from math import log10
#%%
def di_qua(he_so, chuan_hoa):
    r, n = random.Random(3), 24
    lech = lambda v: (sum(x * x for x in v) / len(v)) ** 0.5
    h = [r.gauss(0, 1) for _ in range(n)]
    do_lech, lop = round(lech(h), 3), 0
    logs = [round(log10(max(do_lech, 1e-9)), 2)]
    for lop in range(1, 13):  #= Qua từng lớp
        W = [[r.gauss(0, he_so / n ** 0.5) for _ in range(n)] for _ in range(n)]
        h = [max(0, sum(w * x for w, x in zip(ws, h))) for ws in W]  #= Nhân với trọng số ngẫu nhiên, qua ReLU  #: Lớp {lop}: nhân với trọng số cỡ {he_so}/√24, qua ReLU. Độ lớn trung bình còn {lech(h):.3g}.
        if chuan_hoa:
            k = lech(h) or 1
            h = [x / k for x in h]  #= Chuẩn hóa: chia cho độ lớn của chính nó  #: Chuẩn hóa: chia cho {k:.3g}, độ lớn về lại 1.
        do_lech = float(f"{lech(h):.3g}")
        logs.append(round(log10(max(do_lech, 1e-9)), 2))
    return do_lech  #: Sau 12 lớp độ lớn là {do_lech}. {"Vẫn khỏe." if 0.2 < do_lech < 5 else "Tín hiệu đã tắt, gradient cũng vậy." if do_lech < 1 else "Đang nổ, vài lớp nữa là inf."}
:::

# 5. Tự code: BatchNorm
> Khó nhất là phần khác nhau giữa train và eval.

:::code batchnorm
:::

# 6. Trong AI: chuẩn hóa cứu một khởi tạo tệ
> Cùng mạng 8 lớp, cùng khởi tạo sai, chỉ thêm một dòng chuẩn hóa.

:::chay co_va_khong_chuan_hoa.py
import numpy as np
def train(chuan, he_so, buoc=300):
    r = np.random.default_rng(0)
    n = 32
    X = r.normal(size=(128, n))
    y = np.sin(X[:, :1]) + X[:, 1:2] * X[:, 2:3]  #: Hàm cần học, chỉ dùng 3 cột đầu.
    W = [r.normal(0, he_so / n ** 0.5, (n, n)) for _ in range(7)]  #: `he_so` 1.41 là khởi tạo He. 0.5 là khởi tạo **quá nhỏ**, cố tình làm sai.
    W.append(r.normal(0, 0.1, (n, 1)))
    loss = []
    for _ in range(buoc):
        h, nho = X, []
        for w in W[:-1]:
            z = h @ w
            k = np.sqrt((z ** 2).mean(1, keepdims=True)) + 1e-5 if chuan else 1.0  #: RMSNorm: đo độ lớn của từng hàng.
            nho.append((h, z / k, k))
            h = np.maximum(z / k, 0)  #: Chia cho độ lớn đó, nên lớp nào nhận vào cũng là tín hiệu cỡ 1.
        e = h @ W[-1] - y
        loss.append((e ** 2).mean())
        G = 2 * e / len(X)
        gW = [h.T @ G]
        G = G @ W[-1].T
        for (vao, z, k), w in zip(nho[::-1], W[-2::-1]):  #: Đi ngược qua từng lớp.
            G = G * (z > 0)
            if chuan:
                G = G - z * (G * z).mean(1, keepdims=True)  #: Đạo hàm của phép chuẩn hóa: bỏ phần gradient chỉ muốn phóng to cả hàng, vì chuẩn hóa sẽ xóa mất nó.
            G = G / k
            gW.append(vao.T @ G)
            G = G @ w.T
        for w, g in zip(W, gW[::-1]):
            w -= 0.05 * g
    return loss
for he_so in (0.5, 1.41):
    for chuan in (False, True):
        l = train(chuan, he_so)
        print(f"hệ số {he_so:4}, chuẩn hóa {str(chuan):5}: loss {l[0]:.3f} → {l[-1]:.3f}")  #: Khởi tạo sai mà không chuẩn hóa thì loss đứng yên. Thêm chuẩn hóa thì học được như thường.
:::

# 7. Lỗi hay gặp
> BatchNorm là lớp gây ra nhiều lỗi khó hiểu nhất.

:::hoi loi-1 tay
Model có BatchNorm. Chấm từng ảnh một (batch bằng 1) mà quên `eval()`. Hậu quả?
- [x] Mọi đặc trưng thành 0, model đoán lung tung :: Một mẫu thì trung bình chính là nó, trừ đi còn 0. PyTorch báo lỗi trong trường hợp này, nhưng batch bằng 2 thì im lặng cho kết quả sai.
- [ ] Chỉ chạy chậm hơn, vì phải tính trung bình cho từng ảnh một :: Kết quả sai hẳn.
- [ ] Không sao :: Chế độ train dùng số liệu của batch hiện tại.
:::

:::hoi loi-2
Đặt BatchNorm ngay sau `Linear` có độ lệch b. In ra gì?
```
import numpy as np
z = np.array([1.0, 2.0, 3.0])
chuan = lambda v: (v - v.mean()) / v.std()
print(np.allclose(chuan(z), chuan(z + 100)))
```
- [x] True :: Trừ trung bình xóa sạch mọi hằng số cộng vào. Độ lệch b trước BatchNorm là thừa, nên người ta viết `bias=False`.
- [ ] False :: Cộng 100 thì trung bình cũng tăng 100.
- [ ] Báo lỗi :: Hai mảng cùng shape.
:::

# 8. Bài tập
> Bài cuối khó: đi ngược qua BatchNorm.

:::baitap do-lech-khoi-tao layernorm batchnorm-nguoc
:::

# 9. Kiểm tra
> Nhớ trò truyền tin.

:::giaithich giai-thich
BatchNorm và LayerNorm khác nhau ở đâu? Vì sao LLM chọn LayerNorm?
- Cả hai đưa số liệu về trung bình 0, độ lệch 1, rồi nhân γ cộng β học được.
- BatchNorm tính theo từng đặc trưng, qua các mẫu trong batch. LayerNorm tính trong từng mẫu.
- BatchNorm phải dùng số liệu tích lũy khi chạy thật nên train và eval khác nhau.
- LayerNorm không phụ thuộc mẫu khác nên hợp với câu dài ngắn khác nhau và batch bằng 1.
:::

:::hoi kt-1 tay
Lớp ReLU có 200 đầu vào. Độ lệch chuẩn khởi tạo theo He?
- [x] 0,1 :: √(2/200) = 0,1.
- [ ] 0,07 :: Đó là 1/√200, công thức Xavier.
- [ ] 1 :: Tín hiệu sẽ nổ rất nhanh.
:::
