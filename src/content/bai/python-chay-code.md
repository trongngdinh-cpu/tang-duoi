---
title: Python chạy code của bạn thế nào
phase: 1
order: 1
summary: Từ lúc bạn nhấn Enter tới lúc chữ hiện lên màn hình, có chuyện gì xảy ra bên trong.
pattern: stack
mainTask: gio-hoc
lab:
  id: may-ao-python
  title: Máy ảo Python
  text: Xem source code được dịch ra bytecode rồi chạy từng lệnh, với stack và bảng tên.
videos:
  - id: cSSpnq362Bk
    title: "James Bennett - A Bit about Bytes: Understanding Python Bytecode - PyCon 2018"
    channel: "PyCon 2018"
    start: 0
    range: Chưa xác minh mốc thời gian, xem từ đầu
    why: Các kênh ưu tiên chưa có video nào đi vào bytecode, nên chọn bài nói này. Video từ năm 2018 nên tên một số lệnh đã khác bản 3.14, nhưng cách stack hoạt động vẫn vậy.
    ask: Vì sao máy ảo cần một stack để tính 3 * 30?
books:
  - title: Python Crash Course, bản 3
    author: Eric Matthes
    part: Chương 1 (cài đặt, chạy file đầu tiên) và chương 2 (biến, kiểu dữ liệu)
    why: Đọc để làm quen cú pháp. Sách không nói về bytecode, phần đó bạn vừa học ở đây.
    url: https://nostarch.com/python-crash-course-3rd-edition
sources:
  - title: Python Glossary, mục bytecode
    url: https://docs.python.org/3/glossary.html#term-bytecode
    note: Định nghĩa bytecode, file .pyc và việc bytecode thay đổi theo phiên bản
    checked: "2026-12-22"
  - title: Tài liệu module dis
    url: https://docs.python.org/3/library/dis.html
    note: Ý nghĩa của từng lệnh bytecode trong phần minh họa
    checked: "2026-12-22"
  - title: Python cho Windows
    url: https://www.python.org/downloads/windows/
    note: Python install manager và các bản phát hành
    checked: "2026-12-22"
---

# 1. Đoán xem màn hình hiện gì
> Hai file dưới đây chỉ khác nhau một chút. Đoán trước, chưa cần biết Python.

:::hoi doan-1
File thứ nhất. Dòng 3 cộng số 5 với chữ `"5"`. Chạy file này thì màn hình hiện gì?
```
a = 5
print(a)
print(a + "5")
print("xong")
```
- [ ] Chỉ báo lỗi, không hiện số 5 :: Trình biên dịch C++ sẽ dừng bạn ngay từ đầu như vậy. Python thì chỉ phát hiện lỗi này khi chạy tới dòng 3, lúc đó dòng 2 đã in xong.
- [x] Hiện 5, rồi báo lỗi :: Dòng 1 và 2 chạy bình thường. Tới dòng 3, Python không biết cộng số với chữ nên dừng. Dòng 4 không bao giờ được chạy.
- [ ] Hiện 5, 10, xong :: Python không tự đổi chữ `"5"` thành số 5. Nó coi đó là hai kiểu khác nhau và báo lỗi.
- [ ] Hiện 5, 55, xong :: JavaScript sẽ làm vậy, Python thì không. Nó báo lỗi thay vì đoán ý bạn.
:::

:::hoi doan-2
File thứ hai. Dòng cuối thiếu dấu đóng ngoặc. Lần này thì sao?
```
a = 5
print(a)
print("xong"
```
- [ ] Hiện 5, rồi báo lỗi :: Đúng nếu Python đọc tới đâu chạy tới đó. Nhưng lần này số 5 không hề hiện ra.
- [x] Chỉ báo lỗi, không hiện số 5 :: Lỗi nằm ở dòng 3, vậy mà dòng 2 cũng không được chạy. Có việc gì đó đã xảy ra với cả file trước khi dòng đầu tiên chạy.
- [ ] Hiện 5 và xong, Python tự thêm ngoặc :: Python không tự sửa code. Nó báo dấu ngoặc chưa được đóng.
:::

File thứ nhất kịp in số 5, file thứ hai thì không, dù cả hai đều sai. Học hết chặng này bạn sẽ giải thích được vì sao.

# 2. Hai cách nấu theo công thức tiếng nước ngoài
> Bạn có một công thức viết bằng tiếng Ý. Đầu bếp chỉ hiểu tiếng Việt.

**Cách thứ nhất:** thuê người dịch cả công thức sang tiếng Việt, in ra giấy. Từ đó đầu bếp cứ cầm tờ giấy mà nấu, không cần người dịch nữa. Đây là cách của C++.

**Cách thứ hai:** thuê một phụ bếp biết tiếng Ý. Anh ta đọc cả công thức một lượt, ghi lại thành các động tác ngắn trên giấy nhớ, rồi tự tay làm từng động tác. Lần nào nấu cũng cần có anh ta. Đây là cách của Python.

| Trong bếp | Trong máy |
|---|---|
| Công thức tiếng Ý | **Source code**, file `.py` bạn viết. Chỉ là chữ, không tự chạy được |
| Phụ bếp | **Interpreter**, chương trình tên `python` mà bạn cài vào máy |
| Giấy nhớ ghi động tác ngắn | **Bytecode**, dãy lệnh đơn giản |
| Lúc anh ta làm từng động tác | **Máy ảo** bên trong interpreter |

Phụ bếp đọc **cả** công thức trước khi bắt tay vào làm. Nếu có câu sai ngữ pháp tới mức không hiểu nổi, anh ta trả lại công thức luôn, chưa đập quả trứng nào. Còn nếu câu nào cũng đọc được nhưng tới giữa chừng mới thấy "trộn trứng với cái nồi", thì phần trước đó đã nấu rồi.

Quay lại bước 1: file nào ứng với trường hợp nào?

# 3. CPU không đọc được chữ bạn gõ
> CPU chỉ hiểu machine code, tức là các lệnh dạng số nhị phân. Phải có ai đó đứng giữa.

Người ta từng viết thẳng machine code. Mỗi loại CPU có bộ lệnh riêng, nên đổi máy là viết lại từ đầu. Ngôn ngữ lập trình ra đời để bạn viết một thứ gần tiếng người hơn, còn việc dịch thì giao cho chương trình khác.

:::khung Paths
:::

Khác nhau ở chỗ **CPU chạy cái gì**. Với C++, CPU chạy chính chương trình của bạn. Với Python, CPU chạy interpreter, còn interpreter thì đọc bytecode của bạn và làm theo.

| | C++ | Python |
|---|---|---|
| Dịch lúc nào | Một lần, trước khi chạy | Mỗi khi chạy file `.py` |
| Dịch ra gì | Machine code cho đúng loại CPU đó | Bytecode cho máy ảo của Python |
| Máy khác cần gì | File chạy đúng loại máy | Có cài Python |
| Sai kiểu dữ liệu | Báo lúc dịch | Báo lúc chạy tới dòng đó |
| Tốc độ chạy | Nhanh | Chậm hơn, vì có thêm một lớp ở giữa |
| Sửa rồi chạy lại | Phải dịch lại | Chạy luôn |

**Sao Python không dịch thẳng ra machine code?** Vì khi dịch dòng `c = a + b`, nó chưa biết `a` và `b` là số hay chữ. Trong C++ bạn khai báo `int a` nên compiler biết chắc. Python chỉ biết khi chạy tới nơi, nên nó để lại một lệnh chung là "cộng hai thứ này", rồi lúc chạy mới xem đó là gì.

Vì vậy câu "Python không compile" là sai. Nó có compile, chỉ là không ra machine code.

## Vài từ phải hiểu trước khi đi tiếp

**Lập trình** (*programming*) là viết ra các bước để máy làm theo. Máy không đoán ý. Nó làm đúng chữ bạn viết, kể cả khi chữ đó sai.

**Ngôn ngữ lập trình** (*programming language*) là bộ quy tắc viết các bước đó: từ nào có nghĩa gì, dấu nào đặt ở đâu. Python là một ngôn ngữ như vậy.

**Terminal** là cửa sổ để ra lệnh cho máy bằng chữ thay vì bấm chuột. Gõ `python bai1.py` nghĩa là: "chạy chương trình tên `python`, đưa cho nó file `bai1.py`".

**IDE** hay trình soạn thảo như VS Code là chỗ bạn **viết** code. Nó tô màu, gạch đỏ chỗ sai. Nhưng khi bạn bấm nút Run, nó cũng chỉ gõ hộ lệnh `python bai1.py` vào terminal. Người thật sự chạy code vẫn là interpreter.

Vì vậy khi có lỗi "python is not recognized", lỗi không nằm ở code. Máy đang nói: tôi không tìm thấy chương trình tên `python`.

## Ba dòng code đầu tiên của bạn

Trước khi xem máy ảo, cần đọc được mấy dòng này. Bấm Chạy rồi đọc lời giảng bên dưới.

:::chay ba_dong.py
gia = 25  #: Tạo số 25, rồi đặt cho nó cái tên `gia`. Dấu `=` ở đây **không** phải "bằng nhau" như trong toán. Nó là một mệnh lệnh: "từ giờ, `gia` là tên của thứ bên phải". Không cần khai báo kiểu như `int gia` trong C++, và cuối dòng không có dấu chấm phẩy.
so_luong = 3  #: Tên có nhiều từ thì nối bằng dấu gạch dưới. Đây là thói quen chung của người viết Python.
tien = gia * so_luong  #: Luôn đọc vế **phải** trước. Python tìm xem `gia` là gì, `so_luong` là gì, nhân lại được 75, rồi mới đặt tên `tien` cho kết quả.
print("Tổng tiền:", tien)  #: `print` là một **hàm** có sẵn: gọi tên nó, bỏ đồ vào trong ngoặc, nó đưa ra màn hình. Dấu phẩy ngăn hai món. `"Tổng tiền:"` có nháy nên là chữ, in y nguyên. `tien` không có nháy nên Python đi tìm xem tên đó đang chỉ vào gì.
print("tien")  #: Có nháy thì chỉ là bốn chữ cái t, i, e, n. Đây là chỗ người mới hay nhầm nhất.
:::

Thử sửa `gia = 25` thành `gia = 40` rồi chạy lại. Sau đó thử xóa một dấu nháy, xem Python nói gì.

# 4. Đọc file, dịch, rồi chạy từng lệnh
> Đây là bytecode thật mà Python 3.14 sinh ra. Bấm Tiến để đi từng bước, đoán trước khi máy ảo tính.

## Chuyện gì xảy ra khi bạn gõ `python bai1.py`

Có bốn việc, luôn theo thứ tự này:

1. **Đọc file.** Interpreter mở `bai1.py`, đọc toàn bộ chữ trong đó vào bộ nhớ. Lúc này code của bạn chỉ là một chuỗi ký tự dài.
2. **Phân tích** (*parse*). Nó chia chữ thành từng mảnh có nghĩa: `gia`, `=`, `25`. Rồi kiểm tra các mảnh ghép lại có đúng ngữ pháp không. Thiếu ngoặc, sai thụt lề thì dừng ở đây với `SyntaxError`, chưa dòng nào được chạy.
3. **Dịch ra bytecode** (*compile*). Mỗi dòng thành vài lệnh rất đơn giản, kiểu "lấy số 25", "đặt tên gia".
4. **Máy ảo chạy từng lệnh** (*execute*). Nó là một vòng lặp lớn viết bằng C: lấy lệnh tiếp theo, làm, rồi lại lấy lệnh tiếp theo, cho tới hết.

Lỗi lúc chạy như chia cho 0 chỉ lộ ra ở việc thứ tư, đúng khi máy ảo tới dòng đó. Vì vậy phần phía trên đã chạy xong và đã in ra rồi.


:::khung BytecodeLab
:::

## Thử theo thứ tự này

1. **Phép tính.** Để ý lúc nào bytecode hiện ra đủ, lúc nào lệnh đầu tiên mới chạy.
2. **Compiler tính sẵn.** Source code có `2 + 3 * 4`. Tìm trong bytecode xem phép cộng và phép nhân đi đâu rồi.
3. **Lỗi giữa chừng.** Đây là file thứ nhất ở bước 1. Xem ô Kết quả in ra ở đúng lúc báo lỗi.

## Ba thứ nằm trong máy ảo

**Stack** là chỗ để tạm giá trị đang tính. Bạn đã gặp nó trong DSA: đặt lên trên cùng, lấy cũng từ trên cùng. Phép nhân lấy hai giá trị trên cùng ra, rồi đặt kết quả lại.

**Bảng tên** nhớ tên nào đang gắn với giá trị nào. Trong C++, `int a = 5` tạo ra một ô nhớ tên `a`, chỉ chứa được `int`. Trong Python, `a = 5` tạo ra giá trị 5 rồi dán nhãn `a` lên nó. Nhãn thì dán sang thứ khác được, kể cả một đoạn chữ.

**Danh sách lệnh** được chạy lần lượt từ trên xuống. Vì cả file đã dịch xong từ trước nên lỗi cú pháp lộ ra trước khi có lệnh nào chạy.

# 5. Viết chương trình đầu tiên
> Code chạy ngay trong trang. Sai thì sửa, không hỏng gì cả.

## Đồ nghề

```python
ten = input("Tên: ")     # chờ bạn gõ, luôn trả về string
tuoi = int("19")         # đổi string "19" thành số 19
print(f"{ten}, {tuoi}")  # f-string: chèn giá trị vào chỗ { }
```

Python không cần khai báo kiểu, không cần dấu chấm phẩy, không cần hàm `main`. Phần sau dấu `#` là ghi chú, giống `//` trong C++.

## Đề bài

:::code gio-hoc
:::

## Làm lại một lần trên máy của bạn

Trang này chạy Python giúp bạn, nhưng sau này bạn làm việc với terminal và editor. **Terminal** là nơi ra lệnh cho máy bằng chữ. **IDE** hay editor như VS Code là nơi viết code, chạy và debug.

1. Vào [python.org/downloads/windows](https://www.python.org/downloads/windows/), tải và cài Python install manager.
2. Mở PowerShell, gõ `py install 3.14`, rồi gõ `py --version` để kiểm tra.
3. Cài VS Code và extension Python của Microsoft.
4. Tạo thư mục `ai-engineering`, mở bằng VS Code, tạo file `study_time.py`, chép code của bạn vào.
5. Mở terminal trong VS Code, gõ `py study_time.py`. Đừng bấm nút Run, để thấy rõ bạn đang gọi interpreter và đưa cho nó một file.

# 6. Python chậm, sao AI vẫn dùng?
> Vì phần tính toán nặng không do Python làm.

Cộng 300 000 số bằng hai cách. Chưa cần hiểu cú pháp vòng lặp, chỉ cần bấm Chạy và so hai con số.

:::chay so_toc_do.py
import time  #: `import` là lấy một hộp dụng cụ có sẵn ra dùng. Hộp `time` có đồng hồ.

so = list(range(300_000))  #: `range(300_000)` là dãy 0, 1, 2, ... tới 299 999. `list(...)` xếp hết thành một danh sách trong bộ nhớ. Dấu `_` trong số chỉ để dễ đọc, Python bỏ qua nó.

bat_dau = time.perf_counter()  #: Bấm đồng hồ. `time.perf_counter` đọc là: hàm `perf_counter` nằm trong hộp `time`. Ngoặc `()` nghĩa là **gọi** hàm đó, không có ngoặc thì chỉ là nhắc tên nó.
tong = 0  #: Chuẩn bị chỗ gom kết quả, bắt đầu từ 0.
for x in so:  #: "Với từng số trong danh sách, gọi nó là `x`, rồi làm phần thụt vào bên dưới". Phần thụt vào chạy 300 000 lần.
    tong = tong + x  #: Tính vế phải trước: tổng cũ cộng thêm `x`. Rồi đặt lại tên `tong` cho kết quả mới.
vong_lap = time.perf_counter() - bat_dau  #: Giờ hiện tại trừ giờ lúc bấm, ra số giây đã trôi qua. Dòng này không thụt vào nên chỉ chạy **một** lần, sau khi vòng lặp xong.

bat_dau = time.perf_counter()  #: Bấm lại đồng hồ cho cách thứ hai.
tong_2 = sum(so)  #: `sum` có sẵn trong Python. Vòng lặp bên trong nó viết bằng C.
co_san = time.perf_counter() - bat_dau  #: Đo thời gian y như trên.

print("Cùng kết quả:", tong == tong_2)  #: `==` mới là câu hỏi "hai bên có bằng nhau không", trả lời `True` hoặc `False`. Luôn kiểm kết quả trước khi khoe nhanh hơn.
print(f"Vòng lặp Python: {vong_lap * 1000:.1f} ms")  #: Chữ `f` đứng trước nháy cho phép chèn giá trị vào giữa câu bằng ngoặc nhọn. `:.1f` là in một chữ số sau dấu phẩy. Nhân 1000 để đổi giây ra mili giây.
print(f"Hàm sum có sẵn:  {co_san * 1000:.1f} ms")
:::

Hai cách cho cùng kết quả nhưng thời gian khác hẳn. Với vòng lặp, máy ảo phải chạy vài lệnh bytecode cho **mỗi** số: lấy số ra, tìm tên `tong`, cộng, gắn lại tên. Với `sum`, máy ảo chỉ chạy **một** lệnh `CALL`. Vòng lặp nằm trong code C đã dịch sẵn thành machine code.

NumPy và PyTorch làm đúng như vậy, chỉ khác quy mô. Một dòng Python như `loss = model(x)` là vài lệnh gọi hàm, phía sau là rất nhiều phép tính chạy bằng C++ và GPU.

Từ đây có một quy tắc bạn sẽ dùng suốt lộ trình: **để Python ra lệnh, đừng để Python tính từng số một.** Khi code AI chạy chậm, việc đầu tiên là tìm xem có vòng lặp Python nào đang làm việc mà NumPy hoặc GPU làm được không.

# 7. Đọc lỗi từ dòng cuối lên
> Dòng cuối nói lỗi gì. Các dòng phía trên chỉ đường tới chỗ lỗi.

```text
Traceback (most recent call last):
  File "bai.py", line 6, in <module>
    print(tong_gio(gio, ngay))
          ~~~~~~~~^^^^^^^^^^^
  File "bai.py", line 2, in tong_gio
    return gio * ngay
           ~~~~^~~~~~
TypeError: can't multiply sequence by non-int of type 'str'
```

1. **Dòng cuối trước.** `TypeError` là loại lỗi: sai kiểu dữ liệu. Phần sau nói rõ hơn: đang nhân với một string.
2. **Khối gần dòng cuối nhất.** Lỗi nổ ra ở dòng 2, đúng chỗ dấu `^`.
3. **Đi ngược lên.** Dòng 2 được gọi từ dòng 6. Vậy `gio` và `ngay` là string từ trước đó. Chỗ cần sửa thường nằm ở đây, không phải ở dòng báo lỗi.

## Hai lỗi người mới hay gặp

:::hoi loi-1 tay
Bạn gõ 3 rồi Enter. Chương trình in ra gì?
```
gio = input()
print(gio * 2)
```
- [ ] 6 :: `input()` trả về string, nên `gio` là `"3"` chứ không phải số 3.
- [x] 33 :: `"3" * 2` là lặp chữ hai lần. Lỗi này nguy hiểm vì Python không báo gì cả, chương trình chạy trót lọt và cho kết quả sai.
- [ ] Báo lỗi TypeError :: Nhân string với một số nguyên là hợp lệ trong Python: nó lặp chữ lại. Chỉ nhân hai string với nhau mới báo lỗi.
:::

:::hoi loi-2
Script train model chạy 2 tiếng, tới dòng cuối mới báo `NameError: name 'modle' is not defined` vì gõ nhầm tên. Vì sao Python không báo từ đầu?
- [ ] Vì lúc dịch, Python không dịch tới dòng cuối :: Python dịch cả file trước khi chạy. Bạn đã thấy điều đó ở file thiếu dấu ngoặc.
- [x] Vì tên chỉ được tìm trong bảng tên khi lệnh đó chạy :: Lúc dịch, `modle` chỉ thành một lệnh `LOAD_NAME modle`. Tới khi máy ảo chạy lệnh này, nó mới đi tìm và không thấy. Vì vậy người ta luôn chạy thử với dữ liệu nhỏ trước khi train thật.
- [ ] Vì Python bỏ qua lỗi cho tới khi chạy xong :: Python dừng ngay tại lệnh đầu tiên bị lỗi, không bỏ qua gì cả.
:::

## Riêng cho người từ C++ sang

Python dùng thụt lề thay cho `{ }`. Thụt lề sai là lỗi cú pháp, tên là `IndentationError`. Dùng 4 dấu cách, đừng trộn với Tab.

# 8. Ba bài, mỗi bài khó hơn một chút
> Làm theo thứ tự. Kẹt quá 15 phút thì mở gợi ý, đừng mở lời giải ngay.

:::baitap cong-hai-so doi-giay xep-bytecode
:::

# 9. Kể lại bằng lời của bạn
> Không mở lại các bước trước. Viết được mới là hiểu.

:::giaithich giai-thich
Bạn gõ `py study_time.py` rồi nhấn Enter. Kể lại từng việc xảy ra cho tới khi chữ hiện lên màn hình.
- Terminal khởi động interpreter, tức chương trình `python`, và đưa cho nó tên file.
- Interpreter đọc source code. Lúc này nó chỉ là chữ.
- Cả file được dịch ra bytecode trước khi dòng đầu tiên chạy.
- Máy ảo chạy từng lệnh bytecode, dùng stack để giữ giá trị đang tính.
- CPU chạy machine code của interpreter, không đọc trực tiếp code Python hay bytecode.
:::

:::hoi kt-1
Gửi file `.exe` của C++ sang máy Windows khác thì thường chạy được. Gửi `hello.py` sang máy chưa cài gì thì không. Vì sao?
- [ ] File `.py` bị khóa theo máy đã viết ra nó :: File `.py` chỉ là chữ, mở ở máy nào cũng đọc được. Vấn đề là máy đó có ai hiểu nó không.
- [x] Máy kia thiếu interpreter để đọc file `.py` :: File `.exe` đã là machine code, CPU chạy thẳng. File `.py` cần có interpreter đứng giữa, mà máy kia chưa cài.
- [ ] Python chỉ chạy được khi có mạng :: Interpreter chạy ngay trên máy, không cần mạng.
:::

:::hoi kt-2
Bytecode khác machine code ở chỗ nào?
- [x] Bytecode là lệnh cho máy ảo của Python, machine code là lệnh cho CPU :: CPU không biết `LOAD_NAME` là gì. Máy ảo đọc lệnh đó rồi chạy đoạn code C tương ứng của nó.
- [ ] Bytecode là machine code đã được nén lại, nên ngắn hơn và chạy nhanh hơn :: Ngược lại, chạy qua máy ảo chậm hơn vì mỗi lệnh phải đi qua thêm một lớp.
- [ ] Chúng là một, chỉ khác tên :: Nếu là một thì CPU đã chạy được bytecode mà không cần cài Python.
:::

# 10. Đọc và xem thêm
> Chỉ cần một video và hai chương sách. Đừng xem thêm cho tới khi làm xong bước 8.
