---
title: Lỗi và exception
phase: 1
order: 12
summary: Lỗi đi ngược lên các hàm đang gọi thế nào, bắt ở đâu, và vì sao except trống là nguy hiểm.
pattern: xử lý lỗi, thử lại
needs: [ham-scope]
mainTask: doi-so
videos:
  - id: NIWwJbo-9_8
    title: "Python Tutorial: Using Try/Except Blocks for Error Handling"
    range: Dài 10:34, xem cả video
    why: Đủ try, except, else, finally trong 10 phút.
    ask: Khối else chạy khi nào?
pcc: Chương 10, phần exceptions | Có ví dụ về chia cho 0 và thiếu file.
sources:
  - title: Errors and Exceptions
    url: https://docs.python.org/3/tutorial/errors.html
    note: try, except, else, finally, raise from, và lời khuyên bắt lỗi càng cụ thể càng tốt
    checked: "2026-12-22"
---

# 1. Dòng nào không được chạy
> Có lỗi ở giữa. Chuyện gì xảy ra với phần còn lại?

:::hoi doan-1
In ra gì?
```
try:
    print("a")
    x = 1 / 0
    print("b")
except ZeroDivisionError:
    print("c")
print("d")
```
- [ ] a, b, c, d :: Lỗi xảy ra ở dòng 3 nên Python nhảy ngay, dòng in b bị bỏ qua.
- [x] a, c, d :: Gặp lỗi thì nhảy tới `except` khớp loại lỗi, xong chạy tiếp phần sau.
- [ ] a, c :: Lỗi đã được xử lý nên chương trình đi tiếp bình thường.
:::

:::hoi nhac-1
Nhắc bài comprehension. In ra gì?
```
print([len(t) for t in ["a", "", "abc"] if t])
```
- [ ] [1, 0, 3] :: String rỗng bị coi là sai nên bị lọc ra.
- [x] [1, 3] :: `if t` bỏ string rỗng.
- [ ] ['a', 'abc'] :: Biểu thức đứng đầu là `len(t)`, nên kết quả là các con số.
:::

# 2. Chuông báo cháy
> Lỗi không nằm yên chỗ nó xảy ra. Nó đi lên.

Có khói ở tầng 1. Nhân viên tầng 1 biết xử lý thì dập luôn. Không biết thì báo lên tầng 2. Tầng 2 không biết thì báo lên tầng 3. Không ai biết xử lý thì cả tòa nhà sơ tán, tức là chương trình dừng.

Trong Python, "tầng" là các hàm đang gọi nhau. Lỗi (exception) xuất hiện trong hàm sâu nhất. Hàm nào có `except` khớp thì xử lý. Không có thì hàm đó thoát ra ngay và lỗi đi lên hàm đã gọi nó.

# 3. Vì sao không trả về mã lỗi
> Cách của C là trả về -1. Quên kiểm tra là lỗi trôi đi mất.

Với mã lỗi, người gọi phải **nhớ** kiểm tra. Quên thì chương trình chạy tiếp với dữ liệu sai, và bạn thấy hậu quả ở một chỗ rất xa.

Exception thì ngược lại: không ai xử lý thì chương trình dừng ngay tại chỗ, kèm số dòng. Ồn ào nhưng dễ tìm.

| Khối | Chạy khi nào |
|---|---|
| `try` | Luôn chạy, tới khi gặp lỗi |
| `except X` | Có lỗi thuộc loại X |
| `else` | Không có lỗi nào |
| `finally` | Luôn luôn, dù có lỗi hay không |

Quy tắc quan trọng nhất: **chỉ bắt lỗi mà bạn biết phải làm gì với nó**. Còn lại hãy để nó đi lên.

## Đọc một thông báo lỗi

Khi chương trình chết, Python in ra **traceback**. Đừng sợ nó dài. Đọc từ **dưới lên**:

```
Traceback (most recent call last):
  File "don.py", line 9, in <module>
    print(tinh_tien("3"))
  File "don.py", line 5, in tinh_tien
    return so + 10
TypeError: can only concatenate str (not "int") to str
```

1. **Dòng cuối**: loại lỗi và lý do. `TypeError` là sai kiểu: đang cộng chữ với số.
2. **Cặp dòng ngay trên**: lỗi nổ ở đâu. File `don.py`, dòng 5, trong hàm `tinh_tien`.
3. **Các cặp phía trên nữa**: ai đã gọi tới đó. Ở đây là dòng 9, đưa vào chữ `"3"` thay vì số 3. **Nguyên nhân thật** thường nằm ở những dòng này.

| Loại hay gặp | Nghĩa |
|---|---|
| `NameError` | Dùng tên chưa có, thường là gõ sai |
| `TypeError` | Đúng hàm nhưng sai kiểu dữ liệu |
| `ValueError` | Đúng kiểu nhưng giá trị vô lý, như `int("abc")` |
| `KeyError`, `IndexError` | Dict không có key đó, list không có vị trí đó |
| `AttributeError` | Object không có thuộc tính đó, hay gặp nhất là `None` |

## Viết `try` cho đúng

:::chay bat_loi.py
def chia(a, b):
    try:  #: "Thử làm đoạn này, có thể sẽ hỏng".
        kq = a / b  #: Chỉ để trong `try` đúng dòng có thể hỏng. Nhét nhiều dòng vào thì không biết dòng nào gây lỗi.
    except ZeroDivisionError:  #: Chỉ bắt **đúng loại** lỗi mình biết xử lý. Lỗi loại khác vẫn đi lên như thường.
        return None
    else:  #: Chạy khi không có lỗi.
        return round(kq, 2)
    finally:  #: Chạy trong **mọi** trường hợp, kể cả khi phía trên đã `return`. Dùng để dọn dẹp.
        print(f"đã thử {a} / {b}")
print(chia(7, 2))
print(chia(7, 0))
try:
    chia("7", 2)  #: Chữ chia số là `TypeError`. Hàm `chia` không bắt loại này, nên lỗi đi lên tới đây.
except TypeError as e:  #: `as e` giữ lại object lỗi để đọc thông tin bên trong.
    print("lỗi kiểu:", e)
:::

# 4. Nhìn lỗi đi lên
> Để ý các khung hàm biến mất khi lỗi đi qua.

:::lab
## Lỗi đi qua hai hàm
def doc(s):
    return int(s)

def tinh(s):
    return doc(s) * 2

try:
    print(tinh("ba"))
except ValueError as e:
    print("bắt được")
print("đi tiếp")
? 10 | ba | Không in gì
## finally
def thu(x):
    try:
        return 10 // x
    except ZeroDivisionError:
        return -1
    finally:
        print("dọn", x)

a = thu(2)
b = thu(0)
print(a, b)
? 11 | 5 0 | Báo lỗi
## Tự báo lỗi
def rut(du, tien):
    if tien > du:
        raise ValueError("không đủ tiền")
    return du - tien

du = 50
try:
    du = rut(du, 80)
except ValueError as e:
    print(e)
print(du)
? 11 | -30 | None
:::

`raise` là tự bấm chuông: "tôi không làm tiếp được". Dùng nó khi hàm nhận vào thứ vô lý, thay vì im lặng trả về một giá trị sai.

# 5. Tự code: đổi chữ ra số cho an toàn
> Dữ liệu người dùng nhập vào thì có thể là bất cứ thứ gì.

:::code doi-so
:::

# 6. Trong AI: gọi API thì phải biết thử lại
> Gọi LLM qua mạng, sớm muộn cũng gặp lỗi. Có lỗi nên thử lại, có lỗi thì không.

:::chay thu_lai.py
class QuaTai(Exception):  #: Tự tạo một loại lỗi. `Exception` trong ngoặc nghĩa là "nó là một loại exception". Bài Class sẽ giải thích kỹ.
    """Server bận, chờ một chút là được"""

class SaiKey(Exception):  #: Loại thứ hai. Tách ra hai loại vì cách xử lý khác hẳn nhau.
    """Thử lại bao nhiêu lần cũng vô ích"""

lan = 0  #: Đếm số lần gọi, để giả làm máy chủ bận hai lần đầu.
def goi_model():  #: Giả làm lời gọi API thật.
    global lan
    lan += 1
    if lan < 3:
        raise QuaTai(f"lần {lan}: server bận")  #: `raise` là chủ động báo lỗi. Hàm dừng ngay tại đây, không chạy tới `return`.
    return "Xin chào!"  #: Lần thứ ba mới tới được dòng này.

for thu in range(5):  #: Tối đa 5 lần. Không bao giờ thử lại vô hạn.
    try:
        tra_loi = goi_model()  #: Dòng duy nhất có thể hỏng.
    except QuaTai as e:  #: Chỉ bắt lỗi "bận". Lỗi `SaiKey` không được bắt nên sẽ dừng cả chương trình, và như vậy mới đúng.
        print(e, "-> chờ", 2 ** thu, "giây rồi thử lại")  #: `2 ** thu` ra 1, 2, 4, 8 giây. Chờ lâu dần để máy chủ kịp thở.
    else:  #: Không có lỗi nào.
        print("Được rồi:", tra_loi)
        break  #: Xong việc thì thoát vòng lặp, không gọi thêm.
:::

Ở đây không có `except SaiKey`, và đó là cố ý: sai key thì phải dừng để người dùng sửa. Thời gian chờ tăng gấp đôi mỗi lần gọi là exponential backoff.

# 7. Lỗi hay gặp
> Hai cách xử lý lỗi còn tệ hơn là không xử lý.

:::hoi loi-1
In ra gì?
```
def trung_binh(ds):
    try:
        return sum(ds) / len(dss)
    except:
        return 0
print(trung_binh([4, 6]))
```
- [ ] 5.0 :: Có một lỗi gõ nhầm: `dss` thay vì `ds`.
- [x] 0 :: `except:` trống bắt mọi loại lỗi, kể cả NameError do gõ nhầm. Chương trình vẫn chạy và cho ra số sai. Phải viết `except ZeroDivisionError`.
- [ ] Báo NameError :: Đáng lẽ nên như vậy, nhưng `except:` trống đã nuốt mất.
:::

:::hoi loi-2
In ra gì?
```
try:
    n = int("12a")
except TypeError:
    n = 0
print(n)
```
- [ ] 0 :: `int("12a")` báo ValueError: kiểu string thì đúng, nhưng giá trị không đổi được.
- [ ] 12 :: `int` không cắt bớt chữ thừa, khác với `atoi` của C.
- [x] Báo ValueError :: `except TypeError` không khớp với ValueError nên lỗi đi tiếp lên và chương trình dừng.
:::

:::hoi loi-3 tay
Nên để bao nhiêu code trong khối `try`?
- [ ] Càng nhiều càng tốt, để không dòng nào làm chương trình dừng lại :: Khi đó bạn không biết dòng nào gây lỗi, và dễ bắt nhầm lỗi của dòng khác.
- [x] Chỉ những dòng có thể gây ra đúng lỗi bạn định bắt :: Phần chạy tiếp khi không có lỗi thì đặt vào `else`.
- [ ] Cả chương trình :: Đó là cách nhanh nhất để che hết mọi bug.
:::

# 8. Bài tập
> Bài khó là thứ bạn sẽ viết trong mọi app gọi LLM.

:::baitap lay-an-toan rut-tien thu-lai
:::

# 9. Kiểm tra
> Nghĩ tới tòa nhà nhiều tầng.

:::giaithich giai-thich
Vì sao `except: pass` lại nguy hiểm hơn là để chương trình dừng?
- Nó bắt mọi loại lỗi, kể cả lỗi gõ nhầm tên và lỗi bạn không ngờ tới.
- Chương trình chạy tiếp với dữ liệu sai hoặc thiếu.
- Hậu quả hiện ra ở chỗ khác, rất khó lần ngược lại.
- Nên bắt đúng loại lỗi mình biết cách xử lý, còn lại để nó đi lên.
:::

:::hoi kt-1
In ra gì?
```
try:
    x = 5
except ValueError:
    print("a")
else:
    print("b")
finally:
    print("c")
```
- [ ] c :: Không có lỗi nên `else` cũng chạy.
- [x] b c :: Không lỗi thì chạy `else`, rồi `finally` luôn chạy sau cùng.
- [ ] a c :: `except` chỉ chạy khi có ValueError.
:::
