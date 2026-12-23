---
title: Mạng nhiều lớp và hàm kích hoạt
phase: 6
order: 2
summary: Xếp chồng các lớp, đi xuôi từ đầu vào tới đầu ra, và vì sao ReLU thắng sigmoid.
pattern: nhân ma trận, bẻ cong, lặp lại
needs: [perceptron, bien-doi]
mainTask: di-xuoi
lab:
  id: mlp-forward
  title: Đi xuôi qua một mạng nhỏ
  text: Từng lớp nhân rồi bẻ cong, xem con số ở mỗi neuron.
videos:
  - "PaCmpygFfXo | The spelled-out intro to language modeling - building makemore | Andrej Karpathy | Phần cuối, đoạn dựng mạng neural bằng phép nhân ma trận | Một lớp mạng chỉ là phép nhân ma trận, viết ra từng dòng. | Mỗi cột của W ứng với cái gì?"
sources:
  - "Deep Learning Book, Deep Feedforward Networks | https://www.deeplearningbook.org/contents/mlp.html | Mạng truyền thẳng, hàm kích hoạt"
  - "Universal Approximation, Cybenko 1989 | https://link.springer.com/article/10.1007/BF02551274 | Một lớp ẩn đủ rộng thì xấp xỉ được mọi hàm liên tục"
---

# 1. Gấp giấy
> Một tờ giấy, một chiếc kéo, chỉ được cắt một đường thẳng.

:::hoi doan-1 tay
Làm sao cắt một nhát thẳng mà ra được hình ngôi sao?
- [x] Gấp giấy nhiều lần trước khi cắt :: Có thật, trò *fold and one cut*. Mạng neural làm như vậy: mỗi lớp gấp không gian một lần, lớp cuối chỉ cắt một đường thẳng.
- [ ] Không thể, một nhát thẳng chỉ cắt ra được cạnh thẳng :: Với giấy phẳng thì không, nhưng giấy gấp được.
- [ ] Cắt thật nhanh :: Vẫn chỉ là đường thẳng.
:::

:::hoi nhac-1 tay
Nhắc bài Biến đổi. Chồng ba lớp nhân ma trận liên tiếp, không có gì ở giữa, thì được gì?
- [x] Chỉ bằng một lớp :: Ba ma trận nhân lại thành một. Vì vậy ở giữa phải có thứ **bẻ cong**: hàm kích hoạt.
- [ ] Mô hình mạnh gấp ba :: Không mạnh thêm chút nào.
- [ ] Báo lỗi shape :: Shape khớp thì chạy bình thường.
:::

# 2. Dây chuyền lắp ráp
> Mỗi trạm nhận bán thành phẩm, làm một việc nhỏ, chuyền đi.

Trạm đầu nhìn điểm ảnh, nhận ra nét cong nét thẳng. Trạm giữa ghép nét thành vòng tròn, móc câu. Trạm cuối ghép thành chữ số. Không ai phân việc cho chúng. Việc của mỗi trạm **tự hình thành** trong lúc train.

Theo dõi một batch ảnh đi qua các lớp. Đoán shape trước khi bấm:

:::khung TensorMLP
:::

# 3. Một lớp, viết ra
> Hai dòng, lặp lại L lần.

## Từ vựng

- **Lớp** (*layer*): một nhóm neuron cùng nhìn một đầu vào. **Lớp ẩn** (*hidden layer*) là các lớp nằm giữa, vì ta không nhìn thấy trực tiếp đáp án đúng của chúng.
- **MLP** (*multi-layer perceptron*): mạng gồm nhiều lớp như vậy nối đuôi nhau.
- **Hàm kích hoạt** (*activation*): hàm cong áp lên từng con số sau phép nhân ma trận.

**Vì sao phải có hàm kích hoạt?** Hai lớp tuyến tính nối nhau là $(xA)B = x(AB)$, và $AB$ cũng chỉ là một ma trận. Vậy 100 lớp tuyến tính cũng chỉ mạnh bằng một lớp. Phải có chỗ cong ở giữa thì thêm lớp mới có ích.

## Tính tay một lần

Đầu vào $x = (2, 1)$. Lớp giữa hai neuron, dùng ReLU:

- Neuron 1: trọng số (1, −1), lệch 0. $z = 2 - 1 = 1$, qua ReLU còn 1.
- Neuron 2: trọng số (−1, 1), lệch 0. $z = -2 + 1 = -1$, qua ReLU thành **0**.

Lớp cuối: trọng số (3, 5), lệch 2. Ra $3 \times 1 + 5 \times 0 + 2 = 5$. Neuron 2 không bắn nên trọng số 5 của nó không có tác dụng gì cho mẫu này.


$$
z^{(l)} = h^{(l-1)} W^{(l)} + b^{(l)} \qquad h^{(l)} = \phi\big(z^{(l)}\big) \qquad h^{(0)} = x
$$

Chữ nhỏ $(l)$ ở trên không phải mũ, nó là **số thứ tự của lớp**. $h^{(l)}$ là đầu ra của lớp thứ $l$, và lớp số 0 chính là đầu vào $x$. $W^{(l)}$ có shape (số neuron lớp trước, số neuron lớp này). Số tham số của lớp là vào × ra + ra.

**Hàm kích hoạt $\phi$:**

$$
\sigma(z) = \frac{1}{1 + e^{-z}} \qquad \tanh(z) \qquad \text{ReLU}(z) = \max(0, z) \qquad \text{GELU}(z) \approx z \cdot \sigma(1{,}7z)
$$

Vì sao bỏ sigmoid ở lớp giữa? Đạo hàm của nó **lớn nhất chỉ 0,25**. Qua 10 lớp thì tín hiệu ngược còn nhiều nhất $0{,}25^{10} \approx 10^{-6}$. Lớp đầu gần như không học được. Đó là **vanishing gradient**.

ReLU có đạo hàm đúng bằng 1 khi dương, nên tín hiệu đi xuyên qua nguyên vẹn. Cái giá: phần âm có đạo hàm 0, neuron luôn âm thì **chết** hẳn. GELU và SiLU là bản làm tròn góc, dùng trong LLM ngày nay.

**Rộng hay sâu?** Một lớp ẩn đủ rộng xấp xỉ được mọi hàm, nhưng có thể cần rộng tới mức vô lý. Nhiều lớp thì tái sử dụng được các mảnh ghép: vài nét tạo ra mọi chữ cái.

:::hoi vi-sao tay
Lớp cuối của mạng hồi quy nên dùng hàm kích hoạt gì?
- [ ] ReLU :: Khi đó không bao giờ đoán được số âm.
- [x] Không dùng gì :: Để đầu ra tự do. Phân hai lớp thì sigmoid, nhiều lớp thì softmax, và thường được gộp luôn vào hàm loss.
- [ ] tanh :: Đầu ra bị kẹp trong khoảng -1 tới 1.
:::

# 4. Đi xuôi từng neuron
> Mạng 2 đầu vào, 2 neuron giữa, 1 đầu ra.

:::thuat khoa=di-xuoi
## Đi xuôi
goi: xuoi(x, kich_hoat)
nhap: x = [1, 0] :: Đầu vào (a, b)
nhap: kich_hoat = "relu" :: Hàm kích hoạt: relu, sigmoid hoặc khong
mau: a và b cùng là 1 | x=[1, 1]
mau: Bỏ hàm kích hoạt | x=[1, 1] | kich_hoat="khong"
mau: Đầu vào âm | x=[-2, 1]
kiem: len(x) == 2 and max(map(abs, x)) <= 5 and kich_hoat in ("relu", "sigmoid", "khong") :: Hai số tới 5, hàm là relu, sigmoid hoặc khong.
ve: dt mang | dang=nut | da=list(gt) | nhan=gt | vt={"a": (0, 0), "b": (0, 1.6), "h1": (1.6, 0), "h2": (1.6, 1.6), "y": (3.2, 0.8)} | ten=Số dưới mỗi nút là giá trị sau hàm kích hoạt
ve: bang W1 | hang=["từ a", "từ b"] | cot=["h1", "h2"] | tu=[(0, k), (1, k)] if k is not None else [] | ten=W1, mỗi cột là trọng số của một neuron
bien: z
---
import math
#%%
W1, b1 = [[1, 1], [1, 1]], [0, -1]
w2, b2 = [1, -2], 0
mang = {"a": [("h1", 1), ("h2", 1)], "b": [("h1", 1), ("h2", 1)], "h1": [("y", 1)], "h2": [("y", -2)], "y": []}
F = {"relu": lambda z: max(0, z), "sigmoid": lambda z: round(1 / (1 + math.exp(-z)), 2), "khong": lambda z: z}
def xuoi(x, kich_hoat):
    gt, k, z, nut = {"a": x[0], "b": x[1]}, None, None, None
    h = []
    for k in range(2):  #= Với mỗi neuron ở lớp giữa
        nut = f"h{k + 1}"
        z = x[0] * W1[0][k] + x[1] * W1[1][k] + b1[k]  #= Nhân với cột trọng số của nó, cộng độ lệch  #: {nut}: {x[0]}·{W1[0][k]} + {x[1]}·{W1[1][k]} + {b1[k]} = {z}.
        h.append(F[kich_hoat](z))
        gt[nut] = h[k]  #= Qua hàm kích hoạt  #: Qua {kich_hoat}: {z} thành {h[k]}.
    k, nut = None, "y"
    z = sum(p * q for p, q in zip(h, w2)) + b2
    gt["y"] = round(z, 2)  #= Lớp cuối: cộng có trọng số các neuron giữa  #: Đầu ra: {gt["y"]}. {"Không có hàm kích hoạt thì cả mạng chỉ là một phép tuyến tính." if kich_hoat == "khong" else ""}
    return gt["y"]
:::

Với ReLU, mạng này tính XOR: thử (0, 0), (1, 0), (0, 1), (1, 1). Bỏ hàm kích hoạt thì không bộ trọng số nào làm được.

# 5. Tự code: đi xuôi cho mạng bất kỳ
> Danh sách lớp dài bao nhiêu cũng chạy.

:::code di-xuoi
:::

# 6. Trong AI: đo xem tín hiệu có tới nơi không
> Gradient ở lớp đầu của mạng 15 lớp.

:::chay gradient_bien_mat.py
import numpy as np
r = np.random.default_rng(0)
ham = {  #: Mỗi hàm gồm: công thức, đạo hàm viết theo đầu ra `h`, và hệ số khởi tạo phù hợp.
    "sigmoid": (lambda z: 1 / (1 + np.exp(-z)), lambda h: h * (1 - h), 1.0),
    "tanh": (np.tanh, lambda h: 1 - h * h, 1.0),
    "ReLU": (lambda z: np.maximum(z, 0), lambda h: (h > 0) * 1.0, 2 ** 0.5),
}
n, L = 128, 15  #: Rộng 128, sâu 15 lớp.
for ten, (phi, dao, he_so) in ham.items():
    W = [r.normal(0, he_so / n ** 0.5, (n, n)) for _ in range(L)]
    h = [r.normal(size=(64, n))]  #: 64 mẫu ngẫu nhiên.
    for w in W:  #: Lượt xuôi. Giữ lại đầu ra của mọi lớp, vì lượt ngược cần tới.
        h.append(phi(h[-1] @ w))
    g, do = np.ones((64, n)), []  #: Giả vờ gradient ở đầu ra là toàn số 1.
    for w, a in zip(W[::-1], h[:0:-1]):  #: Đi ngược từ lớp cuối về lớp đầu.
        g = (g * dao(a)) @ w.T  #: Chain rule: nhân với đạo hàm hàm kích hoạt, rồi nhân với ma trận chuyển vị.
        do.append(np.abs(g).mean())  #: Ghi lại cỡ trung bình của gradient ở lớp này.
    print(f"{ten:8} gradient tới lớp cuối {do[0]:.1e}, tới lớp đầu {do[-1]:.1e}")
:::

Sigmoid: tới lớp đầu gần như không còn gì. ReLU: còn nguyên cỡ. Đó là một nửa lý do deep learning bùng nổ quanh năm 2012.

# 7. Lỗi hay gặp
> Hai lỗi làm mạng im lặng.

:::hoi loi-1
Neuron ReLU chết. In ra gì?
```
import numpy as np
X = np.random.default_rng(0).random((100, 3))   # mọi số từ 0 tới 1
w, b = np.array([-1.0, -2.0, -1.0]), -0.5
h = np.maximum(0, X @ w + b)
print(int((h > 0).sum()))
```
- [ ] 50 :: Trọng số âm, đầu vào dương, độ lệch âm. Tổng không bao giờ dương.
- [x] 0 :: Neuron này tắt với mọi mẫu, gradient luôn bằng 0 nên không bao giờ sống lại. Thường do learning rate quá lớn đẩy trọng số văng đi. Đếm tỉ lệ neuron chết là một phép khám đơn giản.
- [ ] 100 :: Phải dương mới bật.
:::

:::hoi loi-2 tay
Đặt ReLU ngay trước softmax ở lớp cuối. Hậu quả?
- [ ] Không sao, vì softmax vẫn đưa mọi số về xác suất :: Mọi điểm số âm thành 0, mất thông tin.
- [x] Mô hình không thể nói "chắc chắn không phải lớp này" :: Các lớp có điểm âm đều thành 0 như nhau. Lớp cuối phải để trần: đưa thẳng logits vào softmax.
- [ ] Báo lỗi :: Chạy bình thường, chỉ học kém.
:::

# 8. Bài tập
> Bài cuối dựng một hàm bất kỳ bằng tay.

:::baitap dem-tham-so ham-kich-hoat xap-xi-ham
:::

# 9. Kiểm tra
> Nhớ trò gấp giấy.

:::giaithich giai-thich
Vì sao phải có hàm kích hoạt giữa các lớp? Vì sao ReLU phổ biến hơn sigmoid?
- Không có nó thì nhiều lớp tuyến tính gộp lại chỉ bằng một lớp.
- Hàm phi tuyến cho phép bẻ cong không gian để học ranh giới phức tạp.
- Đạo hàm sigmoid tối đa 0,25 nên gradient teo dần qua nhiều lớp.
- ReLU có đạo hàm 1 ở phần dương nên gradient đi qua được, và tính rất nhanh.
:::

:::hoi kt-1 tay
Mạng 10 → 20 → 5, có độ lệch. Bao nhiêu tham số?
- [ ] 300 :: Đó mới là hai ma trận trọng số.
- [x] 325 :: 10·20 + 20 + 20·5 + 5.
- [ ] 35 :: Đó là tổng số neuron.
:::
