---
title: Vector, độ dài và khoảng cách
phase: 4
order: 2
summary: Một dãy số cũng là một mũi tên. Cộng, co giãn, đo độ dài, và vì sao mọi thứ trong AI đều thành vector.
pattern: đổi vật thành điểm trong không gian
needs: [numpy-co-ban]
mainTask: chuan-vector
lab:
  id: vector
  title: Vector trên mặt phẳng
  text: Cộng hai mũi tên, kéo dài, rồi thử đi tới một điểm bằng hai bước chân cho trước.
videos:
  - "fNk_zzaMoSs | Vectors - Chapter 1, Essence of linear algebra | 3Blue1Brown | Cả video | Ba cách nhìn một vector: mũi tên, dãy số, và thứ gì cộng được với nhau. | Cộng hai vector nghĩa là gì nếu coi mỗi vector là một chuyến đi?"
  - "k7RM-ot2NWY | Linear combinations, span, and basis vectors - Chapter 2, Essence of linear algebra | 3Blue1Brown | Cả video | Từ hai mũi tên đi tới được những đâu. | Khi nào hai vector chỉ đi được trên một đường thẳng?"
sources:
  - "Mathematics for Machine Learning | https://mml-book.github.io/ | Chương 2 và 3, vector, norm, khoảng cách"
---

# 1. Phim nào giống phim nào
> Máy không xem phim. Nó chỉ có các con số.

:::hoi doan-1 tay
Ba phim được chấm hai điểm (hài, hành động): A (9, 2), B (8, 3), C (1, 9). Ai xem A thì nên gợi ý phim nào?
- [x] B :: Hai điểm gần nhau trên mặt phẳng thì hai phim giống nhau. Bạn vừa dùng khoảng cách giữa hai vector.
- [ ] C :: C nằm ở góc ngược lại.
- [ ] Không đủ thông tin :: Hai số là ít, nhưng đủ cho câu hỏi này. Thực tế người ta dùng vài trăm số.
:::

:::hoi nhac-1
Nhắc bài NumPy. In ra gì?
```
import numpy as np
a = np.array([1, 2])
print(a * 3 + 1)
```
- [ ] [1 2 1 2 1 2 1] :: Đó là kiểu nhân của list.
- [x] [4 7] :: Phép tính áp dụng cho từng phần tử, số 1 được broadcast.
- [ ] Báo TypeError :: Mảng cộng với một số là hợp lệ.
:::

# 2. Một chuyến đi
> Vector (3, 2) là "sang phải 3 bước, lên 2 bước".

Không quan trọng bạn đứng ở đâu, chỉ quan trọng **đi bao nhiêu theo mỗi hướng**.

- **Cộng** hai vector: đi hết chuyến thứ nhất rồi đi tiếp chuyến thứ hai.
- **Nhân với một số**: cùng hướng, dài gấp mấy lần. Nhân số âm thì quay đầu.

Một vector 768 số thì không vẽ được, nhưng mọi quy tắc trên mặt phẳng vẫn đúng y nguyên. Hãy nghĩ bằng hình 2 chiều, tính bằng 768 chiều.

# 3. Đo bằng nhiều loại thước
> Từ nhà tới trường: đường chim bay, hay đi theo ô phố?

## Tính tay một lần

Cho $a = (3, 4)$ và $b = (0, 8)$.

- **Cộng**: từng vị trí với nhau, $a + b = (3, 12)$.
- **Nhân với số**: $2a = (6, 8)$, cùng hướng, dài gấp đôi.
- **Độ dài**: $\|a\| = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$.
- **Khoảng cách**: $a - b = (3, -4)$, nên $\|a - b\| = 5$.
- **Chuẩn hóa**: $a / 5 = (0{,}6;\ 0{,}8)$. Kiểm tra: $0{,}36 + 0{,}64 = 1$, đúng là dài 1.

Ký hiệu $\sum_{i=1}^{n}$ đọc là "cộng lại, với i chạy từ 1 tới n". Đó chỉ là một vòng `for` viết bằng toán. $|x|$ là bỏ dấu âm.

:::chay tinh_vector.py
import numpy as np
a, b = np.array([3.0, 4.0]), np.array([0.0, 8.0])
print(a + b, 2 * a)  #: Y như trên giấy.
print(np.sqrt((a ** 2).sum()), np.linalg.norm(a))  #: Viết thẳng từ công thức, rồi so với hàm có sẵn. `linalg` là viết tắt của *linear algebra*.
print(np.linalg.norm(a - b), np.abs(a - b).sum(), np.abs(a - b).max())  #: Cùng một cặp điểm, ba loại thước cho ba con số: chim bay, theo ô phố, và chiều lệch nhiều nhất.
print(a / np.linalg.norm(a))  #: Chỉ còn hướng.
:::


**Norm** là độ dài của vector. Có vài cách đo:

$$
\|v\|_2 = \sqrt{v_1^2 + v_2^2 + \dots + v_n^2} \qquad \|v\|_1 = |v_1| + \dots + |v_n| \qquad \|v\|_\infty = \max_i |v_i|
$$

$\|v\|_2$ là đường chim bay (Pythagoras). $\|v\|_1$ là đi theo ô phố. Không ghi gì thì hiểu là $\|v\|_2$.

**Khoảng cách** giữa hai điểm là độ dài của hiệu: $\|a - b\|$.

**Chuẩn hóa** là chia cho độ dài, còn lại vector dài đúng 1, chỉ giữ **hướng**: $\hat v = v / \|v\|$.

**Tổ hợp tuyến tính** của $u$ và $w$ là mọi thứ có dạng $a u + b w$. Mọi điểm tới được bằng cách đó gọi là **span**.

:::hoi vi-sao tay
Vector đếm từ của một bài báo dài và một bài ngắn cùng chủ đề. Vì sao nên chuẩn hóa trước khi so?
- [ ] Để phép nhân chạy nhanh hơn, vì số nhỏ thì nhân nhanh hơn số lớn :: Chuẩn hóa còn tốn thêm phép tính.
- [x] Bài dài có vector dài hơn, nhưng hướng gần giống nhau :: Chủ đề nằm ở tỉ lệ giữa các từ, tức là hướng. Độ dài chỉ nói bài viết dài hay ngắn.
- [ ] Để số không âm :: Đếm từ thì vốn không âm.
:::

# 4. Đi bằng hai loại bước chân
> Cho sẵn u và w. Mỗi loại bước dùng mấy lần để tới đích?

:::thuat
## Tổ hợp tuyến tính
goi: di(u, w, a, b)
nhap: u = [2, 1] :: Bước loại u
nhap: w = [-1, 2] :: Bước loại w
nhap: a = 2 :: Số bước u
nhap: b = 1 :: Số bước w
mau: Đi lùi | a=-1 | b=2
mau: Hai bước cùng hướng | u=[1, 1] | w=[2, 2] | a=1 | b=1
kiem: len(u) == len(w) == 2 and all(abs(t) <= 4 for t in u + w) and abs(a) <= 3 and abs(b) <= 3 :: Mỗi vector 2 số, từ -4 tới 4. Số bước từ -3 tới 3.
ve: mui mui | khung=8 | ten=Đường đi, ô vuông là 1 đơn vị
bien: vi_tri
---
#%%
def di(u, w, a, b):
    mui = [[0, 0, u[0], u[1], "u"], [0, 0, w[0], w[1], "w"]]
    vi_tri = [0, 0]
    for ten, v, so in (("u", u, a), ("w", w, b)):  #= Đi hết các bước loại này rồi tới loại kia
        for _ in range(abs(so)):
            cu = list(vi_tri)
            dau = 1 if so > 0 else -1
            vi_tri = [vi_tri[0] + dau * v[0], vi_tri[1] + dau * v[1]]  #= Cộng từng thành phần
            mui.append([*cu, *vi_tri, ""])  #: Thêm một bước {"" if dau > 0 else "lùi "}{ten}: từ {tuple(cu)} tới {tuple(vi_tri)}.
    mui.append([0, 0, *vi_tri, "tổng"])  #: Đi thẳng một mạch thì là {a}u + {b}w = {tuple(vi_tri)}.  #? Đổi thứ tự, đi w trước u sau, thì tới đâu? | vẫn {tuple(vi_tri)} | {(vi_tri[1], vi_tri[0] + 1)}
    return vi_tri
:::

Thử mẫu "Hai bước cùng hướng": đi kiểu gì cũng chỉ ở trên một đường thẳng. Lúc đó span chỉ là đường thẳng, không phải cả mặt phẳng.

# 5. Tự code: vector bằng tay
> Viết bằng list thường trước, để thấy bên trong NumPy làm gì.

:::code chuan-vector
:::

# 6. Trong AI: từ thành vector, rồi làm phép tính
> Đây là vector đếm ngữ cảnh thật, tính từ vài câu ngắn.

:::chay tu_vector.py
import numpy as np
cau = """vua ngồi trên ngai vàng
hoàng hậu ngồi trên ngai vàng
vua đội vương miện
hoàng hậu đội vương miện
người đàn ông đi làm đồng
người phụ nữ đi làm đồng
mèo bắt chuột trong bếp
chó bắt chuột ngoài sân""".split("\n")
tu = sorted({t for c in cau for t in c.split()})  #: Mọi từ khác nhau, xếp theo thứ tự cố định.
i = {t: k for k, t in enumerate(tu)}  #: Tra từ ra số thứ tự.
V = np.zeros((len(tu), len(tu)))  #: Bảng vuông toàn số 0. Hàng của một từ sẽ là **vector** của từ đó.
for c in cau:
    ts = c.split()
    for a in ts:
        for b in ts:
            if a != b:
                V[i[a], i[b]] += 1  #: Từ `a` và từ `b` cùng có mặt trong một câu thì cộng 1.
def gan(t, k=3):
    a = V / np.linalg.norm(V, axis=1, keepdims=True)  #: Chuẩn hóa mọi hàng về độ dài 1, để từ xuất hiện nhiều không có lợi thế.
    d = np.linalg.norm(a - a[i[t]], axis=1)  #: Khoảng cách từ vector của `t` tới **mọi** vector khác, trong một dòng.
    thu_tu = np.argsort(d)[1:k + 1]  #: `argsort` trả về vị trí theo thứ tự tăng dần. Bỏ vị trí đầu vì đó là chính nó, cách 0.
    return [(tu[j], round(float(d[j]), 2)) for j in thu_tu]
print("gần 'vua':", gan("vua"))
print("gần 'mèo':", gan("mèo"))
:::

Không ai dạy máy rằng `mèo` giống `chó`. Hai từ đứng trong ngữ cảnh giống nhau thì vector gần nhau. Phase 7 sẽ học các vector này bằng mạng neural.

# 7. Lỗi hay gặp
> Một lỗi chia cho 0, một lỗi về đơn vị.

:::hoi loi-1 tay
Khoảng cách giữa hai người tính từ (chiều cao theo mét, thu nhập theo đồng). Vấn đề là gì?
- [ ] Không vẽ được lên cùng một biểu đồ vì hai cột khác đơn vị :: Hai chiều thì vẽ được.
- [x] Thu nhập là số hàng triệu nên nuốt mất chiều cao :: Khoảng cách gần như chỉ còn là chênh lệch thu nhập. Phải đưa các cột về cùng thang trước, như bước 6 của bài NumPy.
- [ ] Phải dùng norm 1 :: Đổi norm không cứu được chuyện lệch đơn vị.
:::

:::hoi loi-2
Chuẩn hóa vector 0. In ra gì?
```
import numpy as np
import warnings; warnings.simplefilter("ignore")
v = np.zeros(2)
print(v / np.linalg.norm(v))
```
- [ ] [0. 0.] :: 0 chia 0 không phải là 0.
- [ ] Báo ZeroDivisionError :: Số thường thì vậy, NumPy chỉ cảnh báo rồi đi tiếp.
- [x] [nan nan] :: Một con `nan` lọt vào thì mọi phép tính sau đều thành `nan`. Hay gặp khi một câu không có từ nào trong từ điển.
:::

# 8. Bài tập
> Từ dễ tới khó.

:::baitap ba-loai-norm lang-gieng to-hop
:::

# 9. Kiểm tra
> Vẽ hai mũi tên lên giấy trước khi trả lời.

:::giaithich giai-thich
Vì sao người ta đổi văn bản, ảnh, người dùng thành vector?
- Máy chỉ tính được trên số.
- Thành vector thì giống nhau trở thành gần nhau, đo được bằng khoảng cách hoặc góc.
- Cộng, trừ, lấy trung bình được các vật với nhau.
- Mọi loại dữ liệu dùng chung một bộ công cụ.
:::

:::hoi kt-1 tay
`‖3v‖` so với `‖v‖`?
- [x] Gấp 3 lần :: Kéo dài mũi tên thì độ dài tăng đúng bấy nhiêu, hướng giữ nguyên.
- [ ] Gấp 9 lần :: Bình phương rồi lại khai căn, còn 3.
- [ ] Bằng nhau :: Chỉ bằng nhau sau khi chuẩn hóa.
:::
