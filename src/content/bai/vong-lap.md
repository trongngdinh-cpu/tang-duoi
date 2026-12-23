---
title: Vòng lặp
phase: 1
order: 6
summary: for đi qua từng phần tử, while chờ tới khi điều kiện sai, và khi nào dừng sớm.
pattern: lặp, tích lũy
needs: [dieu-kien]
mainTask: tong-chan
videos:
  - id: 6iF8Xb7Z3wQ
    title: "Python Tutorial for Beginners 7: Loops and Iterations - For/While Loops"
    range: Dài 10:14, xem cả video
    why: Ngắn, đủ for, while, break và continue.
    ask: break và continue khác nhau ở chỗ nào?
pcc: Chương 4 (for) và chương 7 (while) | Đọc hai chương gần nhau sẽ thấy khi nào dùng cái nào.
sources:
  - title: More Control Flow Tools, mục for, range, break, else
    url: https://docs.python.org/3/tutorial/controlflow.html
    note: else của vòng lặp chỉ chạy khi không gặp break
    checked: "2026-12-22"
---

# 1. Vòng lặp này chạy mấy lần
> Đếm trên đầu ngón tay cũng được.

:::hoi doan-1
In ra gì?
```
for i in range(3):
    print(i)
```
- [ ] 1 2 3 :: `range` bắt đầu từ 0, giống `for (int i = 0; ...)` của C++.
- [x] 0 1 2 :: `range(3)` cho 3 số, bắt đầu từ 0 và dừng **trước** 3.
- [ ] 0 1 2 3 :: Số cuối không được lấy. `range(3)` có đúng 3 số.
:::

:::hoi nhac-1
Nhắc bài if. In ra gì?
```
ds = []
if ds and ds[0] > 5:
    print("lớn")
else:
    print("không")
```
- [ ] lớn :: List rỗng bị coi là sai nên điều kiện sai.
- [x] không :: `and` gặp vế trái sai thì dừng, nên `ds[0]` không chạy và không có lỗi.
- [ ] Báo lỗi :: Sẽ lỗi nếu đảo hai vế. Ở đây vế phải không được tính.
:::

# 2. Phát bài cho từng người
> for hỏi "còn ai nữa không", không hỏi "đang ở số mấy".

Trong C++ kiểu cũ, bạn đếm: `for (int i = 0; i < n; i++)` rồi mới lấy `a[i]`. Giống như gọi "bạn ngồi bàn số 0, bạn ngồi bàn số 1...".

Trong Python, `for x in a` lấy thẳng từng người: "phát cho bạn này, rồi bạn tiếp theo, tới khi hết". Nó giống `for (auto x : a)` của C++ mới. Không có số đếm thì không có lỗi đếm lệch.

`while` thì khác. Nó lặp **tới khi điều kiện sai**, dùng khi bạn không biết trước phải làm bao nhiêu lần.

# 3. Vì sao cần cả hai
> Chọn theo câu hỏi: bạn có biết trước mình sẽ đi qua những gì không?

| Tình huống | Dùng |
|---|---|
| Đi qua mọi phần tử của một list | `for x in ds` |
| Cần cả số thứ tự | `for i, x in enumerate(ds)` |
| Đi song song hai list | `for a, b in zip(ds1, ds2)` |
| Làm đúng n lần | `for _ in range(n)` |
| Làm tới khi đạt điều gì đó | `while` |

Bên trong vòng lặp có hai lệnh rẽ ngang: `break` thoát hẳn vòng lặp, `continue` bỏ phần còn lại của lượt này và sang lượt sau.

## Vòng lặp chạy như thế nào

Lấy `for x in [4, 7, 2]:`. Python làm đúng các bước này:

1. Lấy phần tử đầu, dán nhãn `x` lên nó.
2. Chạy hết phần thụt vào.
3. Quay lại đầu, lấy phần tử tiếp theo, **dời nhãn `x`** sang nó, chạy phần thụt vào lần nữa.
4. Hết phần tử thì đi tiếp xuống dòng đầu tiên không thụt vào.

Mỗi lần chạy phần thân gọi là một **lượt** (*iteration*). Sau vòng lặp, `x` vẫn còn đó và chỉ vào phần tử cuối cùng.

**`range` là gì?** `range(5)` là dãy 0, 1, 2, 3, 4. Có 5 số, và không có số 5. `range(2, 10, 3)` là từ 2, dừng **trước** 10, mỗi bước 3: ra 2, 5, 8. Nó không tạo sẵn cả dãy trong bộ nhớ mà tính từng số khi được hỏi.

## Ba mẫu vòng lặp dùng cả đời

:::chay ba_mau.py
diem = [6, 9, 4, 8]  #: Dữ liệu mẫu cho cả ba mẫu.
gioi = 0  #: **Mẫu đếm.** Biến đếm phải có trước vòng lặp, bắt đầu từ 0.
for d in diem:
    if d >= 8:  #: Chỉ đếm những người thỏa điều kiện.
        gioi += 1  #: `+= 1` là viết gọn của `gioi = gioi + 1`.
print("Giỏi:", gioi)
hon = []  #: **Mẫu gom.** Bắt đầu bằng một list rỗng.
for d in diem:
    hon.append(d + 0.5)  #: Mỗi lượt thêm một món vào cuối. `append` sửa ngay list đang có.
print("Cộng thêm:", hon)
for d in diem:  #: **Mẫu tìm.** Gặp cái đầu tiên thỏa thì dừng.
    if d < 5:
        print("Có người trượt, điểm", d)
        break  #: Đã biết câu trả lời rồi, nhìn tiếp chỉ phí công. `break` thoát hẳn vòng lặp.
:::

Để ý chỗ thụt lề của `print("Giỏi:", ...)`. Thụt nó vào trong `for` thì nó in ra sau **mỗi** lượt, không phải một lần cuối.

# 4. Xem từng lượt
> Để ý tên nào được gán lại sau mỗi lượt.

## Khi nào `while` chạy mãi không dừng

`while điều_kiện:` hỏi điều kiện **trước mỗi lượt**. Đúng thì chạy thân, rồi hỏi lại. Vậy trong thân phải có gì đó làm điều kiện tiến dần tới sai. Quên dòng đó là chương trình đứng im mãi, gọi là *infinite loop*. Trong terminal, nhấn `Ctrl + C` để dừng.

Mỗi khi viết `while`, tự hỏi: "Sau mỗi lượt, cái gì nhỏ đi hoặc lớn lên?" Không trả lời được thì vòng lặp đó sai.


:::lab
## Cộng dồn
tong = 0
for x in [4, 7, 2]:
    tong = tong + x
print(tong)
? 3.2 tong | 7 | 4
## break
for x in [3, 8, 5, 9]:
    if x > 6:
        break
    print(x)
print("dừng ở", x)
? 5 | dừng ở 9 | dừng ở 3
## while
n = 20
dem = 0
while n > 1:
    n = n // 2
    dem = dem + 1
print(dem)
? 6 | 5 | 10
## enumerate
ten = ["An", "Bình"]
for i, t in enumerate(ten):
    print(i, t)
? 3.2 | 2 Bình | Bình 1
:::

Ở chương trình **while**, 20 chia đôi được mấy lần thì về 1? Con số đó chính là ý của `O(log n)` mà bạn sẽ gặp ở bài Binary Search.

Vòng lặp Python có một phần lạ: `for ... else`. Khối `else` chạy khi vòng lặp đi hết mà **không** gặp `break`. Dùng khi tìm kiếm: tìm thấy thì `break`, không thấy thì vào `else`.

# 5. Tự code: tổng các số chẵn
> Mẫu này gọi là tích lũy: một biến gom kết quả qua từng lượt.

:::code tong-chan
:::

# 6. Trong AI: vòng lặp train
> Train một model thật ra là một vòng while rất dài.

:::chay train_mini.py
# Tìm w sao cho w * 3 gần 12 nhất. Đáp án là 4, nhưng máy không biết.
w = 0.0  #: Điểm bắt đầu. Máy đoán bừa là 0, rồi sửa dần.
for buoc in range(1, 101):  #: `range(1, 101)` là 1 tới 100. Đặt giới hạn để dù không bao giờ đủ tốt thì cũng dừng.
    du_doan = w * 3  #: Model của ta: lấy đầu vào 3 nhân với `w`. Đây là lời đoán.
    sai = du_doan - 12  #: Lệch bao nhiêu so với đáp án 12. Số âm là đoán thấp, số dương là đoán cao.
    loss = sai ** 2  #: Bình phương để lệch bên nào cũng thành số dương, và lệch nhiều bị phạt nặng. **Loss** là con số đo độ tệ, càng nhỏ càng tốt.
    if buoc <= 4 or loss < 0.01:  #: In 4 bước đầu và bước cuối, để khỏi tràn màn hình.
        print(f"bước {buoc}: w = {w:.3f}, loss = {loss:.4f}")
    if loss < 0.01:  #: Đủ tốt thì dừng sớm, không chạy nốt 100 bước.
        break
    w = w - 0.02 * (2 * sai * 3)  #: Trái tim của việc học. `2 * sai * 3` cho biết tăng `w` thì loss tăng hay giảm, và nhanh cỡ nào. Trừ đi là đi về phía loss **giảm**. `0.02` là bước đi dài ngắn, gọi là *learning rate*.
else:  #: `else` này thuộc về `for`, không thuộc `if`. Nó chỉ chạy khi hết 100 lượt mà chưa gặp `break`.
    print("Hết lượt mà chưa đủ tốt")
:::

Có đủ mọi thứ của bài này: `for` giới hạn số bước, `break` khi đủ tốt, và `else` khi hết lượt mà chưa xong. Dòng tính `w` mới là gradient descent, Phase 4 sẽ giải thích từ đầu.

# 7. Lỗi hay gặp
> Lỗi thứ hai khiến nhiều người mất cả buổi.

:::hoi loi-1
Người viết muốn cộng 1 tới 5. In ra gì?
```
tong = 0
for i in range(5):
    tong += i
print(tong)
```
- [ ] 15 :: `range(5)` là 0 1 2 3 4, thiếu số 5. Phải viết `range(1, 6)`.
- [x] 10 :: Cộng 0 + 1 + 2 + 3 + 4. Lỗi lệch một này rất phổ biến, hãy thử với n nhỏ rồi tính tay.
- [ ] 4 :: `tong += i` cộng dồn, không ghi đè.
:::

:::hoi loi-2
Người viết muốn xóa hết số chẵn. In ra gì?
```
a = [2, 4, 6, 7]
for x in a:
    if x % 2 == 0:
        a.remove(x)
print(a)
```
- [ ] [7] :: Đó là điều người viết muốn. Nhưng xóa phần tử làm mọi thứ phía sau dồn lên một ô, nên vòng lặp nhảy cóc.
- [x] [4, 7] :: Xóa 2 xong, 4 dồn vào ô 0 nhưng vòng lặp đã sang ô 1. Số 4 bị bỏ qua. Đừng sửa list trong lúc đang lặp qua nó, hãy tạo list mới.
- [ ] Báo lỗi :: Với list thì Python im lặng làm sai. Với dict và set thì nó mới báo lỗi.
:::

:::hoi loi-3 tay
Vòng lặp này chạy bao nhiêu lần?
```
n = 10
while n != 0:
    n = n - 3
```
- [ ] 3 lần :: Sau 3 lần `n` bằng 1, vẫn khác 0.
- [ ] 4 lần :: Sau 4 lần `n` bằng -2, vẫn khác 0.
- [x] Mãi mãi :: `n` đi qua 10, 7, 4, 1, -2 và không bao giờ đúng bằng 0. Dùng `while n > 0` thì an toàn hơn. Trên web này code chạy quá 5 giây sẽ bị dừng.
:::

# 8. Bài tập
> Bài khó là một kỹ thuật thật khi train model.

:::baitap tong-chu-so fizzbuzz dung-som
:::

# 9. Kiểm tra
> Nói được khi nào dùng while là đủ hiểu bài.

:::giaithich giai-thich
Khi nào bạn dùng `for`, khi nào dùng `while`? Cho một ví dụ mỗi loại.
- for: khi biết trước mình đi qua những gì, ví dụ mọi phần tử của list.
- while: khi chỉ biết điều kiện dừng, không biết số lần.
- while cần có thứ gì đó thay đổi trong vòng lặp để điều kiện có lúc sai.
- Có ví dụ cụ thể cho từng loại.
:::

:::hoi kt-1
In ra gì?
```
for x in [1, 2, 3]:
    if x == 2:
        continue
    print(x)
```
- [ ] 1 :: Đó là kết quả của `break`. `continue` chỉ bỏ lượt hiện tại.
- [x] 1 3 :: `continue` bỏ phần còn lại của lượt x = 2 rồi đi tiếp sang 3.
- [ ] 1 2 3 :: Lượt x = 2 gặp `continue` trước khi tới `print`.
:::
