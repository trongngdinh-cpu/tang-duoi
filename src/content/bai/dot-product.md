---
title: Dot product
phase: 4
order: 3
summary: Nhân từng cặp rồi cộng lại. Phép tính nhỏ này nằm trong mọi neuron, mọi lần tìm kiếm, mọi lớp attention.
pattern: đo mức cùng hướng
needs: [vector]
mainTask: cosine
lab:
  id: dot-product
  title: Dot product và bóng của vector
  text: Quay một vector quanh vector kia, xem dot product đổi dấu ở đâu.
videos:
  - "LyGKycYT2v0 | Dot products and duality - Chapter 9, Essence of linear algebra | 3Blue1Brown | Từ đầu tới khi nói về duality | Vì sao nhân từng cặp rồi cộng lại chính là đo bóng của một vector lên vector kia. | Dot product bằng 0 thì hai vector nằm thế nào với nhau?"
sources:
  - "Mathematics for Machine Learning | https://mml-book.github.io/ | Chương 3, tích vô hướng, góc, phép chiếu"
---

# 1. Hợp gu tới mức nào
> Bạn chấm điểm từng thể loại từ -5 tới 5. Người bạn cũng vậy.

:::hoi doan-1 tay
Bạn: hài 5, ma -4. Ba người kia: An (4, -5), Chi (-5, 4), Dũng (0, 1). Nhân từng cặp rồi cộng lại, ai cao nhất?
- [x] An, được 40 :: 5·4 + (-4)·(-5) = 40. Cùng thích hoặc cùng ghét đều cộng điểm.
- [ ] Chi :: 5·(-5) + (-4)·4 = -41, ngược gu hoàn toàn.
- [ ] Dũng :: Chỉ được -4, gần như không liên quan.
:::

:::hoi nhac-1 tay
Nhắc bài Vector. Chuẩn hóa một vector thì còn giữ lại điều gì?
- [ ] Độ dài :: Độ dài luôn thành 1.
- [x] Hướng :: Hôm nay sẽ so hướng của hai vector.
- [ ] Không còn gì :: Các tỉ lệ giữa các số vẫn còn nguyên.
:::

# 2. Kéo xe
> Bạn kéo xe theo một góc chéo. Bao nhiêu sức thật sự làm xe chạy?

Kéo đúng hướng đường thì toàn bộ sức có ích. Kéo vuông góc với đường thì xe không nhích. Kéo ngược thì xe lùi.

Dot product đo đúng điều đó: **hai vector cùng hướng tới mức nào**, nhân với độ dài của chúng.

# 3. Hai công thức, một con số
> Đây là chỗ đẹp nhất của phép tính này.

## Tính tay một lần

Dot product là: nhân từng cặp số cùng vị trí, rồi cộng hết lại. Lấy $a = (3, 4)$ và $b = (4, 3)$:

$$
a \cdot b = 3 \times 4 + 4 \times 3 = 24
$$

Số 24 to hay nhỏ? Chưa biết, vì vector dài thì tích cũng to. Độ dài của mỗi vector ở đây là 5 (tính như bài Vector). Chia 24 cho $5 \times 5$ được **0,96**. Con số này gọi là *cosine*, luôn nằm từ -1 tới 1. Gần 1 tức là gần như cùng hướng.

Thử với $c = (-4, 3)$: $a \cdot c = -12 + 12 = 0$. Hai vector vuông góc.

## Công thức

$$
a \cdot b = \sum_i a_i b_i = \|a\| \, \|b\| \cos\theta
$$

Dấu $\sum_i$ đọc là "cộng hết lại, với $i$ chạy qua mọi vị trí". $\|a\|$ là độ dài của $a$.

Vế trái chỉ là nhân và cộng, máy tính rất nhanh. Vế phải nói về góc $\theta$ giữa hai vector, dễ hiểu bằng hình. Chúng luôn bằng nhau.

- Dương: góc nhọn, khá cùng hướng.
- Bằng 0: vuông góc, không liên quan.
- Âm: góc tù, ngược hướng.

Chia hết cho độ dài thì còn lại **cosine similarity**, luôn nằm từ -1 tới 1:

$$
\cos\theta = \frac{a \cdot b}{\|a\| \, \|b\|}
$$

**Phép chiếu**: bóng của $a$ in trên đường thẳng của $b$ là $\dfrac{a \cdot b}{b \cdot b}\, b$.

:::hoi vi-sao tay
Hai vector đã chuẩn hóa. Muốn tính cosine similarity thì cần gì?
- [ ] Vẫn phải chia cho độ dài :: Độ dài đã là 1, chia cho 1 không đổi gì.
- [x] Chỉ cần dot product :: Vì vậy vector database hay chuẩn hóa sẵn, lúc tìm chỉ còn nhân và cộng.
- [ ] Phải tính góc bằng arccos trước :: Ngược lại, cosine có trước rồi mới ra góc.
:::

## Vì sao cosine tốt hơn dot khi so nghĩa

Một bài viết dài gấp đôi, lặp từ gấp đôi, có vector dài gấp đôi. Dot product của nó với mọi thứ đều gấp đôi, dù nội dung y hệt. Chia cho độ dài thì chuyện dài ngắn biến mất, chỉ còn hướng, tức là chủ đề.

Nếu **mọi** vector đã chuẩn hóa sẵn thì mẫu số bằng 1, và cosine chính là dot product. Vì vậy các hệ tìm kiếm chuẩn hóa một lần lúc cất, rồi từ đó về sau chỉ phải nhân và cộng.

# 4. Quay một vòng
> Vector b đứng yên. Vector a quay. Nhìn dấu của dot product.

:::thuat khoa=cosine
## Dot product và bóng
goi: quay(b, dai)
nhap: b = [4, 0] :: Vector b đứng yên
nhap: dai = 3 :: Độ dài của a
mau: b nằm chéo | b=[3, 3]
mau: a rất dài | dai=5
kiem: len(b) == 2 and any(b) and max(map(abs, b)) <= 5 and 1 <= dai <= 5 :: b có 2 số từ -5 tới 5, không phải vector 0. Độ dài a từ 1 tới 5.
ve: mui [[*a, "a"], [*b, "b"], [*bong, "bóng"]] | khung=6 | doan=[[*a, *bong]] | ten=Bóng của a trên b
bien: goc, tich, cos
---
import math
#%%
def quay(b, dai):
    a, bong, goc, tich, cos = [dai, 0], [0, 0], 0, 0, 0
    for goc in range(0, 361, 30):  #= Quay a thêm 30 độ
        a = [round(dai * math.cos(math.radians(goc)), 2), round(dai * math.sin(math.radians(goc)), 2)]
        tich = round(sum(x * y for x, y in zip(a, b)), 2)  #= Nhân từng cặp, cộng lại
        cos = round(tich / (math.hypot(*a) * math.hypot(*b)), 2)  #= Chia cho hai độ dài
        k = tich / sum(x * x for x in b)
        bong = [round(k * x, 2) for x in b]  #= Bóng của a trên b  #: a nghiêng {goc}°: a · b = {tich}, cos = {cos}. {"Bóng cùng phía với b." if tich > 0.01 else "Bóng ngược phía với b." if tich < -0.01 else "Vuông góc, bóng thu lại thành một điểm."}
    return cos
:::

Kéo dài a ra (mẫu "a rất dài"): dot product lớn hơn, nhưng cosine giữ nguyên.

# 5. Tự code: cosine similarity
> Hàm này nằm trong mọi hệ thống tìm kiếm theo nghĩa.

:::code cosine
:::

# 6. Trong AI: một neuron, và một câu hỏi tìm tài liệu
> Cả hai đều chỉ là dot product.

:::chay neuron_va_tim_kiem.py
import numpy as np
# Neuron: "email này có phải thư rác không?"
w = np.array([0.4, 2.5, -3.0])  #: Ba trọng số, ứng với: số dấu chấm than, có chữ "trúng thưởng", người gửi quen. Số âm nghĩa là dấu hiệu này kéo về phía "không phải rác".
b = -1.0  #: Độ lệch: khi chưa có dấu hiệu gì thì hơi nghiêng về phía không phải rác.
for x in ([5, 1, 0], [0, 0, 1], [3, 1, 1]):
    z = np.dot(w, x) + b  #: Nhân từng cặp rồi cộng: một điểm số.
    p = 1 / (1 + np.exp(-z))  #: Hàm **sigmoid** ép điểm số bất kỳ về khoảng 0 tới 1 để đọc như xác suất.
    print(x, "→ điểm", round(float(z), 2), "→ xác suất", round(float(p), 3))
# Tìm tài liệu: một phép nhân cho mọi tài liệu cùng lúc
r = np.random.default_rng(0)
D = r.normal(size=(10_000, 256))  #: 10 000 tài liệu, mỗi cái một vector 256 số.
D /= np.linalg.norm(D, axis=1, keepdims=True)  #: Chuẩn hóa từng hàng.
q = D[1234] + 0.05 * r.normal(size=256)  #: Câu hỏi giả: gần giống tài liệu 1234, thêm chút nhiễu.
q /= np.linalg.norm(q)
diem = D @ q  #: `@` là nhân ma trận. `(10000, 256)` nhân `(256,)` ra 10 000 dot product trong một lần.
tot = np.argsort(-diem)[:3]  #: Đổi dấu để xếp giảm dần, lấy 3 vị trí đầu.
print("gần nhất:", tot, diem[tot].round(3))
:::

Tài liệu đúng nổi hẳn lên, các tài liệu khác có cosine gần 0. Trong không gian nhiều chiều, hai vector ngẫu nhiên gần như luôn vuông góc.

# 7. Lỗi hay gặp
> Điểm cao chưa chắc là giống.

:::hoi loi-1
Xếp hạng bằng dot product khi vector **chưa** chuẩn hóa. In ra gì?
```
import numpy as np
q = np.array([1, 1])
giong, dai = np.array([2, 2]), np.array([9, 0])
print("giong" if q @ giong > q @ dai else "dai")
```
- [ ] giong :: `q · giong` = 4, còn `q · dai` = 9.
- [x] dai :: Vector dài thắng nhờ độ dài, dù lệch hẳn 45 độ. Chuẩn hóa trước, hoặc dùng cosine.
- [ ] Báo lỗi :: Hai phép nhân đều hợp lệ.
:::

:::hoi loi-2 tay
Hai câu "Tôi thích phim này" và "Tôi không thích phim này" có cosine 0,95. Kết luận nào đúng?
- [ ] Hai câu cùng nghĩa :: Chúng ngược nghĩa.
- [ ] Cosine bị tính sai, vì hai câu trái nghĩa thì bắt buộc phải ra một số âm gần bằng -1 :: Công thức vẫn đúng.
- [x] Hai câu cùng **chủ đề**, embedding này chưa tách được ý khẳng định và phủ định :: Cosine chỉ tốt bằng vector được đưa vào. Phase 10 sẽ đo xem một hệ thống tìm kiếm sai ở những câu nào.
:::

# 8. Bài tập
> Bài cuối là một thuật toán có tên riêng.

:::baitap chieu tim-top-k gram-schmidt
:::

# 9. Kiểm tra
> Lấy hai cây bút, đặt chúng ở các góc khác nhau.

:::giaithich giai-thich
Dot product và cosine similarity khác nhau chỗ nào? Khi nào dùng cái nào?
- Dot product phụ thuộc cả hướng lẫn độ dài.
- Cosine chia hết độ dài, chỉ còn hướng, luôn từ -1 tới 1.
- So nghĩa của văn bản dài ngắn khác nhau thì dùng cosine.
- Vector đã chuẩn hóa thì hai cái bằng nhau.
:::

:::hoi kt-1 tay
`a · b = 0` với a, b đều khác vector 0. Điều gì chắc chắn đúng?
- [ ] a = b :: Khi đó tích là bình phương độ dài, phải dương.
- [x] a vuông góc với b :: cos θ = 0 nên θ = 90°. Trong AI ta hiểu là hai thứ không liên quan.
- [ ] a ngược hướng b :: Khi đó tích âm.
:::
