---
title: Số, chữ và đúng sai
phase: 1
order: 3
summary: Vì sao 0.1 + 0.2 không bằng 0.3, và string trong Python khác char[] ở đâu.
pattern: kiểu dữ liệu, sai số
needs: [bien]
mainTask: gio-phut-giay
videos:
  - id: k9TUPpGqYTo
    title: "Python Tutorial for Beginners 2: Strings - Working with Textual Data"
    range: Dài 21:12, xem cả video
    why: Đi qua hầu hết method của string bạn sẽ dùng hằng ngày.
    ask: s.replace(...) có sửa s không?
pcc: Chương 2, phần string và số | Có nhiều bài tập nhỏ về f-string.
sources:
  - title: Floating-Point Arithmetic, Issues and Limitations
    url: https://docs.python.org/3/tutorial/floatingpoint.html
    note: Cách máy lưu 0.1, vì sao cộng ba lần 0.1 không ra 0.3, và math.isclose
    checked: "2026-12-22"
---

# 1. Phép cộng này đúng hay sai
> Trả lời theo cảm giác trước.

:::hoi doan-1
In ra gì?
```
print(0.1 + 0.2 == 0.3)
```
- [ ] True :: Trên giấy thì đúng. Trong máy, 0.1 và 0.2 đều bị lưu lệch đi một chút, cộng lại thì lệch khác với 0.3.
- [x] False :: Máy lưu số theo hệ 2. 0.1 trong hệ 2 dài vô hạn nên phải cắt bớt. C++ với `double` cũng ra đúng như vậy.
- [ ] Báo lỗi :: So sánh hai số thực là phép tính hợp lệ, chỉ là kết quả không như bạn chờ đợi.
:::

:::hoi nhac-1
Nhắc bài trước. In ra gì?
```
a = "trà"
b = a
a = a + " sữa"
print(b)
```
- [x] trà :: `a + " sữa"` tạo ra string mới rồi dán nhãn `a` sang đó. `b` vẫn chỉ string cũ.
- [ ] trà sữa :: Phép `+` không sửa string cũ. String trong Python không sửa được.
- [ ] Báo lỗi :: Cộng hai string là nối chúng lại.
:::

# 2. Bốn loại giá trị cơ bản
> Hầu như mọi dữ liệu đều bắt đầu từ bốn loại này.

- **int**: số nguyên. Trong C++, `int` tràn số khi vượt khoảng 2 tỷ. Trong Python, số nguyên dài bao nhiêu cũng được.
- **float**: số thực, giống `double` của C++, giữ được khoảng 15 đến 17 chữ số.
- **str**: chữ. Đặt trong `"..."` hay `'...'` đều như nhau. Không có kiểu `char` riêng, một ký tự là string dài 1.
- **bool**: `True` hoặc `False`, viết hoa chữ đầu.

Thêm một giá trị đặc biệt là `None`, nghĩa là "chưa có gì", gần với `nullptr`.

# 3. Vì sao có hai phép chia
> Chỗ này người quen C++ hay vấp.

Trong C++, `7 / 2` ra 3 vì cả hai là số nguyên. Quên mất điều đó là mất luôn phần lẻ mà không ai báo.

Python tách thành hai dấu để bạn nói rõ ý mình:

| Viết | Ra | Nghĩa |
|---|---|---|
| `7 / 2` | `3.5` | Chia thường, luôn ra float |
| `7 // 2` | `3` | Chia lấy phần nguyên, làm tròn xuống |
| `7 % 2` | `1` | Phần dư |
| `2 ** 10` | `1024` | Lũy thừa |

Làm tròn **xuống** nghĩa là `-7 // 2` ra `-4`, không phải `-3` như C++.

## Vì sao 0.1 + 0.2 không bằng 0.3

Máy lưu số thực bằng **nhị phân**, và chỉ có 64 bit cho mỗi số. Trong hệ thập phân, 1/3 là 0.3333... viết mãi không hết. Trong hệ nhị phân, 0.1 cũng vậy: 0.000110011001100... lặp vô hạn. Hết 64 bit thì phải cắt.

Nên `0.1` trong máy thật ra là một số rất gần 0.1, lệch khoảng 1 phần 10 mũ 17. Cộng hai số lệch lại thì ra một số lệch hơn chút nữa. Đây không phải lỗi của Python. C++, JavaScript, Java đều vậy, vì cùng dùng chuẩn IEEE 754.

Hai quy tắc rút ra:
- **Đừng so float bằng `==`.** Dùng `math.isclose(a, b)`.
- **Đừng lưu tiền bằng float.** Lưu số đồng bằng `int`.

## Đổi qua lại giữa chữ và số

Dữ liệu từ bàn phím, file, mạng đều tới dưới dạng **chữ**. Muốn tính thì phải đổi.

:::chay doi_kieu.py
s = "42"  #: Có nháy nên là chữ gồm ký tự `4` và ký tự `2`, chưa phải số bốn mươi hai.
print(s + s)  #: Với chữ, `+` là **nối**. Ra `4242`.
print(int(s) + int(s))  #: `int(s)` tạo ra số nguyên từ chữ. Giờ `+` là cộng. Ra `84`.
print(s * 3)  #: Nhân chữ với số là lặp lại. Ra `424242`.
print(float("3.5"), int(3.9))  #: `float` đổi chữ ra số thực. `int` trên số thực thì **cắt** phần lẻ, không làm tròn, nên 3.9 thành 3.
print(str(42) + " tuổi")  #: Muốn nối số với chữ thì đổi số thành chữ trước. Viết `42 + " tuổi"` sẽ báo `TypeError`.
print(bool(0), bool(""), bool("0"))  #: Đổi ra đúng sai: số 0 và chữ rỗng là `False`. Chữ `"0"` có một ký tự nên là `True`.
:::

# 4. Xem từng phép tính
> Chú ý chữ có nháy và số không có nháy.

## Vị trí trong chuỗi

Chuỗi là một dãy ký tự có đánh số, bắt đầu từ **0**:

```
 T   r   ọ   n   g
 0   1   2   3   4
-5  -4  -3  -2  -1
```

`s[0]` là `T`. `s[-1]` là `g`, đếm ngược từ cuối. `s[1:4]` lấy từ số 1 tới **trước** số 4, ra `rọn`. Bỏ trống đầu nào thì hiểu là lấy hết phía đó: `s[2:]` là từ số 2 tới cuối.

Vì sao lại dừng **trước** số cuối? Vì nhờ vậy độ dài của lát cắt đúng bằng `4 - 1 = 3`, và `s[:2] + s[2:]` luôn ghép lại thành chuỗi gốc, không thừa không thiếu.


:::lab
## Chia
giay = 3725
gio = giay // 3600
con = giay % 3600
phut = con // 60
print(gio, phut)
? 5 | 1 125 | 1.03 62
## Chữ
ten = "Trọng"
dau = ten[0]
cuoi = ten[-1]
giua = ten[1:3]
print(dau, giua, cuoi)
? 5 | T rọn g | T rọ n
## Method của chữ
s = "  Xin Chào  "
t = s.strip().lower()
print(t)
print(len(s), len(t))
? 4 | 8 8 | 12 12
## Số lớn
x = 2 ** 100
y = x + 1
print(y - x)
? 3 | 0 | Tràn số
:::

`ten[1:3]` gọi là **slice**, lấy từ vị trí 1 tới **trước** vị trí 3. Vị trí âm đếm từ cuối, `-1` là chữ cuối cùng.

String **không sửa được**. `ten[0] = "X"` sẽ báo lỗi. Muốn đổi thì tạo string mới, ví dụ `"X" + ten[1:]`.

`f"..."` là cách chèn giá trị vào chữ: `f"{phut:02}"` in số phút với ít nhất 2 chữ số, thiếu thì thêm số 0 ở trước.

# 5. Tự code: đổi giây ra giờ
> Dùng // và %, rồi ghép lại bằng f-string.

:::code gio-phut-giay
:::

# 6. Trong AI: số thực bị cắt bớt
> Model lớn dùng số ít chữ số hơn để chạy nhanh hơn. Có cái giá của nó.

:::chay sai_so.py
import math  #: Hộp dụng cụ toán, trong đó có hàm so hai số thực.
import struct  #: Hộp dụng cụ đổi giữa số và các byte thật trong máy.

def cat(x, kieu):  #: Tạo hàm tên `cat`, nhận số `x` và kiểu muốn lưu.
    """Lưu x bằng ít byte hơn rồi đọc lại. e: 2 byte, f: 4 byte, d: 8 byte"""  #: Chữ trong ba dấu nháy ngay dưới `def` là phần mô tả hàm, gọi là *docstring*. Máy không làm gì với nó, chỉ để người đọc hiểu.
    return struct.unpack(kieu, struct.pack(kieu, x))[0]  #: Đọc từ trong ra: `pack` ép `x` vào đúng số byte của kiểu đó, phần thừa bị cắt. `unpack` đọc các byte đó ngược lại thành số. `[0]` vì `unpack` luôn trả về một tuple, dù chỉ có một số.

for ten, kieu in [("float64", "d"), ("float32", "f"), ("float16", "e")]:  #: Mỗi món trong list là một cặp. `ten, kieu` tách cặp đó ra hai tên.
    print(f"{ten}: 0.1 thành {cat(0.1, kieu):.20f}")  #: `:.20f` in 20 chữ số lẻ để lộ ra phần sai. Càng ít byte, sai càng sớm.

tong = sum([0.1] * 10)  #: `[0.1] * 10` là list có mười số 0.1. Mỗi số lệch một tí, cộng mười lần thì thấy được.
print("Cộng 0.1 mười lần:", tong)
print("tong == 1.0      ->", tong == 1.0)  #: So bằng `==` là hỏi "có giống **từng bit** không". Ra `False`.
print("math.isclose     ->", math.isclose(tong, 1.0))  #: Hỏi "có đủ gần nhau không". Đây mới là câu cần hỏi với số thực.
:::

Khi train, người ta hay dùng float16 hoặc các kiểu gọn hơn để tiết kiệm bộ nhớ GPU. Vì vậy test cho code AI gần như không bao giờ so float bằng `==`, mà hỏi "có đủ gần nhau không".

# 7. Lỗi hay gặp
> Ba lỗi này xuất hiện ngay trong tuần đầu.

:::hoi loi-1
In ra gì?
```
diem = "8"
print(diem * 3)
```
- [ ] 24 :: `diem` là chữ vì có nháy. Nhân chữ với 3 là lặp lại 3 lần.
- [x] 888 :: Muốn tính toán thì đổi sang số trước: `int(diem) * 3`. Mọi thứ đọc từ `input()` hay từ file đều là chữ.
- [ ] Báo lỗi :: Cộng chữ với số thì lỗi, còn nhân chữ với số nguyên thì Python hiểu là lặp lại.
:::

:::hoi loi-2
Người viết muốn bỏ khoảng trắng. In ra gì?
```
s = " a "
s.strip()
print(len(s))
```
- [x] 3 :: `strip()` trả về string mới, không sửa `s`. Kết quả đó không được giữ lại nên mất luôn. Phải viết `s = s.strip()`.
- [ ] 1 :: Sẽ đúng nếu viết `s = s.strip()`. String không sửa được nên không method nào đổi được chính nó.
- [ ] Báo lỗi :: Gọi method rồi bỏ kết quả là hợp lệ. Python không cảnh báo.
:::

:::hoi loi-3
Cái nào bị coi là sai khi đứng trong `if`?
```
for x in ["0", 0, " "]:
    if not x:
        print(repr(x))
```
- [ ] '0' :: Chuỗi `"0"` có một ký tự, không rỗng, nên được coi là đúng.
- [x] 0 :: Số 0, string rỗng, list rỗng và `None` bị coi là sai. `"0"` và `" "` đều có ký tự nên là đúng.
- [ ] '0', 0, ' ' :: Chỉ có số 0. Hai cái kia là string có ký tự bên trong.
:::

# 8. Bài tập
> Bài khó nhất dùng lại ý ở bước 6.

:::baitap dem-chu doi-xung gan-bang
:::

# 9. Kiểm tra
> Giải thích ngắn gọn, bằng lời của bạn.

:::giaithich giai-thich
Vì sao `0.1 + 0.2 == 0.3` ra False, và bạn sẽ so hai số thực bằng cách nào?
- Máy lưu số thực theo hệ 2 với số chữ số có hạn.
- 0.1 trong hệ 2 dài vô hạn nên bị cắt, giá trị lưu lệch một chút.
- Các sai số nhỏ cộng lại làm hai vế khác nhau ở những chữ số cuối.
- So bằng khoảng cách: đủ gần thì coi như bằng, ví dụ `math.isclose`.
:::

:::hoi kt-1
In ra gì?
```
print(-7 // 2, -7 % 2)
```
- [ ] -3, -1 :: Đó là kết quả của C++, làm tròn về phía 0. Python làm tròn xuống.
- [x] -4, 1 :: Làm tròn xuống nên ra -4. Phần dư luôn làm cho `-4 * 2 + 1` bằng `-7`.
- [ ] -3.5, 1 :: `//` lấy phần nguyên, không giữ phần lẻ.
:::
