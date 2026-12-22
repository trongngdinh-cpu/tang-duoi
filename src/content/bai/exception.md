---
title: Lỗi và exception
phase: 1
order: 11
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
class QuaTai(Exception):
    """Server bận, chờ một chút là được"""

class SaiKey(Exception):
    """Thử lại bao nhiêu lần cũng vô ích"""

lan = 0
def goi_model():
    global lan
    lan += 1
    if lan < 3:
        raise QuaTai(f"lần {lan}: server bận")
    return "Xin chào!"

for thu in range(5):
    try:
        tra_loi = goi_model()
    except QuaTai as e:
        print(e, "-> chờ", 2 ** thu, "giây rồi thử lại")
    else:
        print("Được rồi:", tra_loi)
        break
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
- [ ] Càng nhiều càng tốt cho chắc :: Khi đó bạn không biết dòng nào gây lỗi, và dễ bắt nhầm lỗi của dòng khác.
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
