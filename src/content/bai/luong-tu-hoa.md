---
title: Lượng tử hóa, nén mô hình
phase: 7
order: 15
summary: Từ 32 bit xuống 4 bit mà vẫn nói chuyện được. Chạy LLM trên laptop nhờ làm tròn có tính toán.
pattern: chia cho một hệ số, làm tròn, nhớ hệ số
needs: [lora, nhi-phan]
mainTask: luong-tu-int8
lab:
  id: luong-tu-hoa
  title: Làm tròn vào các nấc
  text: Giảm số bit, xem các con số bị kéo về nấc gần nhất và sai số tăng ra sao.
videos:
  - "0VdNflU08yA | Quantization explained with PyTorch - Post-Training Quantization, Quantization-Aware Training | Umar Jamil | Cả video | Tính scale và zero point bằng tay rồi mới viết code. | Một giá trị quá lớn làm hỏng các giá trị còn lại thế nào?"
sources:
  - "LLM.int8(), 8-bit Matrix Multiplication for Transformers | https://arxiv.org/abs/2208.07339 | Vì sao vài cột ngoại lai làm hỏng cả ma trận"
  - "GPTQ, Accurate Post-Training Quantization | https://arxiv.org/abs/2210.17323 | Làm tròn thông minh hơn"
---

# 1. Mô hình trong trang web này
> Mini GPT làm thơ Kiều có 352 896 tham số, mà file tải về chỉ khoảng nửa MB.

:::hoi doan-1 tay
Lưu bằng float32 thì cần bao nhiêu?
- [ ] 0,35 MB :: Mỗi số cần nhiều hơn một byte.
- [x] 1,4 MB :: 4 byte mỗi số. Trang này lưu mỗi số bằng **1 byte**. Loss trên tập val đổi từ 1,515 thành 1,518. Bạn không thể nhận ra khác biệt.
- [ ] 3,5 MB :: Đó là 10 byte mỗi số.
:::

:::hoi nhac-1 tay
Nhắc bài Nhị phân. 4 bit biểu diễn được bao nhiêu giá trị?
- [ ] 4 :: Số giá trị là 2 mũ số bit.
- [x] 16 :: Từ -8 tới 7 nếu có dấu. Cả LLM viết bằng 16 nấc, nghe không tưởng nhưng chạy được.
- [ ] 256 :: Đó là 8 bit.
:::

# 2. Thước kẻ vạch thưa
> Đo chiều cao bằng thước chỉ có vạch xăng-ti-mét. Đủ để may áo.

Vạch thưa thì mỗi lần đo sai tối đa nửa vạch. Cộng nghìn số đo lại, lỗi trên lỗi dưới bù nhau gần hết. Mạng neural là những tổng rất dài như vậy, nên chịu được làm tròn.

Vấn đề chỉ xuất hiện khi có một người cao 30 mét. Thước phải dài tới 30 mét, vạch phải thưa ra, và mọi người bình thường đều bị đo thành "khoảng 2 mét".

# 3. Hai dòng
> Hệ số và làm tròn.

## Tính tay một lần

Bốn trọng số: 0,9 / −0,35 / 0,1 / 0,02. Nén xuống **4 bit có dấu**, tức là chỉ được dùng các số nguyên từ −7 tới 7.

1. Hệ số: $s = 0{,}9 / 7 = 0{,}129$.
2. Chia rồi làm tròn: 7 / −3 / 1 / 0.
3. Dùng lại, nhân với $s$: 0,90 / −0,39 / 0,13 / **0**.

Số 0,02 biến mất, vì nó nhỏ hơn nửa nấc. Tổng cộng cất 4 số 4 bit và một hệ số, thay vì 4 số 32 bit.

**Có một số ngoại lai thì sao?** Thêm số 9 vào nhóm: $s = 9/7 = 1{,}29$. Giờ bốn số cũ thành 1 / 0 / 0 / 0. Gần như mất sạch, chỉ vì **một** số to. Đó là lý do người ta chia thành nhiều nhóm nhỏ, mỗi nhóm một hệ số.


Đối xứng, $b$ bit có dấu, giá trị lớn nhất $q = 2^{b-1} - 1$ (8 bit là 127):

$$
s = \frac{\max |w|}{q} \qquad \hat w = \text{round}\!\left(\frac{w}{s}\right)
$$

Dùng lại: $w \approx s \cdot \hat w$, sai tối đa $s / 2$.

**Mỗi nhóm một hệ số.** Một số ngoại lai chỉ làm hỏng nhóm của nó:

- Cả ma trận chung một $s$: tệ nhất.
- Mỗi hàng một $s$: đủ tốt cho 8 bit. Mini GPT trong trang này dùng cách đó.
- Mỗi 32 hoặc 64 số một $s$: cần cho 4 bit.

Tốn thêm chút ít: 64 số 4 bit kèm một hệ số 16 bit là 4,25 bit mỗi số.

**Mất bao nhiêu chất lượng?** Kinh nghiệm chung, luôn phải đo lại trên việc của bạn:

| Số bit | Model 7 tỉ | Chất lượng |
| --- | --- | --- |
| 16 | 14 GB | gốc |
| 8 | 7 GB | gần như không đổi |
| 4 | khoảng 4 GB | giảm nhẹ, thường chấp nhận được |
| 2 | khoảng 2 GB | giảm rõ |

**Vì sao chạy nhanh hơn?** Nhớ bài KV cache: tốc độ sinh chữ bị chặn bởi việc **đọc trọng số từ bộ nhớ**. Trọng số nhỏ đi 4 lần thì đọc nhanh hơn gần 4 lần.

:::hoi vi-sao tay
Người ta thường nén trọng số xuống 4 bit nhưng để các giá trị trung gian ở 16 bit. Vì sao?
- [x] Trọng số biết trước nên chọn hệ số rất kỹ được, còn giá trị trung gian đổi theo từng câu và hay có số ngoại lai :: Thêm nữa, trọng số mới là thứ chiếm bộ nhớ.
- [ ] Giá trị trung gian là số nguyên sẵn :: Chúng là số thực.
- [ ] Vì phép nhân hai số 4 bit luôn cho kết quả sai, nên ít nhất một trong hai bên phải giữ ở 16 bit thì model mới trả lời đúng được :: Nhân được sau khi đổi lại.
:::

# 4. Kéo về nấc gần nhất
> Chọn số bit rồi xem từng con số đi đâu.

:::thuat khoa=luong-tu-int8
## Làm tròn vào nấc
goi: nen(w, bit)
nhap: w = [0.8, -0.31, 0.05, 0.42, -0.77, 0.12] :: Các trọng số
nhap: bit = 4 :: Số bit
mau: 2 bit | bit=2
mau: 8 bit | bit=8
mau: Có một số ngoại lai | w=[0.8, -0.31, 0.05, 0.42, -0.77, 9]
kiem: 1 <= len(w) <= 10 and 2 <= bit <= 8 and max(map(abs, w)) > 0 :: Tới 10 số không cùng bằng 0, 2 tới 8 bit.
ve: cot w | sang=[i] if i is not None else [] | ten=Trọng số gốc
ve: day nguyen | sang=[i] if i is not None else [] | ten=Số nguyên được lưu
ve: cot lai | sang=[i] if i is not None else [] | ten=Đổi ngược lại
bien: he_so, sai_lon_nhat
---
#%%
def nen(w, bit):
    nguyen, lai, i, sai_lon_nhat = [], [], None, 0
    q = 2 ** (bit - 1) - 1
    he_so = round(max(map(abs, w)) / q, 5)  #= Hệ số: số lớn nhất ứng với nấc lớn nhất  #: {bit} bit có nấc từ {-q} tới {q}. Hệ số = {max(map(abs, w))} / {q} = {he_so}.
    for i, v in enumerate(w):  #= Với mỗi trọng số
        n = round(v / he_so)
        nguyen.append(n)  #= Chia cho hệ số, làm tròn về nấc gần nhất  #: {v} / {he_so} = {v / he_so:.2f}, làm tròn thành {n}.
        lai.append(round(n * he_so, 3))
        sai_lon_nhat = max(sai_lon_nhat, round(abs(v - lai[-1]), 3))  #= Đổi lại để xem mất bao nhiêu  #: Đổi lại được {lai[-1]}, lệch {abs(v - lai[-1]):.3f}.
    i = None
    return nguyen  #: Lệch nhiều nhất {sai_lon_nhat}, luôn không quá nửa nấc ({he_so / 2:.3f}). Số ô bị kéo về 0: {nguyen.count(0)}.
:::

Mẫu có số ngoại lai: gần như mọi trọng số khác bị kéo về 0 hoặc ±1. Vì vậy phải chia nhóm nhỏ.

# 5. Tự code: nén theo hàng
> Đúng cách mà mô hình trong trang này được lưu.

:::code luong-tu-int8
:::

# 6. Trong AI: nén một mạng thật
> Mạng đọc chữ số, giảm dần số bit.

:::chay nen_mang.py
import numpy as np
from sklearn.datasets import load_digits
from sklearn.neural_network import MLPClassifier
X, y = load_digits(return_X_y=True)
X = X / 16
m = MLPClassifier((64,), max_iter=400, random_state=0).fit(X[:1200], y[:1200])  #: Train một mạng nhỏ bình thường, độ chính xác đầy đủ.
W = [w.copy() for w in m.coefs_]
b = m.intercepts_
W[0][0, 0] = 40.0  #: Cố tình đặt một trọng số ngoại lai. Điểm ảnh số 0 luôn đen nên bản gốc không bị ảnh hưởng.
def dung(W):  #: Chạy mạng bằng bộ trọng số cho trước, trả về tỉ lệ đúng.
    h = np.maximum(X[1200:] @ W[0] + b[0], 0)
    return ((h @ W[1] + b[1]).argmax(1) == y[1200:]).mean()
def nen(w, bit, theo_hang):
    truc = 1 if theo_hang else None  #: Mỗi hàng một hệ số, hoặc cả ma trận chung một hệ số.
    s = np.abs(w).max(axis=truc, keepdims=True) / (2 ** (bit - 1) - 1)
    s[s == 0] = 1
    return np.round(w / s) * s  #: Làm tròn vào nấc rồi nhân lại, để xem mất bao nhiêu.
print(f"gốc 64 bit: {dung(W):.1%}")
for bit in (8, 6, 4, 3, 2):
    chung = dung([nen(w, bit, False) for w in W])
    rieng = dung([nen(w, bit, True) for w in W])
    print(f"{bit} bit: chung một hệ số {chung:.1%}, mỗi hàng một hệ số {rieng:.1%}")  #: Cùng số bit, chỉ khác cách chia nhóm.
:::

# 7. Lỗi hay gặp
> Kiểu số nguyên không tha thứ.

:::hoi loi-1
Đổi 127,6 sang int8. In ra gì?
```
import numpy as np
print(np.array([127.0, 128.0, 200.0]).astype(np.int16).astype(np.int8).tolist())
```
- [ ] [127, 127, 127] :: Không tự chặn ở mức lớn nhất.
- [x] [127, -128, -56] :: Tràn thì quay vòng sang số âm: trọng số lớn nhất thành số âm lớn nhất. Luôn `np.clip` trước khi đổi kiểu.
- [ ] [127, 128, 200] :: int8 chỉ tới 127.
:::

:::hoi loi-2 tay
Tải một model 4 bit về, chỉ thử 3 câu thấy ổn rồi đưa vào dùng thật. Rủi ro?
- [ ] Không có rủi ro gì, các bản 4 bit đều được hãng kiểm tra đầy đủ, nên thử 3 câu thấy giống bản gốc là đủ :: Tùy model, tùy việc, tùy cách nén.
- [x] Phần giảm sút hay nằm ở việc khó: toán nhiều bước, ngôn ngữ ít dữ liệu như tiếng Việt, câu rất dài :: Phải chấm trên bộ đề của chính bạn, so với bản gốc, trước khi quyết định.
- [ ] Máy sẽ nóng hơn :: Thường là mát hơn.
:::

# 8. Bài tập
> Bài giữa nhét hai số vào một byte.

:::baitap bo-nho-luong-tu bon-bit chon-nguong-cat
:::

# 9. Kiểm tra
> Nhớ thước kẻ vạch thưa.

:::giaithich giai-thich
Lượng tử hóa 8 bit làm gì với trọng số? Vì sao mô hình vẫn chạy tốt?
- Chia trọng số cho một hệ số rồi làm tròn về số nguyên từ -127 tới 127, lưu kèm hệ số.
- Lúc dùng thì nhân lại, mỗi số lệch tối đa nửa nấc.
- Mạng cộng hàng nghìn tích nên các sai số nhỏ bù trừ nhau gần hết.
- Số ngoại lai làm nấc thưa ra nên phải dùng hệ số riêng cho từng hàng hoặc nhóm nhỏ.
:::

:::hoi kt-1 tay
Model 13 tỉ tham số, 4 bit, bỏ qua hệ số. Chiếm bao nhiêu GB?
- [x] 6,5 :: Nửa byte mỗi tham số.
- [ ] 13 :: Đó là 8 bit.
- [ ] 52 :: Đó là 32 bit.
:::
