---
title: Nhị phân và cách máy cất số
phase: 2
order: 1
summary: Mọi thứ trong máy đều là 0 và 1. Vì sao 0.1 + 0.2 lệch một chút, và float16 giúp model nhẹ đi một nửa.
pattern: đổi hệ số, đánh đổi độ chính xác lấy bộ nhớ
needs: [so-va-chu, vong-lap]
mainTask: doi-nhi-phan
lab:
  id: nhi-phan
  title: Đổi sang nhị phân
  text: Chia đôi liên tục và ghi lại số dư, xem từng bit hiện ra.
books:
  - "Computer Systems: A Programmer's Perspective | Randal Bryant, David O'Hallaron | Chương 2, phần Integer và Floating Point | Giải thích đầy đủ cách máy cất số âm và số thực. | https://csapp.cs.cmu.edu/"
videos:
  - "PZRI1IfStY0 | Floating Point Numbers - Computerphile | Computerphile | Cả video | Giải thích số thực trong máy bằng giấy bút, không cần biết code. | Vì sao không nên lưu tiền bằng float?"
sources:
  - "Floating-Point Arithmetic: Issues and Limitations | https://docs.python.org/3/tutorial/floatingpoint.html | Vì sao 0.1 không cất được chính xác"
  - "numpy.finfo | https://numpy.org/doc/stable/reference/generated/numpy.finfo.html | Giới hạn và độ chính xác của float16, float32, float64"
---

# 1. Tám công tắc đèn
> Mỗi công tắc chỉ có hai trạng thái: bật hoặc tắt.

:::hoi doan-1 tay
Tám công tắc biểu diễn được bao nhiêu trạng thái khác nhau?
- [ ] 16 :: Mỗi công tắc có 2 trạng thái, nhưng các công tắc kết hợp với nhau thì nhân chứ không cộng.
- [x] 256 :: 2 × 2 × ... tám lần. Tám công tắc là tám **bit**, gọi là một **byte**. Vì vậy một byte chứa được số từ 0 tới 255.
- [ ] 64 :: Đó là 8 × 8.
:::

:::hoi nhac-1
Nhắc bài Số và chữ. In ra gì?
```
print(0.1 + 0.2 == 0.3)
```
- [ ] True :: Về toán thì đúng, trong máy thì lệch ở chữ số thứ 17.
- [x] False :: Cuối bài này bạn sẽ biết chính xác vì sao.
- [ ] Báo lỗi :: So sánh hai số thực là hợp lệ, chỉ là không nên dùng `==`.
:::

# 2. Đếm khi chỉ có hai ngón tay
> Bạn đếm tới 9 rồi thêm một cột. Máy đếm tới 1 rồi thêm một cột.

Trong số 352, chữ số 3 đáng 300 vì nó ở cột trăm. Các cột là 100, 10, 1, mỗi cột gấp 10 lần cột bên phải.

Hệ nhị phân cũng vậy, mỗi cột gấp **2** lần: 8, 4, 2, 1. Số `1011` là 8 + 0 + 2 + 1 = 11.

Vì sao máy dùng hai trạng thái chứ không phải mười? Vì phân biệt "có điện" với "không có điện" thì rất chắc chắn, còn phân biệt mười mức điện áp thì dễ nhầm.

Lập trình viên hay viết gọn bằng hệ 16 (hex): cứ 4 bit thành một chữ, từ 0 tới 9 rồi a tới f. Màu `#ff8800` là ba byte: 255, 136, 0.

# 3. Số thực cất bằng dấu phẩy động
> Giống cách viết khoa học: 6,02 × 10²³.

## Bit, byte và các đơn vị

- **Bit**: một ô chỉ chứa 0 hoặc 1.
- **Byte**: 8 bit đi cùng nhau. Có 2⁸ = 256 cách xếp, nên một byte chứa được một số từ 0 tới 255.
- **KB, MB, GB, TB**: nghìn, triệu, tỷ, nghìn tỷ byte.

Công thức cần nhớ: **n bit cho 2ⁿ giá trị khác nhau**. 1 bit là 2, 8 bit là 256, 16 bit là 65 536, 32 bit là hơn 4 tỷ.

Mọi thứ trong máy đều là dãy bit. Dãy `01000001` là số 65, cũng là chữ `A`, cũng có thể là độ sáng của một điểm ảnh. Bit không tự nói nó là gì. **Kiểu dữ liệu** mới là lời dặn cách đọc.

## Số âm cất thế nào

Máy không có chỗ cho dấu trừ. Với 8 bit, người ta quy ước: cột cao nhất đáng **-128** thay vì +128. Vậy `11111111` là -128 + 127 = -1. Cách này gọi là **bù hai** (*two's complement*). Cái hay là phép cộng không cần biết số âm hay dương, cứ cộng bit như thường là ra đúng. Vì vậy `int8` chứa từ -128 tới 127, chứ không phải -127 tới 127.

:::chay bit_byte.py
print(bin(13), hex(255), int("1101", 2))  #: `bin` viết số ra nhị phân, `hex` ra hệ 16. `int(chữ, 2)` làm ngược lại: đọc chuỗi theo hệ 2.
print(13 & 1, 12 & 1)  #: `&` so từng cột, cả hai là 1 thì ra 1. `& 1` chỉ giữ cột cuối, nên hỏi được số lẻ hay chẵn.
print(1 << 10)  #: Đẩy bit 1 sang trái 10 cột. Mỗi cột là nhân 2, nên ra 2¹⁰ = 1024.
print("A".encode()[0], "ệ".encode())  #: Chữ `A` là một byte có giá trị 65. Chữ `ệ` trong UTF-8 là ba byte.
print((200 + 100) % 256)  #: Trong một byte, 200 + 100 không vừa. Phần tràn bị vứt, còn 44. Đó là **tràn số** (*overflow*). `int` của Python tự nới rộng nên không bị, nhưng NumPy thì có.
:::


Máy cất một số thực thành ba phần: dấu, phần số, và số mũ. Kiểu `float` của Python dùng 64 bit, trong đó phần số có 53 bit, tức khoảng 16 chữ số thập phân.

Vấn đề là 0,1 viết trong hệ nhị phân thì dài vô tận: 0,000110011001100..., giống 1/3 = 0,333... trong hệ thập phân. Máy buộc phải cắt bớt, nên cất một số **rất gần** 0,1. Cộng hai số gần đúng thì phần lệch lộ ra.

| Kiểu | Bit | Chữ số chính xác | Lớn nhất |
|---|---:|---:|---:|
| float64 | 64 | khoảng 16 | 10³⁰⁸ |
| float32 | 32 | khoảng 7 | 10³⁸ |
| float16 | 16 | khoảng 3 | 65 504 |
| bfloat16 | 16 | khoảng 2 | 10³⁸ |

:::hoi vi-sao tay
Vì sao bfloat16 được ưa dùng khi train model hơn float16, dù ít chính xác hơn?
- [ ] Vì nó nhẹ hơn :: Cả hai đều 16 bit.
- [x] Vì nó chứa được số lớn và số nhỏ như float32, đỡ bị tràn :: Gradient có thể rất nhỏ hoặc rất lớn. float16 quá 65 504 là thành vô cực, quá nhỏ thì thành 0.
- [ ] Vì nó chính xác hơn float16 ở các chữ số sau dấu phẩy, nên loss mượt hơn :: Ngược lại, nó dành bớt bit của phần số cho phần mũ.
:::

# 4. Chia đôi liên tục
> Số dư chính là các bit, đọc từ dưới lên.

:::thuat khoa=doi-nhi-phan
## Từ thập phân sang nhị phân
goi: doi(n)
nhap: n = 13 :: Số cần đổi
mau: Số tròn | n=64
mau: Toàn bit 1 | n=255
mau: Số 0 | n=0
kiem: 0 <= n <= 65535 :: Nhập số từ 0 tới 65535.
ve: day bit | sang=[0] | ten=Các bit đã tìm được
ve: bang [cot, bit] | hang=["giá trị cột", "bit"] | ten=Mỗi cột gấp đôi cột bên phải
bien: n, du
---
def doi(n):
    bit, cot, du = [], [], "-"  #= Chưa có bit nào  #: Cần đổi {n} sang nhị phân.
    while n > 0:  #= Còn lớn hơn 0 thì lặp
        du = n % 2  #= Số dư khi chia 2 là bit tiếp theo  #? {n} chia 2 dư mấy? | {n % 2} | {1 - n % 2}  #: {n} chia 2 được {n // 2}, dư {n % 2}.
        bit.insert(0, du)  #= Viết nó vào bên trái
        cot.insert(0, 2 ** len(cot))
        n //= 2  #= Lấy phần nguyên rồi chia tiếp  #: Viết {du} vào bên trái. Còn lại {n}.
    return "".join(map(str, bit)) or "0"  #= Về 0 thì xong  #: Kết quả: {"".join(map(str, bit)) or "0"}. Kiểm tra lại: {" + ".join(str(c) for c, b in zip(cot, bit) if b) or 0} = {sum(c * b for c, b in zip(cot, bit))}.
## Cất 0,1 bằng ít bit
goi: cat(x, so_bit)
nhap: x = 0.1 :: Số từ 0 tới 1
nhap: so_bit = 10 :: Số bit sau dấu phẩy
mau: Số vừa khít | x=0.625 | so_bit=6
mau: Nhiều bit hơn | x=0.1 | so_bit=16
kiem: 0 <= x < 1 and 1 <= so_bit <= 20 :: x từ 0 tới dưới 1, tối đa 20 bit.
ve: day bit | sang=[len(bit) - 1] if bit else [] | ten=Các bit sau dấu phẩy, cột đầu là 1/2, rồi 1/4, 1/8...
ve: duong {"còn lệch": lech} | ten=Phần còn lệch sau mỗi bit
bien: dang_co
---
def cat(x, so_bit):
    bit, dang_co, lech = [], 0.0, [x]  #: Ghép {x} từ các mảnh 1/2, 1/4, 1/8...
    for k in range(1, so_bit + 1):
        manh = 1 / 2 ** k
        if dang_co + manh <= x:  #: Thêm mảnh 1/{2 ** k} thì được {dang_co + manh:.6f}. || Chưa vượt, lấy: bit 1. || Vượt quá, bỏ: bit 0.
            bit.append(1)
            dang_co += manh
        else:
            bit.append(0)
        lech.append(x - dang_co)
    return dang_co  #: Với {so_bit} bit, máy cất được {dang_co}. {"Vừa khít." if dang_co == x else f"Lệch {x - dang_co:.2g} so với {x}."}
:::

Chương trình thứ hai chính là câu trả lời cho `0.1 + 0.2`: dù thêm bao nhiêu bit, phần lệch chỉ nhỏ đi chứ không bao giờ về 0. Còn 0,625 = 1/2 + 1/8 thì vừa khít.

# 5. Tự code: đổi sang nhị phân
> Không dùng `bin()` hay `format()`.

:::code doi-nhi-phan
:::

# 6. Trong AI: một model 7 tỷ tham số nặng bao nhiêu
> Chỉ cần một phép nhân.

:::chay nang_bao_nhieu.py
so_tham_so = 7_000_000_000  #: Một model 7 tỷ tham số, kiểu "7B" hay thấy trong tên model.
for kieu, bit in [("float32", 32), ("bfloat16", 16), ("int8", 8), ("int4", 4)]:  #: Bốn cách cất, từ kỹ tới gọn.
    gb = so_tham_so * bit / 8 / 1e9  #: Số tham số × số bit, chia 8 ra byte, chia 1e9 ra GB. Chỉ có vậy.
    print(f"{kieu:>8}: {gb:5.1f} GB")

# Đổi một số thực sang int8: chỉ còn 256 mức
trong_so = [0.82, -0.31, 0.05, -1.20]  #: Giờ thử nén thật bốn con số.
buoc = max(abs(w) for w in trong_so) / 127  #: Lấy số có độ lớn nhất chia cho 127, ra độ dài của một nấc thang. `int8` có 127 nấc mỗi bên.
nen = [round(w / buoc) for w in trong_so]  #: Mỗi số nằm ở nấc thứ mấy, làm tròn tới nấc gần nhất. Chính chỗ `round` này làm mất chính xác.
print("Nén :", nen)
print("Mở  :", [round(q * buoc, 3) for q in nen])  #: Nhân ngược lại để lấy số gần đúng. So với bản gốc: lệch chút ít, không số nào lệch quá nửa nấc.
:::

Đó là **quantization**: cất tham số bằng ít bit hơn, chấp nhận sai số nhỏ, để model 28 GB chạy được trên laptop. Phase 7 sẽ làm kỹ.

# 7. Lỗi hay gặp
> Đừng so hai số thực bằng dấu bằng.

:::hoi loi-1
In ra gì?
```
tong = 0.0
for _ in range(10):
    tong += 0.1
print(tong == 1.0, round(tong, 6) == 1.0)
```
- [ ] True True :: Mười lần cộng là mười lần dồn sai số.
- [x] False True :: `tong` là 0.9999999999999999. So số thực thì dùng `math.isclose`, hoặc làm tròn trước.
- [ ] False False :: Sai số nhỏ hơn 0,000001 nhiều nên làm tròn xong thì bằng.
:::

:::hoi loi-2
Cộng một số rất nhỏ vào một số rất lớn. In ra gì?
```
print(1e16 + 1 - 1e16)
```
- [ ] 1.0 :: Float64 chỉ có khoảng 16 chữ số, mà 10¹⁶ + 1 cần 17.
- [x] 0.0 :: Số 1 bị nuốt mất khi cộng vào 10¹⁶. Vì vậy khi cộng nhiều số, người ta cộng số nhỏ trước, và công thức softmax phải viết cẩn thận.
- [ ] Báo OverflowError :: Số này còn rất xa giới hạn 10³⁰⁸.
:::

# 8. Bài tập
> Tính tay một ví dụ nhỏ trước.

:::baitap tu-nhi-phan dem-bit-khac nen-int8
:::

# 9. Kiểm tra
> Giải thích cho người chưa học lập trình.

:::giaithich giai-thich
Vì sao trong Python `0.1 + 0.2` không đúng bằng `0.3`?
- Máy cất số bằng các bit, mỗi bit sau dấu phẩy đáng 1/2, 1/4, 1/8...
- 0,1 không ghép được chính xác từ các mảnh đó, dù dùng bao nhiêu bit.
- Máy cắt bớt nên chỉ cất số rất gần 0,1 và rất gần 0,2.
- Cộng hai số gần đúng ra một số hơi khác số gần đúng của 0,3.
:::

:::hoi kt-1 tay
Số nhị phân `10110` bằng bao nhiêu?
- [ ] 26 :: Cộng lại các cột: 16 + 0 + 4 + 2 + 0.
- [x] 22 :: 16 + 4 + 2.
- [ ] 13 :: Đó là `1101`.
:::
