---
title: Rẽ nhánh với if
phase: 1
order: 4
summary: Thụt lề thay cho ngoặc nhọn, and và or dừng sớm, và cách viết điều kiện cho dễ đọc.
pattern: rẽ nhánh
needs: [so-va-chu]
mainTask: xep-loai
videos:
  - id: DZwmZ8Usvnk
    title: "Python Tutorial for Beginners 6: Conditionals and Booleans - If, Else, and Elif Statements"
    range: Dài 16:28, xem cả video
    why: Giải thích kỹ những giá trị bị coi là sai trong if.
    ask: Vì sao "if ds:" thường gọn hơn "if len(ds) > 0:"?
pcc: Chương 5, câu lệnh if | Bài tập nhiều và sát thực tế.
sources:
  - title: More Control Flow Tools
    url: https://docs.python.org/3/tutorial/controlflow.html
    note: if, elif, else và match
    checked: "2026-12-22"
---

# 1. Dòng nào được chạy
> Để ý khoảng trắng ở đầu dòng.

:::hoi doan-1
In ra gì?
```
tuoi = 15
if tuoi >= 18:
    print("A")
    print("B")
print("C")
```
- [ ] B, C :: Dòng in B thụt vào cùng mức với A nên nó thuộc về `if`.
- [x] C :: Điều kiện sai nên bỏ qua cả hai dòng thụt vào. Dòng cuối không thụt nên luôn chạy.
- [ ] Không in gì :: Dòng cuối nằm ngoài `if`, không phụ thuộc điều kiện.
:::

:::hoi nhac-1
Nhắc bài Số và chữ. In ra gì?
```
print("5" == 5)
```
- [ ] True :: Một bên là chữ, một bên là số. Python không tự đổi kiểu để so sánh.
- [x] False :: Khác kiểu nên khác nhau, và Python không báo lỗi. Đây là lý do quên `int()` sau `input()` rất khó thấy.
- [ ] Báo lỗi :: `==` giữa hai kiểu khác nhau chỉ ra False. `<` giữa chữ và số thì mới báo lỗi.
:::

# 2. Ngã ba đường
> Chương trình đi thẳng từ trên xuống. if là chỗ nó phải chọn đường.

Hãy nghĩ tới người gác cổng: "Có vé thì vào, có thẻ sinh viên thì mua vé nửa giá, còn lại thì mua vé đủ." Người gác hỏi **lần lượt** và dừng ở câu đầu tiên đúng.

`if`, `elif`, `else` làm đúng như vậy. `elif` là viết gọn của `else if`.

Trong C++, `{ }` cho biết phần nào thuộc về `if`. Trong Python, **thụt lề** làm việc đó. Quy ước là 4 dấu cách. Vì thế code Python thụt lề sai là code sai, không chỉ là xấu.

# 3. Vì sao thứ tự câu hỏi quan trọng
> Cùng những điều kiện đó, đổi chỗ là ra kết quả khác.

Giả sử điểm 9 và bạn hỏi `diem >= 5` trước `diem >= 8`. Câu đầu đã đúng nên Python dừng ở đó, và người 9 điểm bị xếp loại trung bình.

Quy tắc dễ nhớ: hỏi điều kiện **khó đạt nhất trước**.

Python còn cho viết điều kiện kép như trong toán: `5 <= diem < 8`. Trong C++, `5 <= diem < 8` cũng biên dịch được nhưng nghĩa hoàn toàn khác: nó so `true` hoặc `false` với 8, nên luôn đúng.

## Điều kiện là một giá trị

`diem >= 5` không phải là cú pháp đặc biệt của `if`. Nó là một phép tính, và kết quả là một object kiểu `bool`: `True` hoặc `False`. Bạn cất nó vào biến, trả về từ hàm, đưa cho hàm khác đều được.

| Viết | Hỏi |
|---|---|
| `a == b`, `a != b` | Bằng nhau, khác nhau |
| `a < b`, `a <= b` | Nhỏ hơn, nhỏ hơn hoặc bằng |
| `x in ds` | `x` có nằm trong `ds` không |
| `x is None` | `x` có phải là "chưa có gì" không |
| `not a` | Đảo ngược |
| `a and b` | Cả hai đều đúng |
| `a or b` | Ít nhất một cái đúng |

## Thứ gì được coi là đúng

`if` không bắt buộc phải nhận `True` hay `False`. Đưa gì vào nó cũng hỏi: "thứ này có rỗng không?" Các giá trị bị coi là **sai**: `False`, `None`, số `0`, chuỗi `""`, list `[]`, dict `{}`. Mọi thứ còn lại là **đúng**.

:::chay rong_hay_khong.py
gio_hang = []  #: List rỗng.
if gio_hang:  #: Không so sánh gì cả, chỉ hỏi "có gì trong đó không". List rỗng nên coi là sai, bỏ qua khối bên dưới.
    print("Thanh toán")
else:  #: `else` không có điều kiện. Nó nhận mọi trường hợp còn lại.
    print("Giỏ đang trống")
so_du = 0  #: Đây là cái bẫy: 0 đồng là một thông tin có thật, không phải "không có thông tin".
if so_du:  #: Số 0 bị coi là sai, nên người có 0 đồng bị xem như chưa có tài khoản.
    print("Có tài khoản")
if so_du is not None:  #: Muốn hỏi "có thông tin hay chưa" thì hỏi thẳng `is not None`. Lần này mới đúng ý.
    print("Có tài khoản, số dư", so_du)
:::

# 4. Đi theo từng nhánh
> Đoán xem dòng nào chạy tiếp theo.

:::lab
## Xếp loại
diem = 7
if diem >= 8:
    loai = "giỏi"
elif diem >= 5:
    loai = "đạt"
else:
    loai = "học lại"
print(loai)
? 4 -> | Dòng 3 | Dòng 7
## Sai thứ tự
diem = 9
if diem >= 5:
    loai = "đạt"
elif diem >= 8:
    loai = "giỏi"
print(loai)
? 6 | giỏi | đạt giỏi
## Dừng sớm
def kiem(x):
    print("hỏi", x)
    return x > 0

if kiem(-1) and kiem(5):
    print("cả hai")
print("xong")
? 7 "Dòng 'hỏi 5' có được in ra không? Dòng này in gì?" | hỏi 5, xong | cả hai, xong
## Giá trị thay thế
ten = ""
hien = ten or "Khách"
print(hien)
? 2 hien | '' | True
:::

`and` gặp vế sai là dừng luôn, không hỏi vế sau. `or` gặp vế đúng là dừng. Nhờ vậy viết được `if ds and ds[0] > 0:` mà không sợ list rỗng: list rỗng thì vế sau không bao giờ chạy.

Có dạng viết gọn trên một dòng: `loai = "đạt" if diem >= 5 else "học lại"`, giống `? :` của C++.

## Khối lệnh kết thúc ở đâu

Dấu hai chấm `:` báo "sau đây là một khối". Các dòng thụt vào cùng mức thuộc về khối đó. Dòng đầu tiên **lùi ra** là khối kết thúc.

```
if diem >= 5:
    print("đạt")        # thuộc if
    print("chúc mừng")  # vẫn thuộc if
print("xong")           # lùi ra: luôn chạy
```

Lỗi hay gặp là thụt nhầm dòng `print("xong")` vào trong. Python không báo lỗi, vì nó không biết ý bạn. Chương trình chỉ âm thầm làm sai.

# 5. Tự code: xếp loại điểm
> Nghĩ thứ tự trước khi gõ.

:::code xep-loai
:::

# 6. Trong AI: từ con số ra quyết định
> Model chỉ đưa ra con số. Ngưỡng nào thì hành động là do bạn viết if.

:::chay loc_thu_rac.py
def quyet_dinh(xac_suat_rac, nguong=0.9):  #: `nguong=0.9` là giá trị mặc định: người gọi không nói gì thì dùng 0.9.
    if xac_suat_rac >= nguong:  #: Câu khó đạt nhất hỏi trước.
        return "chặn"  #: `return` làm hai việc: đưa kết quả ra, và **thoát hàm ngay**. Các dòng dưới không chạy nữa.
    if xac_suat_rac >= 0.5:  #: Tới được đây nghĩa là câu trên đã sai. Vì vậy không cần viết lại "nhỏ hơn 0.9".
        return "đưa vào mục nghi ngờ"
    return "cho vào hộp thư"  #: Không câu nào đúng thì rơi xuống đây.

for thu, p in [("Trúng thưởng 1 tỷ", 0.98), ("Hóa đơn tháng 12", 0.61), ("Lịch họp nhóm", 0.03)]:  #: Mỗi món trong list là một cặp (tiêu đề, xác suất). Tách ra hai tên để đọc cho dễ.
    print(f"{thu:20} {p:.2f} -> {quyet_dinh(p)}")  #: `{thu:20}` in chữ rồi chèn khoảng trắng cho đủ 20 cột, để các dòng thẳng hàng. `{p:.2f}` là hai số lẻ.
:::

Hạ ngưỡng xuống 0.5 thì chặn được nhiều thư rác hơn, nhưng cũng chặn nhầm nhiều hơn. Phase 5 sẽ dạy cách đo để chọn ngưỡng thay vì đoán.

Để ý hàm trên dùng `return` sớm thay cho `elif`. Đã trả về rồi thì không cần `else` nữa, và code bớt thụt vào trong.

# 7. Lỗi hay gặp
> Lỗi đầu tiên không báo gì cả.

:::hoi loi-1
In ra gì?
```
mau = "xanh"
if mau == "đỏ" or "vàng":
    print("dừng")
else:
    print("đi")
```
- [x] dừng :: Python hiểu là `(mau == "đỏ") or ("vàng")`. Chuỗi `"vàng"` không rỗng nên luôn đúng. Phải viết `mau == "đỏ" or mau == "vàng"`, hoặc gọn hơn là `mau in ("đỏ", "vàng")`.
- [ ] đi :: Đọc bằng tiếng Việt thì đúng là vậy, nhưng `or` không tự lặp lại vế `mau ==`.
- [ ] Báo lỗi :: Cú pháp hoàn toàn hợp lệ nên Python không báo gì. Vì vậy lỗi này nguy hiểm.
:::

:::hoi loi-2 tay
Dòng nào **sai cú pháp** trong Python?
- [ ] `if x == 5:` :: Đây là cách viết đúng.
- [x] `if x = 5:` :: Một dấu bằng là gán. Python cấm gán trong `if` theo kiểu này, còn C++ cho phép và âm thầm làm sai.
- [ ] `if (x == 5):` :: Ngoặc thừa nhưng không sai.
:::

:::hoi loi-3
In ra gì?
```
x = 3
if x > 1:
    print("a")
if x > 2:
    print("b")
elif x > 0:
    print("c")
```
- [ ] a :: Dòng `if x > 2` là một câu hỏi mới, không liên quan tới `if` ở trên.
- [x] a, b :: Hai chữ `if` là hai lần hỏi riêng. `elif` chỉ gắn với `if` ngay trước nó.
- [ ] a, b, c :: `elif` chỉ được hỏi khi `if` ngay trước nó sai.
:::

# 8. Bài tập
> Bài khó hay gặp khi làm lịch hẹn và cả khi phỏng vấn.

:::baitap nam-nhuan tam-giac trung-lich
:::

# 9. Kiểm tra
> Trả lời xong là hết bài.

:::giaithich giai-thich
Vì sao viết `if ds and ds[0] == 1:` thì an toàn với list rỗng, còn `if ds[0] == 1 and ds:` thì không?
- `and` xét vế trái trước.
- Vế trái sai thì cả biểu thức chắc chắn sai, nên Python không tính vế phải.
- List rỗng bị coi là sai, nên `ds[0]` không được chạy.
- Đảo thứ tự thì `ds[0]` chạy trước và báo IndexError.
:::

:::hoi kt-1
In ra gì?
```
a = 0
print(a or "không có")
```
- [ ] 0 :: `or` chỉ giữ vế trái khi nó được coi là đúng. Số 0 bị coi là sai.
- [x] không có :: `or` trả về vế phải khi vế trái bị coi là sai. Cẩn thận: nếu 0 là một giá trị hợp lệ, cách viết này làm mất nó. Khi đó phải viết `if a is None`.
- [ ] True :: `or` trả về chính một trong hai giá trị, không phải True hay False.
:::
