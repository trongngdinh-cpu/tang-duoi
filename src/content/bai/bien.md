---
title: Biến là nhãn dán, không phải cái hộp
phase: 1
order: 2
summary: Gán, gán lại, và vì sao trong Python hai tên có thể cùng chỉ một thứ.
pattern: tham chiếu
needs: [python-chay-code]
mainTask: hoan-doi
videos:
  - id: khKv-8q7YmY
    title: "Python Tutorial for Beginners 3: Integers and Floats - Working with Numeric Data"
    range: Dài 11:55, xem cả video
    why: Làm quen với kiểu số và các phép tính cơ bản.
    ask: type(3) và type(3.0) khác nhau thế nào?
pcc: Chương 2, biến và kiểu dữ liệu đơn giản | Nhiều ví dụ ngắn để gõ theo.
sources:
  - title: Data model, mục Objects, values and types
    url: https://docs.python.org/3/reference/datamodel.html
    note: Mọi dữ liệu trong Python đều là object, có danh tính, kiểu và giá trị
    checked: "2026-12-22"
---

# 1. Gán a cho b rồi đổi a
> Bạn đã biết C++. Thử xem Python có giống không.

:::hoi doan-1
In ra gì?
```
a = 5
b = a
a = 7
print(b)
```
- [x] 5 :: `b = a` cho `b` chỉ tới giá trị 5. Sau đó `a` chuyển sang chỉ số 7, còn `b` thì không ai đụng tới.
- [ ] 7 :: Gán lại `a` chỉ làm `a` chỉ sang chỗ khác. Nó không kéo `b` đi theo.
- [ ] Báo lỗi :: Gán lại một tên là chuyện bình thường trong Python.
:::

:::hoi doan-2
Trong C++, `int x = 5;` rồi `x = "năm";` là lỗi. Trong Python thì sao?
```
x = 5
x = "năm"
print(x)
```
- [ ] Báo lỗi, vì x là số :: Kiểu thuộc về giá trị, không thuộc về tên. Tên `x` không hề mang kiểu gì cả.
- [x] năm :: Tên `x` thôi không chỉ số 5 nữa mà chỉ sang một string. Python cho phép vì kiểu nằm ở giá trị.
- [ ] 5 :: Dòng 2 đã cho `x` chỉ sang giá trị mới.
:::

# 2. Nhãn dán và cái hộp
> Cùng một chữ "biến" nhưng hai ngôn ngữ hiểu khác nhau.

Trong **C++**, biến giống một cái hộp có ghi tên và ghi loại đồ được chứa. `int a = 5;` làm ra cái hộp tên `a`, chỉ đựng được số nguyên, rồi bỏ số 5 vào. `b = a` là chép số trong hộp `a` sang hộp `b`.

Trong **Python**, biến giống một tờ giấy nhớ có ghi tên, dán lên món đồ. `a = 5` là dán nhãn `a` lên số 5. `b = a` là dán thêm nhãn `b` lên **cùng món đồ đó**. Không có gì được chép cả.

Gán lại là gỡ nhãn ra, dán sang món khác. Món cũ vẫn nằm đó, và nhãn khác dán trên nó không bị ảnh hưởng.

Với số thì hai cách nghĩ cho cùng kết quả, nên bạn chưa thấy khác. Với list thì khác hẳn, và đó là nguồn của rất nhiều bug.

# 3. Vì sao Python chọn cách dán nhãn
> Dán nhãn rẻ hơn chép đồ.

Khi train model, bạn có thể có một bảng số nặng vài GB. Viết `batch = data` mà phải chép cả bảng thì vừa chậm vừa hết bộ nhớ. Dán thêm một cái nhãn thì gần như không tốn gì.

Cái giá phải trả: hai tên có thể cùng chỉ một món đồ. Sửa món đồ qua tên này thì tên kia cũng thấy. C++ cũng có chuyện này khi bạn dùng con trỏ hoặc tham chiếu `&`, chỉ khác là C++ bắt bạn viết ra, còn Python thì lúc nào cũng vậy.

| | C++ | Python |
|---|---|---|
| `b = a` | Chép giá trị | Thêm một nhãn |
| Kiểu dữ liệu | Gắn với biến | Gắn với giá trị |
| Hai tên chung một thứ | Khi dùng `*` hoặc `&` | Luôn có thể xảy ra |

## Object, kiểu và tên

Ba khái niệm này đi theo bạn cả lộ trình, nên cần phân biệt rõ:

- **Object** là món đồ thật nằm trong bộ nhớ: số 5, chữ `"An"`, một list. Trong Python, **mọi thứ** đều là object, kể cả hàm.
- **Kiểu** (*type*) thuộc về object. Số 5 biết mình là `int`. Hỏi bằng `type(5)`.
- **Tên** (*name*) là cái nhãn trỏ tới một object. Bản thân cái tên không có kiểu, nên hôm nay dán lên số, mai dán lên chữ đều được.

:::chay ten_va_kieu.py
x = 5  #: Có một object số 5. Nhãn `x` dán lên nó.
print(type(x))  #: Hỏi "món đồ mà `x` đang chỉ vào thuộc kiểu gì". Ra `int`.
x = "năm"  #: Gỡ nhãn `x` khỏi số 5, dán sang object chữ. Trong C++ dòng này không biên dịch được vì `x` đã là `int`.
print(type(x))  #: Cùng cái tên, nhưng giờ chỉ vào món khác nên kiểu khác.
y = x  #: Không chép chữ nào cả. Chỉ dán thêm nhãn `y` lên đúng món mà `x` đang chỉ.
print(x is y)  #: `is` hỏi "có phải cùng **một** món không". Ra `True`.
:::

## Sửa được và không sửa được

Object chia làm hai loại, và đây là chỗ quyết định bạn có dính bug hay không:

| Loại | Gồm | Nghĩa là |
|---|---|---|
| **Không sửa được** (*immutable*) | số, chữ, `True/False`, `None`, tuple | Không có cách nào đổi ruột của nó. Muốn khác thì tạo món mới |
| **Sửa được** (*mutable*) | list, dict, set, và phần lớn object bạn tự viết | Đổi ruột ngay tại chỗ được, món vẫn là món đó |

Với số, `x = x + 1` luôn tạo ra số mới rồi dời nhãn, nên hai tên không bao giờ ảnh hưởng nhau. Với list, `b.append(3)` đổi ruột của chính món đồ, nên ai dán nhãn lên đó cũng thấy.

# 4. Nhìn từng cái nhãn
> Mũi tên cho thấy tên nào đang chỉ vào đâu. Đoán trước ở những dòng bị dừng lại.

:::lab
## Số
a = 5
b = a
a = 7
print(a, b)
? 4 | 7 7 | 5 5
## List
a = [1, 2]
b = a
b.append(3)
print(a)
? 4 | [1, 2] | [3]
## Gán lại list
a = [1, 2]
b = a
b = [9]
print(a)
? 4 | [9] | [1, 2, 9]
## Hoán đổi
x = "trà"
y = "sữa"
x, y = y, x
print(x, y)
? 4 | trà sữa | sữa sữa
:::

Số và chữ được ghi thẳng cạnh tên cho dễ đọc. List, dict và object khác thì vẽ riêng, có mũi tên.

So hai chương trình **List** và **Gán lại list**. `b.append(3)` đi theo nhãn tới món đồ rồi **sửa món đồ**. `b = [9]` thì **dời nhãn** sang món khác. Đây là khác biệt quan trọng nhất của cả bài.

Muốn biết hai tên có chung một món đồ không, dùng `is`. `a == b` hỏi "có bằng nhau không", `a is b` hỏi "có phải cùng một món không".

## Dòng `a, b = b, a` chạy thế nào

Trong C++ bạn cần biến tạm để đổi chỗ hai giá trị. Trong Python thì không, vì Python luôn làm **hết vế phải trước**:

1. Nhìn vế phải `b, a`: lấy món mà `b` đang chỉ, rồi món mà `a` đang chỉ, giữ cả hai lại.
2. Lúc này mới sang vế trái: dán nhãn `a` lên món thứ nhất, dán nhãn `b` lên món thứ hai.

Tới bước 2 thì cả hai món đã được giữ sẵn, nên không món nào bị mất. Quy tắc "phải trước, trái sau" đúng cho **mọi** phép gán trong Python.

# 5. Tự code: hoán đổi hai giá trị
> Trong C++ bạn cần biến tạm. Python có cách gọn hơn.

Khung `def hoan_doi(a, b):` là một hàm, giống hàm trong C++ nhưng không ghi kiểu. Giá trị vào nằm trong ngoặc, `return` đưa kết quả ra. Bạn chỉ việc thay dấu `...` bằng code của mình. Bài 8 sẽ nói kỹ về hàm.

`a, b = 1, 2` gán hai tên trong một dòng. Python tính hết vế phải trước, rồi mới dán nhãn.

:::code hoan-doi
:::

# 6. Trong AI: đừng chép tensor khi không cần
> Cùng một ý, chỉ là món đồ nặng hơn nhiều.

:::chay nhan_va_ban_chep.py
import sys  #: Lấy hộp dụng cụ `sys`, trong đó có hàm đo xem một object nặng bao nhiêu byte.

trong_so = [0.0] * 1_000_000  #: `[0.0]` là list có một số. Nhân với một triệu thì được list có một triệu số 0.0. Trọng số (*weights*) là các con số mà model học được.
ten_khac = trong_so  #: Dán thêm nhãn. Gần như không tốn thời gian, không tốn bộ nhớ.
ban_chep = trong_so.copy()  #: `.copy()` tạo ra một list **mới** và chép từng phần tử sang. Tốn bộ nhớ gấp đôi.

print("Cùng một món?", ten_khac is trong_so, ban_chep is trong_so)  #: `ten_khac` cùng một món với `trong_so` nên `True`. `ban_chep` là món khác nên `False`, dù ruột giống hệt.
print(f"Mỗi list nặng khoảng {sys.getsizeof(trong_so) / 1e6:.0f} MB")  #: `sys.getsizeof` trả về số byte. `1e6` là một triệu, chia ra để đổi sang MB. `:.0f` là không lấy số lẻ.

ten_khac[0] = 9.9  #: Đi theo nhãn `ten_khac` tới món đồ, sửa ô số 0 của món đồ đó.
print("Sửa qua ten_khac, trong_so[0] =", trong_so[0])  #: `trong_so` chỉ vào đúng món vừa bị sửa, nên cũng thấy 9.9.
print("ban_chep[0] vẫn là", ban_chep[0])  #: Bản chép là món riêng, không ai đụng tới.
:::

Một bug hay gặp: bạn viết `tot_nhat = model.weights` để giữ lại bản tốt nhất rồi train tiếp. Tới cuối, `tot_nhat` cũng đổi theo, vì nó chỉ là cái nhãn thứ hai trên cùng bộ trọng số. Muốn giữ lại thì phải chép thật.

# 7. Lỗi hay gặp
> Cả hai lỗi này đều chạy trót lọt, không báo gì.

:::hoi loi-1
Bạn muốn giữ lại điểm cũ trước khi thêm điểm mới. In ra gì?
```
cu = [7, 8]
moi = cu
moi.append(10)
print(len(cu))
```
- [ ] 2 :: Sẽ đúng nếu `moi = cu` chép list. Nhưng nó chỉ dán thêm nhãn.
- [x] 3 :: `moi` và `cu` cùng chỉ một list, nên thêm qua `moi` thì `cu` cũng thấy. Muốn có bản riêng thì viết `moi = cu.copy()`.
- [ ] Báo lỗi :: Không có gì sai cú pháp hay sai kiểu ở đây. Vì vậy lỗi này khó thấy.
:::

:::hoi loi-2
Vì sao không nên dùng `is` để so sánh hai số hoặc hai string?
- [ ] Vì `is` chạy chậm hơn `==` :: `is` thật ra rất nhanh. Vấn đề là nó hỏi một câu khác.
- [x] Vì `is` hỏi có cùng một món đồ không, chứ không hỏi có bằng nhau không :: Hai số bằng nhau vẫn có thể là hai món khác nhau trong bộ nhớ, tùy Python có dùng lại hay không. Chỉ dùng `is` với `None`, ví dụ `if x is None`.
- [ ] Vì `is` chỉ dùng được với list :: `is` dùng được với mọi thứ, chỉ là thường không phải câu bạn muốn hỏi.
:::

# 8. Bài tập
> Trước khi gõ, vẽ ra giấy các nhãn đang chỉ vào đâu.

:::baitap xoay-ba them-khong-sua cung-mon
:::

# 9. Kể lại bằng lời của bạn
> Giả sử bạn đang giải thích cho một người chỉ biết C++.

:::giaithich giai-thich
Vì sao `b = a` rồi `b.append(3)` làm `a` đổi theo, còn `b = a` rồi `b = [3]` thì không?
- Trong Python, tên là nhãn chỉ tới một object, không phải ô chứa giá trị.
- `b = a` không chép gì, chỉ cho `b` chỉ tới cùng object với `a`.
- `append` sửa chính object đó, nên nhìn từ tên nào cũng thấy.
- `b = [3]` dời nhãn `b` sang object khác, không đụng tới object cũ.
:::

:::hoi kt-1 tay
Sau đoạn này có bao nhiêu list trong bộ nhớ?
```
a = [1]
b = a
c = [1]
```
- [ ] 1 :: `a` và `c` bằng nhau, nhưng `[1]` được viết hai lần nên tạo ra hai list riêng.
- [x] 2 :: Mỗi lần viết `[1]` là một list mới. `b = a` không tạo thêm.
- [ ] 3 :: `b = a` chỉ thêm nhãn, không tạo list.
:::
