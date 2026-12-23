---
title: Hàm loss từ đâu ra
phase: 4
order: 16
summary: Maximum likelihood dẫn thẳng tới MSE và cross-entropy. Entropy, KL, perplexity là họ hàng của nhau.
pattern: chọn tham số làm dữ liệu dễ xảy ra nhất
needs: [phan-phoi, gradient]
mainTask: cross-entropy
lab:
  id: ham-loss
  title: Cross-entropy của từng dự đoán
  text: Đổi điểm số của mô hình, xem softmax thành xác suất rồi thành loss.
videos:
  - "XepXtl9YKwc | Maximum Likelihood, clearly explained!!! | StatQuest with Josh Starmer | Cả video, 6 phút | Tìm đường cong làm cho dữ liệu dễ xảy ra nhất. | Vì sao ta chọn tham số theo dữ liệu, chứ không phải ngược lại?"
sources:
  - "Deep Learning Book, Probability and Information Theory | https://www.deeplearningbook.org/contents/prob.html | Entropy, KL divergence, cross-entropy"
  - "Deep Learning Book, Machine Learning Basics | https://www.deeplearningbook.org/contents/ml.html | Mục 5.5, maximum likelihood"
---

# 1. Đồng xu lạ
> Tung 10 lần, ngửa 7 lần.

:::hoi doan-1 tay
Đồng xu này có xác suất ngửa p là bao nhiêu thì "7 trên 10" dễ xảy ra nhất?
- [ ] 0,5 :: Với đồng xu cân, 7 trên 10 xảy ra 11,7% số lần. Có giá trị p làm nó dễ xảy ra hơn.
- [x] 0,7 :: Khi đó 26,7% số lần ra đúng 7. Chọn tham số làm dữ liệu dễ xảy ra nhất: đó là **maximum likelihood**.
- [ ] 1 :: Nếu p = 1 thì không bao giờ có 3 lần sấp.
:::

:::hoi nhac-1 tay
Nhắc bài Bayes. Vì sao cộng log xác suất thay vì nhân xác suất?
- [x] Nhân nhiều số nhỏ thì tràn dưới thành 0 :: Và log biến tích thành tổng, lấy đạo hàm dễ hơn nhiều.
- [ ] Vì log cho kết quả chính xác hơn cho một số :: Với một số thì không khác gì.
- [ ] Vì xác suất phải là số âm :: Xác suất không âm, log của nó mới âm.
:::

# 2. Người dự báo thời tiết
> Phạt thế nào để anh ta nói thật mức tin của mình?

Phạt theo đúng sai thì anh ta nói "chắc chắn mưa" cả khi chỉ tin 51%. Phạt bằng $-\log p$, với $p$ là xác suất anh ta đặt vào chuyện đã xảy ra, thì khác:

- Nói 99% mưa, trời mưa: phạt 0,01.
- Nói 50%: phạt 0,69.
- Nói 1% mưa mà trời mưa: phạt **4,6**.

Tự tin mà sai thì đau nhất. Cách tốt nhất để ít bị phạt là nói đúng mức tin thật. Đó là **cross-entropy**, và mọi LLM được train bằng đúng cách phạt này cho từng token.

# 3. Từ xác suất tới loss
> Một công thức, hai loss quen thuộc.

## Vì sao là log

Tung đồng xu lệch 10 lần được 7 ngửa. Xác suất ngửa $p$ là bao nhiêu thì **dễ ra kết quả này nhất**?

Khả năng xảy ra đúng dãy đó là $p^7 (1-p)^3$, gọi là **likelihood**. Thử vài giá trị: $p = 0{,}5$ cho 0,00098. $p = 0{,}7$ cho 0,00222. $p = 0{,}9$ cho 0,00048. Lớn nhất ở **0,7**. Chọn tham số làm dữ liệu dễ xảy ra nhất gọi là **ước lượng hợp lý cực đại** (*maximum likelihood*).

Với một triệu mẫu, tích của một triệu số nhỏ hơn 1 là một số nhỏ tới mức máy làm tròn thành 0. Lấy **log** thì tích thành tổng, không còn tràn số, mà chỗ lớn nhất vẫn giữ nguyên vị trí:

$$
\log (a \cdot b \cdot c) = \log a + \log b + \log c
$$

Log của số nhỏ hơn 1 là số âm. Đổi dấu cho thành dương, rồi thay "tìm lớn nhất" bằng "tìm nhỏ nhất". Vậy là có một hàm **loss**. Mọi hàm loss quen thuộc đều ra đời như vậy, không phải ai đó tự nghĩ ra.


Likelihood của cả bộ dữ liệu là tích xác suất của từng mẫu. Lấy log rồi đổi dấu, ta được thứ cần **giảm**:

$$
L(\theta) = -\frac{1}{n} \sum_{i=1}^{n} \log P_\theta(y_i \mid x_i)
$$

$\theta$ (đọc là "theta") là toàn bộ trọng số của mô hình. $P_\theta(y_i \mid x_i)$ là xác suất mà mô hình đặt vào đáp án đúng $y_i$ khi nhìn thấy đầu vào $x_i$. $n$ là số mẫu.

**Giả sử sai số hình chuông** với độ lệch cố định, thay công thức Gauss vào, bỏ hằng số, còn lại $\frac{1}{n}\sum (y_i - \hat y_i)^2$. Đó là **MSE**. Dùng MSE là ngầm tin sai số hình chuông, nên nó sợ số lạc loài.

**Giả sử là phân lớp**, $P_\theta(y_i \mid x_i)$ là ô softmax của lớp đúng. Đó là **cross-entropy**:

$$
L = -\frac{1}{n} \sum_i \log \text{softmax}(z_i)_{y_i}
$$

$z_i$ là các điểm thô mô hình cho mẫu thứ $i$ (logits). Chỉ số $y_i$ ở cuối nghĩa là: lấy đúng ô của đáp án.

Vài họ hàng, với $p$ là phân phối thật và $q$ là phân phối mô hình đoán:

$$
\underset{\text{entropy}}{H(p) = -\sum p \log p} \qquad \underset{\text{cross-entropy}}{H(p, q) = -\sum p \log q} \qquad \underset{\text{KL divergence}}{D(p \| q) = H(p, q) - H(p) \ge 0}
$$

Entropy là mức bất ngờ trung bình không tránh được. KL là phần bất ngờ **thêm** vì ta dùng $q$ trong khi sự thật là $p$. **Perplexity** là $e^{L}$: mô hình đang phân vân như thể có chừng đó lựa chọn ngang nhau.

:::hoi vi-sao tay
LLM có loss 0 trên một token nghĩa là gì?
- [ ] Nó đoán sai token đó nên không được điểm nào :: Sai thì loss lớn.
- [x] Nó đặt xác suất 1 vào đúng token đó :: log 1 = 0. Trên dữ liệu thật thì không thể, vì ngôn ngữ vốn có nhiều cách viết tiếp.
- [ ] Token đó hiếm :: Hiếm hay không không quyết định.
:::

# 4. Điểm số thành loss
> Ba bước: softmax, lấy ô đúng, trừ log.

:::thuat
## Cross-entropy
goi: tinh(Z, y)
nhap: Z = [[2, 1, 0], [0, 3, 1], [4, 0, 1]] :: Điểm của mô hình, mỗi hàng một mẫu
nhap: y = [0, 1, 2] :: Lớp đúng
mau: Tự tin và đúng | Z=[[9, 0, 0], [0, 9, 0], [0, 0, 9]]
mau: Tự tin và sai | Z=[[0, 9, 0], [0, 0, 9], [9, 0, 0]]
mau: Chưa học gì | Z=[[0, 0, 0], [0, 0, 0], [0, 0, 0]]
kiem: 1 <= len(Z) == len(y) <= 5 and all(len(r) == len(Z[0]) <= 5 for r in Z) and all(0 <= k < len(Z[0]) for k in y) :: Tối đa 5 mẫu, 5 lớp, nhãn từ 0.
ve: bang Z | hang=["mẫu " + str(k) for k in range(len(Z))] | cot=["lớp " + str(k) for k in range(len(Z[0]))] | tu=[(i, k) for k in range(len(Z[0]))] if i is not None else [] | ten=Điểm số (logits)
ve: nhiet P | hang=["mẫu " + str(k) for k in range(len(Z))] | cot=["lớp " + str(k) for k in range(len(Z[0]))] | o=(i, y[i]) if chon else None | ten=Xác suất sau softmax
ve: cot loss | ten=Loss của từng mẫu
bien: tb
---
import math
#%%
def tinh(Z, y):
    P, loss, i, chon, tb = [["" for _ in r] for r in Z], [], None, False, None
    for i in range(len(Z)):  #= Với mỗi mẫu
        chon = False
        cao = max(Z[i])
        e = [math.exp(z - cao) for z in Z[i]]
        P[i] = [round(v / sum(e), 3) for v in e]  #= Softmax hàng đó thành xác suất  #: Mẫu {i}: softmax đổi {Z[i]} thành {P[i]}.
        chon = True
        loss.append(round(-math.log(max(P[i][y[i]], 1e-9)), 2))  #= Lấy ô của lớp đúng, trừ log  #: Lớp đúng là {y[i]}, xác suất {P[i][y[i]]}. Loss = {loss[-1]}.  #? Loss của mẫu này? | {loss[-1]} | {round(loss[-1] + 1.3, 2)} | {round(P[i][y[i]] + 2, 2)}
    i, chon = None, False
    tb = round(sum(loss) / len(loss), 3)  #= Trung bình mọi mẫu  #: Trung bình {tb}. Đoán đều {len(Z[0])} lớp thì loss là ln {len(Z[0])} = {math.log(len(Z[0])):.2f}.
    return tb
:::

Con số $\ln k$ rất có ích: mô hình mới tạo, chưa học gì, phải có loss gần bằng nó. Khác xa thì có lỗi ngay từ đầu.

# 5. Tự code: cross-entropy và gradient
> Viết cho đúng cả khi điểm số rất lớn.

:::code cross-entropy
:::

# 6. Trong AI: đọc loss của một LLM
> Con số trong log train nói gì.

:::chay doc_loss.py
import math
print("GPT-2 có 50257 token. Lúc mới tạo, loss phải gần", round(math.log(50257), 2))  #: Chưa biết gì thì coi mọi token như nhau: mỗi token xác suất 1/50257, loss là log của 50257.
for L in (10.82, 6.0, 3.3, 2.0, 1.2):
    print(f"loss {L:5}: perplexity {math.exp(L):8.1f}, như đang chọn giữa chừng đó token ngang nhau")  #: `exp` làm ngược lại `log`. Loss 2.0 nghĩa là model phân vân như giữa khoảng 7 token.
# Temperature: chia điểm số trước khi softmax
z = [2.0, 1.0, 0.1]  #: Điểm số thô của ba token, gọi là *logits*.
def softmax(z, T=1.0):
    e = [math.exp((v - max(z)) / T) for v in z]  #: Trừ số lớn nhất để `exp` không tràn, kết quả cuối không đổi. Chia cho `T`: nhỏ thì khoảng cách bị phóng to, lớn thì bị san phẳng.
    return [v / sum(e) for v in e]  #: Chia cho tổng để cộng lại bằng 1.
for T in (0.2, 1.0, 5.0):
    p = softmax(z, T)
    H = -sum(v * math.log(v) for v in p if v > 0)  #: **Entropy**: mức phân vân trung bình. Dồn hết vào một token thì gần 0.
    print(f"T={T}: {[round(v, 3) for v in p]}, entropy {H:.2f}")
:::

# 7. Lỗi hay gặp
> Hai cách phá hỏng loss mà code vẫn chạy.

:::hoi loi-1
Tính softmax rồi mới lấy log. In ra gì?
```
import numpy as np, warnings; warnings.simplefilter("ignore")
z = np.array([0.0, 1000.0])
p = np.exp(z) / np.exp(z).sum()
print(-np.log(p))
```
- [ ] [1000. 0.] :: Đó là đáp án đúng về mặt toán.
- [x] [inf nan] :: exp(1000) tràn. Tính thẳng log-softmax: z - max - log(tổng exp(z - max)). Vì vậy PyTorch nhận **logits** và cảnh báo đừng softmax trước.
- [ ] [nan nan] :: Ô đầu là 1 / inf = 0, và -log 0 = inf.
:::

:::hoi loi-2 tay
Dữ liệu 99% lớp A. Mô hình luôn đoán A đạt 99% đúng. Cross-entropy có bắt được không?
- [ ] Có, loss sẽ rất cao vì mô hình không đoán trúng một mẫu lớp B nào cả :: Mô hình đặt 0,99 vào A thì loss khá thấp.
- [x] Không hẳn. Loss thấp vì đa số mẫu là A. Phải nhìn riêng từng lớp :: Loss trung bình cũng bị nhóm đông lấn át như độ chính xác. Phase 5 sẽ dạy precision, recall, và cách đặt trọng số cho lớp hiếm.
- [ ] Có, vì mô hình tự tin và sai ở lớp B :: Chỉ sai ở 1% số mẫu, phần đóng góp rất nhỏ.
:::

# 8. Bài tập
> Bài đầu tìm lại đáp án của bước 1.

:::baitap mle-dong-xu entropy-kl loss-ben-voi-so-la
:::

# 9. Kiểm tra
> Nhớ người dự báo thời tiết.

:::giaithich giai-thich
Vì sao dùng -log(xác suất của đáp án đúng) làm loss, thay vì đếm số câu sai?
- Nó đến từ maximum likelihood, làm dữ liệu dễ xảy ra nhất.
- Đoán đúng nhưng thiếu tự tin vẫn còn chỗ để cải thiện, đếm sai thì không thấy.
- Tự tin mà sai bị phạt rất nặng.
- Nó trơn nên có gradient, còn số câu sai thì gradient bằng 0 gần như khắp nơi.
:::

:::hoi kt-1 tay
Bài toán 10 lớp, mô hình chưa train có loss 9,5. Nghi ngờ điều gì?
- [ ] Bình thường, mô hình nào chưa train cũng có loss cỡ đó :: Chưa học gì thì phải gần ln 10 ≈ 2,3.
- [x] Khởi tạo sai làm mô hình rất tự tin và rất sai :: Trọng số ban đầu quá lớn là thủ phạm thường gặp. Kiểm tra con số này trước khi train là thói quen của người làm lâu năm.
- [ ] Dữ liệu quá ít :: Loss lúc chưa train không phụ thuộc nhiều vào cỡ dữ liệu.
:::
