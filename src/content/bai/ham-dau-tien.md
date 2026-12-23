---
title: Viết hàm đầu tiên
phase: 1
order: 2
summary: Đóng gói một việc thành hàm, đưa đồ vào bằng tham số, nhận kết quả bằng return.
pattern: hàm
needs: [python-chay-code]
mainTask: tong-tien
videos:
  - id: 9Os0o3wzS_I
    title: "Python Tutorial for Beginners 8: Functions"
    range: Phần đầu, dừng khi video nói tới *args
    why: Thấy người khác viết hàm từ đầu, gọi thử, rồi thêm return.
    ask: Hàm chưa có return thì in kết quả của nó ra gì?
pcc: Chương 8, phần đầu về định nghĩa hàm và return | Bỏ qua các mục về giá trị mặc định và danh sách, sẽ học sau.
sources:
  - title: More Control Flow Tools, mục Defining Functions
    url: https://docs.python.org/3/tutorial/controlflow.html
    note: Cú pháp def, thân hàm thụt vào, hàm không có return thì trả về None
    checked: "2026-12-22"
---

# 1. Đoán xem dòng nào in trước
> Bạn đã gọi hàm rồi: `print(...)`, `input(...)`, `int(...)`. Lần này có một hàm do người khác tự viết.

:::hoi doan-1
In ra gì?
```
def chao():
    print("xin chào")
print("bắt đầu")
chao()
```
- [ ] xin chào, bắt đầu, xin chào :: Nhìn thấy `print` ở dòng 2 không có nghĩa là nó chạy ngay. Hai dòng đầu chỉ **dạy** máy cách làm việc tên `chao`.
- [x] bắt đầu, xin chào :: Dòng 1 và 2 chỉ định nghĩa. Tới dòng 4 gọi `chao()` thì phần thụt vào mới chạy.
- [ ] xin chào, bắt đầu :: Định nghĩa đứng trên nhưng chưa chạy. Chỉ lúc gọi, có ngoặc, thì mới chạy.
:::

:::hoi nhac-1
Nhắc bài Python chạy code thế nào. In ra gì?
```
x = "4"
y = int(x) + 1
print(y)
```
- [x] 5 :: `int(x)` nhận chữ `"4"`, đưa lại số 4. Rồi 4 + 1 là 5. Để ý: `int(...)` **đưa lại** một giá trị để bạn tính tiếp.
- [ ] 41 :: Sẽ ra `41` nếu nối chữ với chữ. Ở đây `int` đã đổi sang số.
- [ ] Báo lỗi :: Sẽ lỗi nếu viết `x + 1` mà không đổi kiểu.
:::

# 2. Máy pha nước
> Bỏ đồ vào, bấm nút, nhận ly nước. Không cần biết bên trong có gì.

Nghĩ tới cái máy pha nước ở căng tin. Trên máy có tên món, có khe bỏ đồ vào, có chỗ nhận ly nước ra.

- **Tên máy**: để bạn gọi đúng cái mình cần.
- **Khe bỏ vào**: mỗi lần bỏ thứ khác nhau thì ra ly khác nhau.
- **Chỗ nhận ra**: ly nước rơi xuống, bạn cầm đi uống, hoặc mang đi pha tiếp món khác.

Hàm cũng có đủ ba phần đó: tên, đầu vào, đầu ra. Viết hàm là **lắp cái máy**. Gọi hàm là **bấm nút**. Lắp một lần, bấm bao nhiêu lần cũng được.

Lắp máy xong mà không ai bấm thì không có ly nước nào cả.

# 3. Hàm gồm những gì
> Bốn phần: `def`, tên, tham số, `return`.

**Hàm** (*function*) là một đoạn việc được đặt tên. Lý do nó tồn tại: bạn sẽ cần tính tiền cho 50 khách, và không ai muốn chép 5 dòng tính tiền ra 50 lần. Chép 50 lần thì khi công thức đổi phải sửa 50 chỗ, sót một chỗ là sai.

Bạn biết C++ rồi, nên so luôn cho nhanh:

| | C++ | Python |
|---|---|---|
| Mở đầu | `int cong(int a, int b) {` | `def cong(a, b):` |
| Kiểu của đầu vào | Phải ghi | Không cần ghi |
| Thân hàm | Nằm trong `{ }` | Nằm trong phần **thụt vào** 4 dấu cách |
| Đưa kết quả ra | `return a + b;` | `return a + b` |

Bây giờ đọc một hàm thật, từng dòng:

:::chay cong.py
def cong(a, b):  #: `def` báo "sau đây là một hàm". `cong` là tên. `a` và `b` là **tham số** (*parameter*): hai chỗ trống, chờ người gọi điền. Đừng quên dấu hai chấm ở cuối.
    tong = a + b  #: Dòng này thụt vào 4 dấu cách nên thuộc về hàm. Nó chỉ chạy khi có người gọi.
    return tong  #: `return` đưa giá trị ra cho người gọi, rồi kết thúc hàm.

x = cong(2, 3)  #: Dòng này lùi ra sát lề nên không thuộc hàm nữa. **Gọi** hàm: 2 điền vào `a`, 3 điền vào `b`. Hàm đưa lại 5, và 5 được đặt tên `x`.
print(x)
print(cong(10, 20))  #: Đưa thẳng kết quả của hàm này cho `print`. Python làm trong ngoặc trước: `cong(10, 20)` ra 30, rồi mới in 30.
print(cong(1, 1) * 100)  #: Kết quả là một con số bình thường nên tính tiếp được.
:::

Những thứ bạn đưa vào lúc gọi (2 và 3) có tên riêng là **đối số** (*argument*). Tham số là chỗ trống, đối số là món đồ điền vào chỗ trống. Thứ tự quan trọng: món đầu điền vào chỗ trống đầu.

## `return` khác `print`

Đây là chỗ người mới nhầm nhiều nhất, và mọi bài tập trên web này đều cần `return`.

- `print` đưa chữ ra **màn hình** cho người đọc. Xong là hết, chương trình không cầm lại được.
- `return` đưa giá trị cho **đoạn code đã gọi**. Nó cất được, tính tiếp được, in ra cũng được.

Hàm không có `return` vẫn đưa lại một thứ: `None`, nghĩa là "không có gì".

:::chay return_va_print.py
def nhan_doi_a(x):
    print(x * 2)  #: Chỉ hiện ra màn hình. Hàm này không đưa lại gì.
def nhan_doi_b(x):
    return x * 2  #: Đưa lại cho người gọi. Màn hình chưa hiện gì cả.

p = nhan_doi_a(5)  #: Màn hình hiện 10. Nhưng `p` nhận về `None`.
q = nhan_doi_b(5)  #: Màn hình không hiện gì. `q` nhận về 10.
print("p là", p)
print("q là", q)
print("q cộng 1 là", q + 1)  #: Tính tiếp được vì `q` là số. Thử đổi `q` thành `p` ở dòng này xem Python nói gì.
:::

# 4. Theo chân một lần gọi
> Bấm Tiến. Để ý lúc nào chương trình nhảy vào hàm, lúc nào nhảy ra.

:::lab
## Gọi một lần
def tinh(gia, sl):
    tien = gia * sl
    return tien

t = tinh(25, 3)
print(t)
? 6 | 25 3 | None
## Gọi hai lần
def them_mot(n):
    return n + 1

a = them_mot(5)
b = them_mot(a)
print(a, b)
? 6 | 6 6 | 5 7
## Quên return
def tinh(gia, sl):
    tien = gia * sl

t = tinh(25, 3)
print(t)
? 5 | 75 | 25 3
## Hàm gọi hàm
def binh_phuong(x):
    return x * x

def canh_huyen_2(a, b):
    return binh_phuong(a) + binh_phuong(b)

print(canh_huyen_2(3, 4))
? 7 | 49 | 9 16
:::

Bốn việc xảy ra ở mỗi lần gọi, luôn theo thứ tự này:

1. Tính các đối số trong ngoặc.
2. Nhảy vào hàm, dán tên tham số lên từng món.
3. Chạy phần thụt vào, từ trên xuống, cho tới khi gặp `return` hoặc hết hàm.
4. Nhảy về đúng chỗ đã gọi. Cả cụm `tinh(25, 3)` được thay bằng giá trị vừa đưa ra.

Các tên bên trong hàm như `tien` chỉ sống trong lần gọi đó. Hàm xong thì chúng biến mất. Bài Hàm và scope sẽ nói kỹ chuyện này.

# 5. Tự code: tính tổng tiền
> Lần đầu bạn viết phần ruột của một hàm.

Từ đây tới hết lộ trình, đề nào cũng có dạng này: cho sẵn dòng `def`, bạn viết phần ruột. Dấu `...` nghĩa là "chưa viết gì", hãy xóa nó đi và gõ code của bạn vào đúng chỗ đó, vẫn thụt vào 4 dấu cách.

Máy chấm sẽ tự gọi hàm của bạn với nhiều bộ số khác nhau, rồi so thứ bạn `return` với đáp án. Vì vậy **không cần `input()`**, số liệu đã nằm sẵn trong các tham số.

:::code tong-tien
:::

# 6. Trong AI: model cũng là một hàm
> Đưa dữ liệu vào, nhận dự đoán ra.

Một model đơn giản nhất chỉ là: lấy đầu vào nhân với một con số, cộng thêm một con số nữa. Hai con số đó là thứ model **học được**.

:::chay doan_gia_nha.py
def doan_gia(dien_tich):  #: Model là một hàm: đầu vào là diện tích, đầu ra là giá đoán.
    trong_so = 0.04  #: Mỗi mét vuông đáng giá 0,04 tỉ. Con số này không ai nghĩ ra, máy tìm từ dữ liệu. Phase 5 sẽ dạy cách tìm.
    do_lech = 0.2  #: Cộng thêm một khoản cố định.
    return dien_tich * trong_so + do_lech

def sai_so(du_doan, that):  #: Hàm thứ hai: đo xem đoán lệch bao nhiêu.
    return abs(du_doan - that)  #: `abs` là hàm có sẵn, bỏ dấu âm. Đoán thừa hay đoán thiếu 1 tỉ đều là lệch 1 tỉ.

du_doan = doan_gia(70)  #: Đưa vào 70 mét vuông.
print("Model đoán:", du_doan, "tỉ")
print("Lệch so với giá thật 3.5 tỉ:", round(sai_so(du_doan, 3.5), 2))  #: Kết quả của hàm này làm đầu vào cho hàm kia. `round(x, 2)` làm tròn còn 2 số lẻ.
:::

GPT cũng vậy: một hàm rất lớn, đầu vào là đoạn chữ, đầu ra là xác suất của từ tiếp theo. Bên trong có hàng tỉ con số thay vì hai, và được ghép từ hàng trăm hàm nhỏ. Tới Phase 7 bạn sẽ tự viết từng hàm nhỏ đó.

# 7. Lỗi hay gặp
> Ba lỗi này chiếm phần lớn thời gian mò mẫm của tuần đầu.

:::hoi loi-1
In ra gì?
```
def nhan_doi(x):
    print(x * 2)

kq = nhan_doi(4)
print(kq)
```
- [ ] 8 :: Số 8 có hiện, nhưng đó là do `print` bên trong hàm. Còn `print(kq)` in ra thứ khác.
- [x] 8, None :: Hàm in 8 rồi kết thúc mà không `return` gì, nên `kq` là `None`. Bài nào báo "hàm trả về None" thì nghĩ tới lỗi này trước.
- [ ] 8, 8 :: Sẽ đúng nếu hàm vừa `print` vừa `return x * 2`.
:::

:::hoi loi-2
In ra gì?
```
def tru(a, b):
    return a - b
    print("xong")

print(tru(3, 10))
```
- [ ] 7 :: Thứ tự đối số quan trọng: 3 vào `a`, 10 vào `b`, nên là 3 trừ 10.
- [ ] xong, -7 :: Dòng `print("xong")` nằm sau `return` nên không bao giờ chạy tới.
- [x] -7 :: `return` đưa kết quả ra và **thoát ngay**. Mọi dòng nằm sau nó trong hàm bị bỏ qua.
:::

:::hoi loi-3 tay
Dòng cuối in ra `<function chao at 0x...>` thay vì lời chào. Vì sao?
```
def chao():
    return "xin chào"

print(chao)
```
- [x] Thiếu ngoặc nên hàm chưa được gọi :: `chao` là bản thân cái máy. `chao()` mới là bấm nút. In cái máy ra thì chỉ thấy "đây là một cái máy".
- [ ] Hàm `chao` không có tham số nào nên không chạy được :: Hàm không cần tham số vẫn chạy bình thường, chỉ cần để ngoặc rỗng.
- [ ] Phải đổi `return` thành `print` :: Đổi vậy thì dòng cuối vẫn thiếu ngoặc, kết quả vẫn y như cũ.
:::

# 8. Bài tập
> Chỉ dùng phép tính và `return`. Chưa cần gì khác.

:::baitap doi-do chia-deu-keo gia-cuoi
:::

# 9. Kể lại bằng lời của bạn
> Giải thích cho một người chưa từng lập trình.

:::giaithich giai-thich
Viết hàm khác gọi hàm ở đâu, và `return` khác `print` ở đâu?
- Viết hàm bằng `def` chỉ dạy máy cách làm, chưa chạy dòng nào bên trong.
- Gọi hàm bằng tên kèm ngoặc thì phần ruột mới chạy, với đối số điền vào tham số.
- `return` đưa giá trị lại cho đoạn code đã gọi để dùng tiếp, và kết thúc hàm.
- `print` chỉ hiện chữ ra màn hình, còn hàm không có `return` thì đưa lại `None`.
:::

:::hoi kt-1
In ra gì?
```
def f(x):
    return x + 1

print(f(f(1)))
```
- [ ] 2 :: Đó là kết quả của lần gọi bên trong. Còn một lần gọi nữa ở ngoài.
- [x] 3 :: Python làm trong ngoặc trước: `f(1)` ra 2. Rồi `f(2)` ra 3.
- [ ] Báo lỗi :: Kết quả của hàm là một giá trị bình thường, đưa vào hàm khác hay chính hàm đó đều được.
:::
