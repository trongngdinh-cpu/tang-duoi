---
title: Comprehension và lambda
phase: 1
order: 11
summary: Biến một list thành list khác trong một dòng, và khi nào thì đừng làm vậy.
pattern: map, filter, sort theo key
needs: [dict-set, ham-scope]
mainTask: loc-diem
videos:
  - id: 3dt4OGnU5sM
    title: "Python Tutorial: Comprehensions - How they work and why you should be using them"
    range: Dài 18:29, xem cả video
    why: Viết vòng lặp trước rồi đổi sang comprehension, đúng cách nên học.
    ask: Phần if nằm ở đâu trong comprehension?
  - id: D3JvDWO-BY4
    title: "Python Tutorial: Sorting Lists, Tuples, and Objects"
    range: Dài 12:08, xem cả video
    why: Dùng key và lambda để sắp xếp.
    ask: key nhận vào gì và trả về gì?
pcc: Chương 4, phần list comprehensions | Chỉ vài trang.
sources:
  - title: Data Structures, mục List Comprehensions
    url: https://docs.python.org/3/tutorial/datastructures.html
    note: Cú pháp comprehension, lồng nhau, và cho dict và set
    checked: "2026-12-22"
---

# 1. Một dòng này làm gì
> Đọc từ chữ for trước.

:::hoi doan-1
In ra gì?
```
print([x * 2 for x in range(4) if x != 2])
```
- [ ] [0, 2, 4, 6] :: `if x != 2` bỏ phần tử 2 trước khi nhân.
- [x] [0, 2, 6] :: Đi qua 0 1 2 3, bỏ số 2, rồi nhân đôi từng số còn lại.
- [ ] [0, 4, 6] :: `if` xét `x` **trước** khi nhân. Số bị bỏ là 2, tức là kết quả 4.
:::

:::hoi nhac-1
Nhắc bài đệ quy. In ra gì?
```
def f(n):
    return 0 if n == 0 else n + f(n - 1)
print(f(4))
```
- [x] 10 :: 4 + 3 + 2 + 1 + 0.
- [ ] 4 :: Hàm cộng `n` với kết quả của lần gọi nhỏ hơn, không chỉ trả về `n`.
- [ ] Báo lỗi :: Có trường hợp dừng ở 0 và mỗi lần n giảm 1, nên nó dừng được.
:::

# 2. Dây chuyền phân loại
> Hàng vào, lọc, sửa, hàng ra.

Hãy nghĩ tới băng chuyền trái cây. Quả đi vào từng quả một. Có người bỏ quả hỏng ra (`if`). Có máy dán nhãn từng quả (`x * 2`). Cuối băng chuyền là một thùng mới.

`[làm_gì(x) for x in nguồn if điều_kiện]`

Đọc theo thứ tự: **nguồn**, rồi **điều kiện**, rồi mới tới **làm gì**. Nguồn không bị thay đổi, bạn luôn được thùng mới.

# 3. Vì sao không viết vòng lặp
> Hai cách ra cùng kết quả. Khác ở chỗ người đọc hiểu nhanh hay chậm.

Thấy vòng `for` với `append`, người đọc phải đọc hết thân vòng lặp mới biết nó chỉ tạo một list. Thấy comprehension thì biết ngay: đây là một list mới, không có gì khác xảy ra.

Vì vậy quy tắc là:

- Tạo list, dict hoặc set từ một nguồn: dùng comprehension.
- Làm việc gì đó (in, ghi file, gửi mạng): dùng vòng lặp.
- Dài quá một dòng, hoặc có từ hai `for` và hai `if`: quay lại vòng lặp.

`lambda x: x * 2` là một hàm nhỏ không tên. Dùng khi phải đưa một hàm ngắn cho hàm khác, hay nhất là `sorted(ds, key=...)`.

## Dịch qua lại giữa hai cách viết

Mọi comprehension đều viết lại được thành vòng lặp. Tập dịch qua dịch lại vài lần là đọc được ngay.

:::chay dich_qua_lai.py
so = [3, -1, 8, 0, -5]
ra = []  #: **Cách dài.** Tạo thùng rỗng.
for x in so:  #: Nguồn.
    if x > 0:  #: Điều kiện lọc.
        ra.append(x * x)  #: Làm gì với phần tử được giữ lại.
print(ra)
print([x * x for x in so if x > 0])  #: **Cách gọn.** Ba mảnh y hệt, chỉ xếp lại: "làm gì" lên đầu, rồi nguồn, rồi điều kiện.
print({x: x * x for x in so})  #: Ngoặc nhọn và có dấu `:` thì ra dict.
print({abs(x) for x in so})  #: Ngoặc nhọn, không có `:` thì ra set, tự bỏ trùng.
print(["âm" if x < 0 else "không âm" for x in so])  #: `if ... else` đứng **trước** `for` là chọn giá trị, mọi phần tử đều còn. `if` đứng **sau** `for` là lọc bỏ. Hai chỗ khác hẳn nhau.
:::

## `lambda` là gì

`lambda s: s[1]` và hàm này là một:

```
def lay_diem(s):
    return s[1]
```

Lambda chỉ chứa được **một biểu thức**, tự động trả về kết quả của nó, và không có tên. Dùng khi hàm quá ngắn và chỉ cần đúng một chỗ. Dài hơn một ý thì viết `def` cho có tên.

# 4. So hai cách viết
> Cùng một việc, xem bộ nhớ đi tới cùng một chỗ.

:::lab
## Vòng lặp
ds = [3, 8, 5]
ra = []
for x in ds:
    if x > 4:
        ra.append(x * 10)
print(ra)
? 6 | [30, 80, 50] | [8, 5]
## Comprehension
ds = [3, 8, 5]
ra = [x * 10 for x in ds if x > 4]
print(ra)
? 3 | [30, 80, 50] | [8, 5]
## Dict và set
ten = ["An", "Bình", "Chi"]
dai = {t: len(t) for t in ten}
cac_do_dai = {len(t) for t in ten}
print(dai["Bình"], len(cac_do_dai))
? 4 | 4 2 | 3 3
## Sắp theo key
sv = [("An", 7), ("Bình", 9), ("Chi", 8)]
sv.sort(key=lambda s: s[1], reverse=True)
nhat = sv[0]
print(nhat[0])
? 4 | An | Chi
:::

`key` nhận một hàm. Python gọi hàm đó cho từng phần tử, rồi so các kết quả với nhau. Muốn sắp theo nhiều tiêu chí thì trả về tuple: `key=lambda s: (-s[1], s[0])` là điểm giảm dần, bằng điểm thì theo tên.

# 5. Tự code: lọc người đạt
> Thử viết bằng vòng lặp trước, chạy đúng rồi mới rút gọn.

:::code loc-diem
:::

# 6. Trong AI: dọn dữ liệu trước khi train
> Phần lớn code chuẩn bị dữ liệu là lọc và biến đổi.

:::chay don_du_lieu.py
tho = ["  Phim HAY quá ", "", "tệ", "  ", "Diễn viên đóng rất đạt", "ok"]  #: Dữ liệu thô như lấy từ web: thừa dấu cách, chữ hoa lộn xộn, có dòng trống.

sach = [s.strip().lower() for s in tho]  #: `.strip()` cắt khoảng trắng hai đầu, `.lower()` đổi ra chữ thường. Gọi nối nhau được vì mỗi hàm trả về một chuỗi mới.
du_dai = [s for s in sach if len(s.split()) >= 2]  #: `s.split()` ra list từ, `len` đếm. Giữ những câu có từ 2 từ trở lên.
print(du_dai)

do_dai = [len(s.split()) for s in du_dai]  #: Số từ của từng câu, cùng thứ tự với `du_dai`.
dai_nhat = max(do_dai)  #: Câu dài nhất quyết định bề rộng của bảng.
# Thêm <pad> để mọi câu dài bằng nhau, vì GPU cần bảng hình chữ nhật
dem = [s.split() + ["<pad>"] * (dai_nhat - n) for s, n in zip(du_dai, do_dai)]  #: `zip` ghép từng câu với độ dài của nó. `["<pad>"] * (dai_nhat - n)` tạo đúng số ô độn còn thiếu, rồi nối vào sau. Từ này gọi là *padding*.
for hang in dem:  #: Mỗi hàng giờ dài bằng nhau, đưa vào GPU được.
    print(hang)
:::

# 7. Lỗi hay gặp
> Cái đầu là lỗi về bộ nhớ, cái sau là lỗi về closure.

:::hoi loi-1 tay
Người viết muốn in từng tên. Chỗ nào không ổn?
```
[print(t) for t in ["An", "Bình"]]
```
- [ ] Không in được gì, vì comprehension chỉ tạo list chứ không chạy hàm bên trong :: Vẫn in ra đủ hai tên.
- [x] Tạo ra list `[None, None]` rồi vứt đi, và làm người đọc hiểu nhầm :: Comprehension là để tạo dữ liệu. Muốn làm một việc cho từng phần tử thì viết vòng `for` bình thường.
- [ ] Báo lỗi cú pháp :: Cú pháp hợp lệ, chỉ là dùng sai chỗ.
:::

:::hoi loi-2
In ra gì?
```
ham = [lambda: i for i in range(3)]
print([f() for f in ham])
```
- [ ] [0, 1, 2] :: Đó là điều người viết muốn. Nhưng lambda không chép giá trị của `i`, nó nhớ cái tên `i`.
- [x] [2, 2, 2] :: Cả ba hàm cùng nhìn một tên `i`. Lúc gọi thì vòng lặp đã xong và `i` là 2. Cách sửa: `lambda i=i: i`, giữ giá trị vào tham số mặc định.
- [ ] Báo lỗi :: Chạy bình thường, chỉ ra kết quả lạ.
:::

:::hoi loi-3
In ra gì?
```
a = [5, 3, 9]
print(sorted(a, key=lambda x: -x))
```
- [ ] [-9, -5, -3] :: `key` chỉ dùng để so sánh. Kết quả vẫn là các phần tử gốc.
- [x] [9, 5, 3] :: So theo -5, -3, -9 thì -9 nhỏ nhất nên 9 đứng đầu.
- [ ] [3, 5, 9] :: Đó là khi không có `key`.
:::

# 8. Bài tập
> Bài khó là phép chuyển vị, sẽ gặp lại trong Transformer.

:::baitap chan-binh-phuong xep-hang chuyen-vi
:::

# 9. Kiểm tra
> Nói được khi nào không dùng cũng quan trọng.

:::giaithich giai-thich
Khi nào bạn chọn vòng lặp thay vì comprehension?
- Khi mục đích là làm việc gì đó, không phải tạo list mới.
- Khi biểu thức dài, nhiều tầng for và if, khó đọc trên một dòng.
- Khi cần break, hoặc cần xử lý lỗi cho từng phần tử.
- Khi dữ liệu quá lớn thì cũng không nên tạo cả list một lúc.
:::

:::hoi kt-1
In ra gì?
```
d = {"a": 1, "b": 2}
print({v: k for k, v in d.items()})
```
- [ ] {'a': 1, 'b': 2} :: Biểu thức viết `v: k`, tức là đảo key và value.
- [x] {1: 'a', 2: 'b'} :: Đảo chiều dict. Cẩn thận: nếu hai key có cùng value thì chỉ giữ lại được một.
- [ ] [1, 2] :: Có dấu hai chấm trong ngoặc nhọn nên kết quả là dict.
:::
