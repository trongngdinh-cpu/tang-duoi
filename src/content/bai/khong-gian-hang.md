---
title: Hệ phương trình, span và hạng
phase: 4
order: 6
summary: Khử Gauss từng bước. Hạng cho biết bảng dữ liệu thật ra có bao nhiêu thông tin khác nhau.
pattern: khử dần từng cột
needs: [bien-doi]
mainTask: khu-gauss
lab:
  id: khu-gauss
  title: Khử Gauss
  text: Biến một hệ phương trình thành bậc thang rồi đọc nghiệm.
videos:
  - "uQhTuRlWMxw | Inverse matrices, column space and null space - Chapter 7, Essence of linear algebra | 3Blue1Brown | Cả video | Nối hệ phương trình với hình: tìm điểm nào được đưa tới đích. | Hạng của một ma trận 3 × 3 ép không gian xuống mặt phẳng là mấy?"
sources:
  - "Mathematics for Machine Learning | https://mml-book.github.io/ | Chương 2.1 tới 2.6, hệ phương trình, cơ sở, hạng"
---

# 1. Trà và bánh
> 2 trà và 1 bánh hết 40 nghìn. 1 trà và 3 bánh hết 70 nghìn.

:::hoi doan-1 tay
Có thêm tờ hóa đơn thứ ba: 4 trà và 2 bánh hết 80 nghìn. Nó giúp thêm được gì?
- [ ] Tìm ra giá chính xác hơn, vì càng nhiều hóa đơn càng tốt :: Hai tờ đầu đã đủ ra giá chính xác.
- [x] Không giúp gì, nó chỉ là tờ đầu nhân đôi :: Ba tờ hóa đơn nhưng chỉ có hai thông tin khác nhau. Con số "hai" đó gọi là **hạng**.
- [ ] Mâu thuẫn với hai tờ kia :: 40 nhân đôi là 80, khớp.
:::

:::hoi nhac-1 tay
Nhắc bài Biến đổi. Định thức khác 0 thì hệ `Ax = b` có mấy nghiệm?
- [x] Đúng một :: Không gian không bị ép dẹt, mỗi đích có đúng một điểm xuất phát.
- [ ] Vô số :: Đó có thể xảy ra khi định thức bằng 0.
- [ ] Tùy b :: Với định thức khác 0 thì b nào cũng được.
:::

# 2. Làm cho bớt ẩn đi
> Bạn đã làm việc này từ cấp hai, chỉ chưa gọi tên.

"Lấy phương trình dưới trừ nửa phương trình trên cho mất ẩn x". Đó chính là **khử Gauss**. Làm lặp lại cho tới khi phương trình cuối chỉ còn một ẩn, rồi thay ngược lên.

Máy không cần khéo léo, nó làm cứng nhắc theo từng cột, và cách làm đó chạy được với một nghìn ẩn.

# 3. Hạng
> Số hàng còn lại sau khi khử hết những hàng thừa.

## Tính tay một lần

$$
\begin{cases} 2x + y = 5 \\ x + 3y = 10 \end{cases}
$$

1. Lấy hàng 2 trừ **nửa** hàng 1 để mất $x$: $(x + 3y) - (x + 0{,}5y) = 10 - 2{,}5$, còn $2{,}5y = 7{,}5$.
2. Suy ra $y = 3$.
3. Thay ngược vào hàng 1: $2x + 3 = 5$, nên $x = 1$.
4. **Thử lại** vào hàng 2: $1 + 9 = 10$. Đúng.

Viết hệ phương trình thành $Ax = b$ thì $A$ chứa các hệ số, $x$ là các ẩn, $b$ là vế phải. Có ba khả năng, và chỉ ba:

- **Đúng một nghiệm**: các hàng thật sự nói những điều khác nhau.
- **Vô số nghiệm**: có hàng thừa, chỉ nhắc lại điều đã biết. Ví dụ $x + y = 2$ và $2x + 2y = 4$.
- **Vô nghiệm**: hai hàng cãi nhau. Ví dụ $x + y = 2$ và $x + y = 3$. Khử xong thì lòi ra $0 = 1$.


Ba việc được phép làm với các hàng mà không đổi nghiệm: đổi chỗ hai hàng, nhân một hàng với số khác 0, cộng vào một hàng bội của hàng khác.

Khử xong, hàng nào thành toàn 0 là hàng **thừa**: nó ghép được từ các hàng khác. Số hàng còn lại là **hạng (rank)**.

$$
\begin{bmatrix} 2 & 1 \\ 1 & 3 \\ 4 & 2 \end{bmatrix} \to \begin{bmatrix} 2 & 1 \\ 0 & 2{,}5 \\ 0 & 0 \end{bmatrix} \quad \Rightarrow \quad \text{hạng } 2
$$

- **Độc lập tuyến tính**: không vector nào ghép được từ các vector còn lại.
- **Cơ sở (basis)**: một bộ vector độc lập, đủ để ghép ra mọi điểm của không gian.
- **Số chiều**: số vector trong một cơ sở.

Hạng tính theo hàng hay theo cột cũng ra cùng một số.

:::hoi vi-sao tay
Ma trận 1000 × 1000 có hạng 8. Cất nó thế nào cho gọn?
- [ ] Phải cất đủ một triệu số, hạng chỉ cho biết nó có đảo ngược được không :: Phần lớn các hàng lặp lại thông tin của nhau.
- [x] Thành tích của (1000 × 8) với (8 × 1000), chỉ 16 000 số :: Đây chính là ý của LoRA: phần cần chỉnh khi fine-tune có hạng thấp, nên chỉ học hai ma trận gầy.
- [ ] Chỉ cất đường chéo :: Chỉ đúng với ma trận chéo.
:::

# 4. Khử từng cột
> Cột bên phải là vế phải của phương trình.

:::thuat khoa=khu-gauss
## Khử Gauss
goi: giai(M)
nhap: M = [[2, 1, 40], [1, 3, 70]] :: Bảng hệ số, cột cuối là vế phải
mau: Ba ẩn | M=[[1, 1, 1, 6], [2, 1, 3, 13], [1, 2, 1, 8]]
mau: Có phương trình thừa | M=[[2, 1, 40], [4, 2, 80]]
mau: Mâu thuẫn | M=[[1, 1, 3], [2, 2, 7]]
mau: Số 0 ở góc | M=[[0, 2, 4], [1, 1, 5]]
kiem: 1 <= len(M) <= 4 and all(len(r) == len(M[0]) for r in M) and 2 <= len(M[0]) <= 5 :: Tối đa 4 phương trình, 4 ẩn, các hàng dài bằng nhau.
ve: bang [[f"{x:g}" for x in h] for h in M] | hang=["pt " + str(k + 1) for k in range(len(M))] | cot=["x" + str(k + 1) for k in range(len(M[0]) - 1)] + ["="] | o=(tru, c) if tru is not None else None | tu=[(i, k) for k in range(len(M[0]))] if i is not None else [] | ten=Bảng hệ số
bien: hang, c
---
#%%
def giai(M):
    M = [[float(x) for x in h] for h in M]
    n, hang, tru, i, c = len(M[0]) - 1, 0, None, None, 0
    for c in range(n):  #= Xét từng ẩn, từ trái sang
        i, tru = None, max(range(hang, len(M)), key=lambda k: abs(M[k][c]), default=None)
        if tru is None or abs(M[tru][c]) < 1e-9:  #= Không còn hàng nào có ẩn này thì bỏ qua cột
            tru = None
            continue  #: Từ hàng {hang + 1} trở xuống không còn x{c + 1}. Ẩn này tự do, bỏ qua cột.
        M[hang], M[tru] = M[tru], M[hang]
        tru = hang  #= Đưa hàng có hệ số lớn nhất lên làm trụ  #: Hàng trụ cho x{c + 1} là hàng {hang + 1}, hệ số {M[hang][c]:g}.
        M[hang] = [round(x / M[hang][c], 6) + 0.0 for x in M[hang]]  #= Chia để hệ số trụ thành 1  #: Chia cả hàng cho hệ số đó. Trụ thành 1.
        for i in range(len(M)):  #= Xóa ẩn này khỏi mọi hàng khác
            if i != hang and abs(M[i][c]) > 1e-9:
                k = M[i][c]
                M[i] = [round(x - k * y, 6) + 0.0 for x, y in zip(M[i], M[hang])]  #: Hàng {i + 1} trừ {k:g} lần hàng {hang + 1}. x{c + 1} biến mất khỏi hàng này.
        i = None
        hang += 1
    tru = None
    if any(all(abs(x) < 1e-9 for x in h[:-1]) and abs(h[-1]) > 1e-9 for h in M):  #= Có hàng dạng 0 = số khác 0 thì vô nghiệm
        return "không có"  #: Có một hàng nói 0 = số khác 0. Mâu thuẫn, không có nghiệm.
    if hang < n:  #= Ít trụ hơn số ẩn thì vô số nghiệm
        return "vô số"  #: Hạng {hang}, mà có {n} ẩn. Còn ẩn tự do nên có vô số nghiệm.
    return [h[-1] for h in M[:n]]  #: Mỗi hàng còn đúng một ẩn, đọc luôn nghiệm ở cột cuối: {", ".join(f"{h[-1]:g}" for h in M[:n])}.
:::

# 5. Tự code: giải hệ phương trình
> Ba kết cục: một nghiệm, vô số, không có.

:::code khu-gauss
:::

# 6. Trong AI: bảng dữ liệu có cột thừa
> Hạng cho biết cột nào không đem lại gì mới.

:::chay cot_thua.py
import numpy as np
r = np.random.default_rng(0)
n = 200
cm = r.normal(165, 8, n)
kg = r.normal(58, 9, n)
tuoi = r.integers(18, 60, n)
X = np.c_[cm, kg, tuoi, cm / 2.54, cm - kg]  #: Năm cột, nhưng hai cột cuối tính ra được từ các cột trước.
print("số cột:", X.shape[1], "| hạng:", np.linalg.matrix_rank(X))  #: Hạng 3: chỉ có ba thông tin độc lập. Hai cột kia không thêm gì mới.
# Xấp xỉ một bảng bằng hạng thấp: giữ lại bao nhiêu thông tin?
nguoi = r.normal(size=(50, 3))  #: 50 người, mỗi người 3 "gu" (thích hành động, hài, tình cảm chẳng hạn).
phim = r.normal(size=(3, 40))  #: 40 phim, mỗi phim có mức độ của 3 thứ đó.
diem = nguoi @ phim + 0.1 * r.normal(size=(50, 40))  #: Bảng điểm 50×40 sinh ra từ gu và phim, cộng chút nhiễu.
U, s, Vt = np.linalg.svd(diem, full_matrices=False)  #: **SVD** tách bảng thành ba phần. `s` là độ quan trọng của từng thành phần, xếp giảm dần.
for k in (1, 2, 3, 10):
    gan_dung = U[:, :k] * s[:k] @ Vt[:k]  #: Chỉ giữ `k` thành phần quan trọng nhất rồi ghép lại.
    sai = np.linalg.norm(diem - gan_dung) / np.linalg.norm(diem)  #: Lệch bao nhiêu phần so với bảng gốc.
    print(f"hạng {k:2}: còn sai {sai:6.1%}, cất {k * (50 + 40)} số thay vì {50 * 40}")
:::

Tới hạng 3 thì sai số tụt hẳn, vì bảng điểm được tạo từ đúng 3 "gu". Hệ gợi ý phim dùng cách này để đoán các ô còn trống.

# 7. Lỗi hay gặp
> Số thực làm mờ ranh giới giữa 0 và gần 0.

:::hoi loi-1
So sánh với 0 sau vài phép trừ. In ra gì?
```
a = 0.1 + 0.2 - 0.3
print(a == 0, abs(a) < 1e-9)
```
- [ ] True True :: 0.1 không cất chính xác được trong hệ nhị phân.
- [x] False True :: Khử xong còn sót 5.5e-17. Coi nó là khác 0 thì sẽ chia cho nó và ra kết quả vô nghĩa. Luôn so với một ngưỡng nhỏ.
- [ ] False False :: Sai số rất nhỏ, dưới 1e-9.
:::

:::hoi loi-2 tay
Có 5 mẫu dữ liệu và 20 cột đặc trưng. Giải hệ tìm trọng số khớp hoàn hảo cả 5 mẫu. Nên tin mô hình này không?
- [ ] Nên, sai số bằng 0 nghĩa là mô hình đã tìm ra đúng quy luật của dữ liệu :: Sai số bằng 0 trên dữ liệu đã thấy thì chưa nói lên gì.
- [x] Không. Ít phương trình hơn ẩn nên có vô số bộ trọng số khớp hoàn hảo :: Chọn bừa một bộ thì gần như chắc chắn đoán sai mẫu mới. Phase 5 gọi đây là overfitting.
- [ ] Không, vì hệ vô nghiệm :: Ngược lại, có quá nhiều nghiệm.
:::

# 8. Bài tập
> Bài đầu dùng lại gần như toàn bộ bước 5.

:::baitap hang-ma-tran them-duoc-khong bot-hang
:::

# 9. Kiểm tra
> Nghĩ về các tờ hóa đơn ở bước 1.

:::giaithich giai-thich
Hạng của một bảng dữ liệu nói lên điều gì? Vì sao bảng 100 cột có thể chỉ có hạng 10?
- Hạng là số cột độc lập, số thông tin thật sự khác nhau.
- Cột thừa là cột tính ra được từ các cột khác.
- 100 cột nhưng chỉ do 10 yếu tố tạo ra thì hạng là 10.
- Hạng thấp thì nén được thành tích của hai ma trận gầy.
:::

:::hoi kt-1 tay
Ma trận 3 × 5 có hạng lớn nhất là mấy?
- [x] 3 :: Hạng theo hàng và theo cột bằng nhau, nên không vượt quá số nhỏ hơn.
- [ ] 5 :: Chỉ có 3 hàng, không thể có 5 hàng độc lập.
- [ ] 15 :: Đó là số ô.
:::
