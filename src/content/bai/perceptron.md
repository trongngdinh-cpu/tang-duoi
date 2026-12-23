---
title: Perceptron, một neuron
phase: 6
order: 1
summary: Cộng có trọng số rồi quyết định có bật hay không. Năm 1958 nó làm cả thế giới phấn khích, năm 1969 nó làm cả ngành đóng băng.
pattern: tổng có trọng số rồi một hàm kích hoạt
needs: [logistic-regression, dot-product]
mainTask: perceptron
lab:
  id: perceptron
  title: Perceptron học AND, OR và XOR
  text: Mỗi lần sai thì chỉnh trọng số một chút. XOR thì chỉnh mãi không xong.
videos:
  - "aircAruvnKk | But what is a neural network? - Deep learning chapter 1 | 3Blue1Brown | Cả video | Từ một neuron tới cả mạng nhận chữ số, bằng hình. | Độ lệch (bias) của một neuron có ý nghĩa gì?"
sources:
  - "Rosenblatt 1958, The Perceptron | https://psycnet.apa.org/record/1959-09865-001 | Bài báo gốc"
  - "Neural Networks and Deep Learning | http://neuralnetworksanddeeplearning.com/chap1.html | Chương 1, perceptron và sigmoid neuron, sách miễn phí"
---

# 1. Có nên đi xem phim
> Ba câu hỏi: trời đẹp không, bạn có đi cùng không, phim có gần không.

:::hoi doan-1 tay
Bạn chỉ đi khi có bạn đi cùng, hai điều kia thêm chút động lực. Đặt trọng số thế nào? (đi khi tổng từ 5 trở lên)
- [x] trời 2, bạn 6, gần 2 :: Có bạn là đủ 6. Không có bạn thì tối đa chỉ được 4.
- [ ] trời 3, bạn 3, gần 3 :: Trời đẹp và phim gần được 6, bạn sẽ đi một mình.
- [ ] trời 5, bạn 0, gần 0 :: Khi đó chỉ trời đẹp mới quan trọng.
:::

:::hoi nhac-1 tay
Nhắc bài Logistic regression. Bên trong nó tính gì trước khi qua sigmoid?
- [x] Dot product của trọng số với đầu vào, cộng độ lệch :: Perceptron tính y hệt, chỉ khác hàm phía sau.
- [ ] Khoảng cách từ đầu vào tới từng điểm đã thấy lúc train :: Đó là KNN.
- [ ] Trung bình các đầu vào :: Mỗi đầu vào có trọng số riêng.
:::

# 2. Tế bào thần kinh
> Nhận tín hiệu từ nhiều nơi, gom lại, vượt ngưỡng thì "bắn".

Có dây nối làm nó hưng phấn (trọng số dương), có dây làm nó dịu lại (trọng số âm). Tổng vượt ngưỡng thì nó truyền tín hiệu đi tiếp.

Neuron nhân tạo chỉ mượn hình ảnh đó. Đừng nghĩ mạng neural là bộ não, nó là một chồng phép nhân ma trận.

# 3. Công thức và luật học
> Sai thì chỉnh, đúng thì để yên.

$$
\hat y = \begin{cases} 1 & \text{nếu } w \cdot x + b \ge 0 \\ 0 & \text{ngược lại} \end{cases}
$$

Luật học của Rosenblatt, với mỗi mẫu:

$$
w \leftarrow w + \eta (y - \hat y)\, x \qquad b \leftarrow b + \eta (y - \hat y)
$$

Đoán đúng thì $y - \hat y = 0$, không đổi gì. Đoán thiếu thì kéo $w$ về phía $x$. Đoán thừa thì đẩy ra xa.

**Định lý hội tụ**: nếu có một đường thẳng chia được hai lớp, thuật toán chắc chắn dừng sau hữu hạn lần sửa.

**Bức tường XOR**: có đúng một trong hai thì ra 1. Không đường thẳng nào chia được. Minsky và Papert chứng minh điều này năm 1969, tiền nghiên cứu cạn, và ngành này ngủ đông hơn mười năm.

Lối thoát: **xếp chồng**. XOR = (a hoặc b) và không phải (a và b). Hai neuron ở lớp giữa, một neuron ở lớp sau là đủ. Bài sau.

:::hoi vi-sao tay
Vì sao hàm bậc thang (0 hoặc 1) không dùng được với gradient descent?
- [ ] Vì nó chỉ cho ra hai giá trị :: Đó là triệu chứng, chưa phải lý do.
- [x] Đạo hàm bằng 0 ở gần như mọi nơi :: Nhích trọng số một chút thì đầu ra không đổi, không biết nên đi hướng nào. Vì vậy người ta thay bằng các hàm trơn hơn.
- [ ] Vì nó tính chậm :: Nó tính cực nhanh.
:::

# 4. Sửa mỗi khi sai
> Đường cam là ranh giới hiện tại.

## Tính tay một lần

Dạy một neuron phép AND: chỉ ra 1 khi cả hai đầu vào là 1. Bắt đầu với $w = (0, 0)$, $b = 0$, $\eta = 1$.

| Mẫu | Đáp án | $w \cdot x + b$ | Đoán | Sửa thành |
|---|---|---|---|---|
| (0, 0) | 0 | 0 | 1, sai | $w = (0, 0)$, $b = -1$ |
| (0, 1) | 0 | −1 | 0, đúng | giữ nguyên |
| (1, 0) | 0 | −1 | 0, đúng | giữ nguyên |
| (1, 1) | 1 | −1 | 0, sai | $w = (1, 1)$, $b = 0$ |

Hết một **epoch**, tức là một lượt đi qua mọi mẫu. Vẫn chưa xong: giờ (0, 0) lại ra 0 nên đoán 1, sai. Cứ lặp như vậy vài epoch nữa thì dừng ở một bộ như $w = (2, 1)$, $b = -3$.

Để ý hai điều. Sửa vì mẫu này có thể làm hỏng mẫu khác, nên phải đi nhiều lượt. Và nó dừng ngay khi hết sai, không quan tâm đường ranh giới có nằm sát dữ liệu hay không.


:::thuat khoa=perceptron
## Luật học perceptron
goi: hoc(mau, lr)
nhap: mau = [[0, 0, 0], [0, 1, 0], [1, 0, 0], [1, 1, 1]] :: Các mẫu (a, b, đáp án), đây là phép AND
nhap: lr = 0.5 :: Bước sửa
mau: Phép OR | mau=[[0, 0, 0], [0, 1, 1], [1, 0, 1], [1, 1, 1]]
mau: Phép XOR, mãi không xong | mau=[[0, 0, 0], [0, 1, 1], [1, 0, 1], [1, 1, 0]]
kiem: 2 <= len(mau) <= 8 and all(len(m) == 3 and m[2] in (0, 1) and max(abs(m[0]), abs(m[1])) <= 3 for m in mau) and 0 < lr <= 2 :: 2 tới 8 mẫu, đáp án 0 hoặc 1, tọa độ tới 3.
ve: diem [[a, b, c] for a, b, c in mau] | thang=[(-w[0] / w[1], -b0 / w[1])] if abs(w[1]) > 1e-9 else [] | sang=[i] if i is not None else [] | khung=[-0.6, 1.6, -0.6, 1.6] | ten=Ranh giới, điểm viền cam là mẫu đang xét
ve: tu {"w1": w[0], "w2": w[1], "b": b0} | ten=Trọng số
bien: luot, sai
---
#%%
def hoc(mau, lr):
    w, b0, i, sai, luot = [0, 0], 0, None, None, 0
    while sai != 0 and luot < 8:  #= Lặp cho tới khi cả lượt không sai lần nào
        luot, sai = luot + 1, 0
        for i, (a, b, y) in enumerate(mau):  #= Xét từng mẫu
            du_doan = 1 if w[0] * a + w[1] * b + b0 >= 0 else 0
            if du_doan != y:  #= Sai thì kéo trọng số về phía đáp án  #: Lượt {luot}, mẫu ({a}, {b}): đoán {du_doan}, đáp án {y}. || Sai, phải sửa. || Đúng, để yên.
                sai += 1
                w = [round(w[0] + lr * (y - du_doan) * a, 2), round(w[1] + lr * (y - du_doan) * b, 2)]
                b0 = round(b0 + lr * (y - du_doan), 2)  #: Sửa thành w = {w}, b = {b0}.
    i = None
    return w, b0  #: {"Cả lượt không sai lần nào, học xong." if sai == 0 else "Hết 8 lượt mà vẫn còn sai. Không có đường thẳng nào chia được."}
:::

# 5. Tự code: perceptron
> Máy học đầu tiên của lịch sử, khoảng mười dòng.

:::code perceptron
:::

# 6. Trong AI: neuron là khối xây của mọi thứ
> Một lớp Linear là nhiều neuron cùng nhìn một đầu vào.

:::chay xor_bang_tay.py
import numpy as np
def bac(z):  #: Hàm bậc thang: từ 0 trở lên thì bắn (1), còn lại im (0).
    return (z >= 0).astype(int)
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])  #: Bốn trường hợp của hai đầu vào.
W1 = np.array([[1, -1], [1, -1]])  #: Mỗi **cột** là một neuron. Cột đầu (1, 1), cột sau (−1, −1).
b1 = np.array([-0.5, 1.5])  #: Neuron đầu: a + b ≥ 0,5, tức là OR. Neuron sau: a + b ≤ 1,5, tức là không phải cả hai (NAND).
w2, b2 = np.array([1, 1]), -1.5  #: Neuron cuối cần cả hai cùng bắn: AND.
H = bac(X @ W1 + b1)  #: Bốn mẫu đi qua hai neuron trong một phép nhân.
print("lớp giữa (OR, NAND):\n", H)  #: Mẫu (0,1) và (1,0) giờ nằm **cùng một chỗ** là (1,1). Vì vậy lớp sau chia được.
print("XOR:", bac(H @ w2 + b2))
:::

Lớp giữa đổi bốn điểm sang chỗ mới, nơi một đường thẳng chia được. Vấn đề còn lại: ở đây bạn **tự đặt** trọng số. Làm sao để máy tự tìm trọng số của lớp giữa? Câu trả lời là backpropagation, hai bài nữa.

# 7. Lỗi hay gặp
> Quên độ lệch thì đường thẳng bị ghim vào gốc.

:::hoi loi-1
Neuron không có b. In ra gì?
```
import numpy as np
w = np.array([5.0, -3.0])
x = np.zeros(2)
print(w @ x >= 0, (100 * w) @ x >= 0)
```
- [x] True True :: Đầu vào toàn 0 thì tổng luôn bằng 0, trọng số nào cũng vậy. Không có b thì không thể đổi quyết định ở gốc tọa độ.
- [ ] False False :: 0 >= 0 là đúng.
- [ ] True False :: Nhân 100 thì vẫn là 0.
:::

:::hoi loi-2 tay
Perceptron chạy mãi không dừng trên dữ liệu thật. Kết luận?
- [ ] Code có lỗi, perceptron đúng thì lúc nào cũng dừng :: Có thể, nhưng hãy nghĩ tới lý do thường gặp hơn.
- [x] Dữ liệu không chia được bằng đường thẳng :: Chỉ cần một nhãn sai là đủ. Luôn đặt số lượt tối đa, và giữ lại bộ trọng số ít sai nhất.
- [ ] Learning rate quá nhỏ :: Với perceptron bắt đầu từ 0, learning rate chỉ co giãn mọi thứ, không đổi quyết định.
:::

# 8. Bài tập
> Bài giữa xây cả một phép cộng nhị phân bằng neuron.

:::baitap cong-logic bo-cong perceptron-bo-tui
:::

# 9. Kiểm tra
> Nhớ quyết định đi xem phim.

:::giaithich giai-thich
Một neuron làm gì? Vì sao một neuron không giải được XOR?
- Nhân từng đầu vào với trọng số, cộng lại với độ lệch, rồi qua hàm kích hoạt.
- Ranh giới giữa bật và tắt là một đường thẳng.
- XOR có hai điểm lớp 1 nằm ở hai góc chéo nhau, không đường thẳng nào tách được.
- Phải ghép nhiều neuron thành ít nhất hai lớp.
:::

:::hoi kt-1 tay
Trọng số (1, 1), b = -1,5. Neuron này là phép gì trên 0 và 1?
- [x] AND :: Chỉ khi cả hai bằng 1 thì tổng 2 - 1,5 mới không âm.
- [ ] OR :: OR cần b khoảng -0,5.
- [ ] XOR :: Một neuron không làm được.
:::
