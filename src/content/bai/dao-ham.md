---
title: Đạo hàm
phase: 4
order: 8
summary: Nhích một chút thì kết quả đổi bao nhiêu. Tính bằng máy, tính bằng tay, và kiểm tra cái này bằng cái kia.
pattern: đo độ dốc tại một điểm
needs: [numpy-co-ban]
mainTask: dao-ham-so
lab:
  id: dao-ham
  title: Độ dốc tại một điểm
  text: Thu nhỏ bước nhích, xem đường thẳng qua hai điểm dần thành tiếp tuyến.
videos:
  - "WUvTyaaNkzM | The essence of calculus | 3Blue1Brown | Cả video | Vì sao người ta nghĩ ra đạo hàm và tích phân, từ một hình tròn. | Vì sao cắt càng mỏng thì càng chính xác?"
  - "9vKqVkMQHKk | The paradox of the derivative - Chapter 2, Essence of calculus | 3Blue1Brown | Cả video | Vận tốc tại một khoảnh khắc nghĩa là gì khi khoảnh khắc không dài chút nào. | Vì sao không được thay h bằng 0 ngay từ đầu?"
sources:
  - "Mathematics for Machine Learning | https://mml-book.github.io/ | Chương 5.1, đạo hàm một biến"
---

# 1. Đồng hồ tốc độ
> Xe đi được 100 km trong 2 giờ. Lúc 9 giờ 15, kim đồng hồ chỉ bao nhiêu?

:::hoi doan-1 tay
Chỉ biết quãng đường tại mỗi thời điểm, làm sao ước lượng tốc độ đúng lúc 9:15?
- [ ] Lấy tổng quãng đường cả chuyến chia cho tổng thời gian, vì tốc độ trung bình cũng là tốc độ lúc đó :: Đó là tốc độ trung bình cả chuyến. Lúc 9:15 có thể xe đang kẹt.
- [x] Đo quãng đường đi được trong một khoảng rất ngắn quanh 9:15 rồi chia cho thời gian đó :: Khoảng càng ngắn càng đúng. Bạn vừa tự nghĩ ra đạo hàm.
- [ ] Không thể biết :: Biết được gần đúng tới mức nào cũng được.
:::

:::hoi nhac-1
Nhắc bài Nhị phân, phần số thực. In ra gì?
```
print(1e16 + 1 == 1e16)
```
- [x] True :: Số thực chỉ giữ khoảng 16 chữ số có nghĩa, số 1 bị rơi mất. Hôm nay lỗi này sẽ làm hỏng phép tính đạo hàm.
- [ ] False :: Hai số khác nhau trong toán, nhưng máy không cất nổi khác biệt đó.
- [ ] Báo lỗi :: Python không báo gì cả.
:::

# 2. Đi trên đồi trong sương mù
> Bạn chỉ thấy đất ngay dưới chân.

Không thấy đỉnh, không thấy đáy, nhưng nhích một bước nhỏ sang phải là biết: chân đi lên hay đi xuống, dốc nhiều hay ít.

Con số đó là đạo hàm tại chỗ bạn đứng. Dương là đang lên, âm là đang xuống, bằng 0 là bằng phẳng. **Mọi mạng neural học bằng cách hỏi con số này hàng tỉ lần.**

# 3. Định nghĩa
> Nhích vào một khoảng h, xem đầu ra nhích bao nhiêu.

## Tính tay một lần

$f(x) = x^2$ tại $x = 3$. Thu nhỏ $h$ dần:

| h | f(3 + h) | Độ dốc = (f(3+h) − 9) / h |
|---|---|---|
| 1 | 16 | 7 |
| 0,1 | 9,61 | 6,1 |
| 0,01 | 9,0601 | 6,01 |
| 0,001 | 9,006001 | 6,001 |

Con số tiến dần về **6**, đúng bằng $2 \times 3$ theo công thức $2x$. Chữ $\lim_{h \to 0}$ chỉ nói đúng điều cái bảng này đang làm: cho $h$ nhỏ mãi, xem độ dốc tiến về đâu.

**Đọc ý nghĩa của số 6:** đang ở $x = 3$, tăng $x$ thêm 0,01 thì $f$ tăng khoảng 0,06. Đạo hàm là **tỉ lệ đổi**, dùng để dự đoán chuyện xảy ra khi nhích một chút.

Trong machine learning, $x$ là một trọng số và $f$ là loss. Đạo hàm bằng 6 nghĩa là: tăng trọng số này thì loss tăng, vậy hãy **giảm** nó.


$$
f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}
$$

Viết $\dfrac{df}{dx}$ cũng là nó. Đọc là "đổi x một chút thì f đổi gấp mấy lần".

Vài công thức đủ dùng cho cả khóa học:

$$
(x^n)' = n x^{n-1} \qquad (e^x)' = e^x \qquad (\ln x)' = \frac{1}{x} \qquad (af + bg)' = a f' + b g'
$$

Vì sao $(x^2)' = 2x$? Nở hình vuông cạnh $x$ ra thêm $h$: diện tích thêm hai dải $x \cdot h$ và một góc tí hon $h^2$. Chia cho $h$ còn $2x + h$, cho $h$ nhỏ dần thì còn $2x$.

:::hoi vi-sao tay
Đạo hàm của loss theo một trọng số là +3. Muốn loss giảm thì làm gì với trọng số đó?
- [ ] Tăng lên :: Tăng 1 thì loss tăng khoảng 3.
- [x] Giảm xuống :: Đạo hàm dương nghĩa là tăng trọng số thì loss tăng. Đi ngược lại.
- [ ] Đặt bằng 0 :: Đạo hàm chỉ nói về một bước nhỏ quanh đây, không nói phải nhảy tới đâu.
:::

# 4. Thu nhỏ bước nhích
> Đường thẳng qua hai điểm xoay dần thành tiếp tuyến.

:::thuat
## Độ dốc khi h nhỏ dần
goi: doc(x)
nhap: x = 1 :: Đứng tại x
mau: Bên trái, đang đi xuống | x=-1.5
mau: Đúng đáy | x=0
kiem: -2 <= x <= 1.5 :: x từ -2 tới 1.5.
ve: diem [[x, round(f(x), 3)], [x + h, round(f(x + h), 3)]] | doan=duong | thang=[(k, f(x) - k * x)] | khung=[-2.5, 3.5, -1, 9] | ten=f(x) = x², đường cam đi qua hai điểm
ve: duong {"độ dốc đo được": ds, "độ dốc thật": [2 * x] * len(ds)} | ten=Độ dốc qua từng lần thu nhỏ
bien: h, k
---
#%%
def f(x):
    return x * x
duong = [[t / 5, (t / 5) ** 2, (t + 1) / 5, ((t + 1) / 5) ** 2] for t in range(-13, 17)]
def doc(x):
    h, ds, k = 2, [], 0
    while h > 0.01:  #= Lặp lại với h nhỏ dần
        k = round((f(x + h) - f(x)) / h, 4)  #= Nhích ngang h, xem lên được bao nhiêu, rồi chia
        ds.append(k)  #: Nhích h = {h}: f đổi {round(f(x + h) - f(x), 4)}, độ dốc {k}. Độ dốc thật là {2 * x}.
        h = h / 2  #= Thu h còn một nửa
    return k  #: h nhỏ dần thì độ dốc tiến về {2 * x}, đúng bằng 2x.
:::

# 5. Tự code: đạo hàm bằng máy
> Dùng được với mọi hàm, kể cả hàm bạn không biết công thức.

:::code dao-ham-so
:::

# 6. Trong AI: kiểm tra gradient
> Tự viết công thức đạo hàm thì rất dễ sai. Luôn có cách bắt lỗi.

:::chay kiem_gradient.py
import math
def f(x):  #: Hàm sigmoid, gặp rất nhiều trong mạng neural.
    return 1 / (1 + math.exp(-x))
def dung(x):  #: Công thức đạo hàm đúng của nó.
    return f(x) * (1 - f(x))
def sai(x):  #: Gõ nhầm một dấu. Lỗi kiểu này không báo gì, chỉ làm model học kém.
    return f(x) * (1 + f(x))
def do(f, x, h=1e-5):  #: "Máy đo": nhích sang **hai bên** rồi lấy hiệu. Sai số nhỏ hơn hẳn so với chỉ nhích một bên, vì phần lệch của hai bên triệt tiêu nhau.
    return (f(x + h) - f(x - h)) / (2 * h)
for x in (-2, 0, 1.5):
    print(f"x={x:4}: máy đo {do(f, x):.6f} | công thức đúng {dung(x):.6f} | công thức sai {sai(x):.6f}")  #: Hai cột đầu khớp nhau tới 6 chữ số, cột cuối lệch rõ. Bắt được lỗi ngay.
print("\nh nhỏ quá thì hỏng:")
for h in (1e-1, 1e-5, 1e-10, 1e-15, 1e-17):
    print(f"h={h:.0e}: sai lệch {abs(do(f, 1.5, h) - dung(1.5)):.1e}")  #: `h` lớn thì đo không đúng tại chỗ. `h` quá nhỏ thì hai số trừ nhau gần bằng nhau, chỉ còn lại sai số làm tròn. Khoảng 1e-5 là vừa.
:::

Người ta gọi việc này là **gradient check**. Mỗi khi tự viết backprop, hãy so với máy đo trước khi tin.

# 7. Lỗi hay gặp
> Nhỏ quá cũng không tốt.

:::hoi loi-1 tay
Vì sao `h = 1e-17` cho đạo hàm bằng 0?
- [ ] Vì giới hạn thật sự bằng 0 :: Đạo hàm của sigmoid tại 1,5 khoảng 0,15.
- [x] Vì `x + h` làm tròn thành đúng x, hiệu bằng 0 :: Số thực chỉ có 16 chữ số. `1e-5` là chỗ cân bằng tốt giữa sai số công thức và sai số làm tròn.
- [ ] Vì Python không cho số nhỏ như vậy :: Bản thân `1e-17` cất được bình thường.
:::

:::hoi loi-2 tay
Hàm ReLU là `max(0, x)`. Đạo hàm tại đúng x = 0 là bao nhiêu?
- [ ] 0,5, vì lấy trung bình của độ dốc hai bên :: Đó chỉ là thứ máy đo ra khi nhích đều hai bên.
- [x] Không có, bên trái dốc 0 còn bên phải dốc 1 :: Trong thực tế người ta quy ước lấy 0. PyTorch cũng vậy. Trọng số rơi đúng vào 0 gần như không xảy ra nên không ai ngại.
- [ ] Vô cùng :: Độ dốc không hề lớn.
:::

# 8. Bài tập
> Bài cuối là một trò ảo thuật với số.

:::baitap da-thuc tim-day-doc so-doi
:::

# 9. Kiểm tra
> Giải thích cho người chưa học toán cấp ba.

:::giaithich giai-thich
Đạo hàm của một hàm tại một điểm cho biết điều gì? Vì sao nó có ích khi train mô hình?
- Nó cho biết nhích đầu vào một chút thì đầu ra đổi bao nhiêu lần chừng đó.
- Dấu cho biết đang lên hay đang xuống.
- Biết loss đổi thế nào theo từng trọng số thì biết nên tăng hay giảm trọng số đó.
- Nó chỉ đúng ở gần điểm đang đứng, nên phải đi từng bước nhỏ.
:::

:::hoi kt-1 tay
Đạo hàm của `f(x) = 3x² + 5` tại x = 2 là bao nhiêu?
- [ ] 17 :: Đó là f(2).
- [x] 12 :: (3x²)' = 6x, còn hằng số 5 không đổi khi x nhích nên đạo hàm bằng 0.
- [ ] 6 :: Đó là khi x = 1.
:::
