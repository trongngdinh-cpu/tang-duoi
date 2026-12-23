---
title: Mảng và mảng động
phase: 3
order: 1
summary: Vì sao đọc ô thứ một triệu cũng nhanh như ô đầu, và list của Python lớn lên bằng cách nào.
pattern: tính địa chỉ, nhân đôi sức chứa
needs: [list-tuple, big-o]
mainTask: them-vao-mang
lab:
  id: mang-dong
  title: Mảng động
  text: Thêm từng phần tử, xem lúc nào phải dọn sang mảng mới gấp đôi.
books:
  - "Grokking Algorithms, bản 2 | Aditya Bhargava | Chương 2, phần Arrays and linked lists | So mảng với danh sách liên kết bằng hình rạp chiếu phim. | https://www.manning.com/books/grokking-algorithms-second-edition"
videos:
  - "PEnFFiQe1pM | Dynamic and Static Arrays | WilliamFiset | Cả video | Tóm tắt ngắn hai loại mảng và độ phức tạp từng thao tác. | Vì sao phải nhân đôi sức chứa chứ không cộng thêm 10?"
sources:
  - "listobject.c trong CPython | https://github.com/python/cpython/blob/main/Objects/listobject.c | Hàm list_resize cho thấy list xin dư chỗ mỗi lần lớn lên"
  - "TimeComplexity | https://wiki.python.org/moin/TimeComplexity | append là O(1) tính trung bình, insert là O(n)"
---

# 1. Ô nào đọc nhanh hơn
> List có một triệu phần tử.

:::hoi doan-1 tay
Đọc `ds[0]` và đọc `ds[999_999]`, cái nào nhanh hơn?
- [ ] `ds[0]`, vì nằm ngay đầu :: Máy không đi từ đầu tới. Nó tính ra địa chỉ rồi nhảy thẳng tới đó.
- [ ] `ds[999_999]`, vì nằm ngay cuối :: Vị trí không ảnh hưởng gì.
- [x] Như nhau :: Địa chỉ ô thứ i bằng địa chỉ đầu mảng cộng i lần kích thước một ô. Một phép nhân, một phép cộng, ô nào cũng vậy.
:::

:::hoi nhac-1
Nhắc bài list. In ra gì?
```
a = [1, 2, 3]
b = a
b.append(4)
print(len(a))
```
- [ ] 3 :: `b = a` không tạo bản sao, hai tên cùng trỏ tới một list.
- [x] 4 :: Cùng một list nên thêm qua `b` thì nhìn từ `a` cũng thấy.
- [ ] Báo lỗi :: Không có gì sai ở đây.
:::

# 2. Dãy tủ khóa ở trường
> Tủ đánh số liên tiếp, cái nọ sát cái kia.

Biết tủ số 1 ở đâu và mỗi tủ rộng bao nhiêu thì bạn đi thẳng tới tủ số 250, không cần nhìn 249 tủ kia. Đó là mảng: **các ô cùng kích thước, nằm liền nhau trong bộ nhớ**.

Cái giá là chỗ nằm liền nhau. Lớp bạn thuê 8 tủ liền nhau, giờ có thêm người thứ 9 mà tủ số 9 lớp khác đã thuê. Cách duy nhất là tìm một dãy trống dài hơn và **dọn cả 8 người sang**.

# 3. Thuê dư bao nhiêu là vừa
> Mỗi lần dọn là một lần chép toàn bộ.

Nếu mỗi lần thiếu chỉ thuê thêm đúng một tủ thì người mới nào tới cũng phải dọn cả lớp. Thêm n người tốn 1 + 2 + 3 + ... + n lần chép, tức O(n²).

Nếu mỗi lần thiếu thì thuê **gấp đôi**, việc dọn thưa dần: ở 1, 2, 4, 8, 16... Tổng số lần chép là 1 + 2 + 4 + ... + n, chưa tới 2n. Chia đều cho n lần thêm, mỗi lần chưa tới 2 lần chép.

Vì vậy người ta nói `append` là **O(1) tính trung bình** (amortized): đa số lần rất rẻ, thỉnh thoảng một lần đắt, tổng lại vẫn rẻ.

:::hoi vi-sao tay
Nhân đôi thì có lúc một nửa số ô bỏ trống. Vì sao vẫn chấp nhận?
- [x] Đổi bộ nhớ lấy tốc độ, và phần dư có giới hạn :: Không bao giờ phí quá khoảng một nửa, đổi lại append rẻ. CPython còn dè hơn: chỉ xin dư khoảng 1/8.
- [ ] Vì bộ nhớ luôn thừa :: Không phải lúc nào cũng thừa. Với embedding hàng chục GB, người ta tạo mảng đúng kích thước ngay từ đầu.
- [ ] Vì Python tự xóa ô trống :: Nó giữ lại để dùng cho các lần append sau.
:::

# 4. Xem mảng lớn lên
> Ô None là chỗ đã thuê nhưng chưa ai dùng.

:::thuat khoa=them-vao-mang
## Nhân đôi
goi: chay(ds)
nhap: ds = [3, 8, 5, 1, 9] :: Các số thêm vào
mau: Một số | ds=[7]
mau: Chín số | ds=[1, 2, 3, 4, 5, 6, 7, 8, 9]
kiem: 1 <= len(ds) <= 16 :: Nhập từ 1 tới 16 số.
ve: day o | sang=n-1 | bo=range(n,len(o)) | ten=Mảng đang dùng
ve: day moi | an=co | ten=Mảng mới khi phải dọn
bien: n, suc_chua
do: ds = list(range(n)) | 1,2,4,8,16,32,64
---
def chay(ds):
    suc_chua, n = 1, 0  #= Thuê một ô
    o = [None] * suc_chua  #: Bắt đầu với một ô trống.
    for x in ds:
        if n == suc_chua:  #= Hết chỗ chưa?  #: Có {n} số trong {suc_chua} ô. || Hết chỗ. || Còn chỗ.
            suc_chua *= 2  #= Thuê mảng mới gấp đôi
            moi = [None] * suc_chua  #: Thuê mảng mới {suc_chua} ô.
            for i in range(n):
                moi[i] = o[i]  #= Chép từng số sang  #+ lần chép  #: Chép {o[i]} sang ô {i}.
            o = moi
            del moi
        o[n] = x  #= Đặt số mới vào ô trống đầu tiên  #+ lần chép
        n += 1  #: Đặt {x} vào ô {n - 1}. Đang có {n} số.
    return o[:n]
## Mỗi lần thêm một ô
goi: chay(ds)
nhap: ds = [3, 8, 5, 1, 9] :: Các số thêm vào
kiem: 1 <= len(ds) <= 9 :: Nhập từ 1 tới 9 số.
ve: day o | sang=n-1 | ten=Mảng đang dùng
bien: n
do: ds = list(range(n)) | 1,2,4,8,16,32,64
---
def chay(ds):
    o, n = [], 0
    for x in ds:
        moi = [None] * (n + 1)  #: Thuê mảng mới {n + 1} ô, chỉ dư đúng một chỗ.
        for i in range(n):
            moi[i] = o[i]  #+ lần chép
        moi[n] = x  #+ lần chép
        o = moi
        n += 1  #: Phải chép lại {n - 1} số cũ chỉ để thêm {x}.
    return o
:::

So hai đồ thị phía dưới minh họa khi đổi giữa hai cách. Cách nhân đôi bám theo O(n), cách thêm một ô dốc lên theo O(n²).

| Thao tác trên list | Chi phí | Vì sao |
|---|---|---|
| `ds[i]`, `ds[i] = x` | O(1) | Tính ra địa chỉ |
| `ds.append(x)`, `ds.pop()` | O(1) trung bình | Làm ở cuối, hiếm khi phải dọn |
| `ds.insert(0, x)`, `ds.pop(0)` | O(n) | Dời mọi ô còn lại |
| `x in ds` | O(n) | Dò từng ô |

# 5. Tự code một mảng động
> Bạn chỉ được dùng một list có kích thước cố định, không được gọi append.

:::code them-vao-mang
:::

# 6. Trong AI: tạo tensor đúng kích thước từ đầu
> Nối dần từng vector là lỗi hiệu năng hay gặp nhất của người mới.

:::chay noi_dan.py
def chep_khi_noi_dan(n_vector, chieu):
    """Mỗi lần nối, tensor cũ bị chép lại toàn bộ."""
    return sum(i * chieu for i in range(n_vector))

def chep_khi_tao_san(n_vector, chieu):
    return n_vector * chieu

n, d = 10_000, 768
a, b = chep_khi_noi_dan(n, d), chep_khi_tao_san(n, d)
print(f"Nối dần từng vector : {a:>15,} số bị chép thừa")
print(f"Tạo sẵn rồi điền vào: {b:>15,} số được ghi")
print(f"Gấp {a / b:,.0f} lần")
:::

`np.concatenate` hay `torch.cat` trong vòng lặp chính là cách "mỗi lần thêm một ô". Tensor không có chỗ dư như list. Hãy gom vào một list Python rồi nối đúng một lần ở cuối, hoặc tạo sẵn mảng đủ lớn.

# 7. Lỗi hay gặp
> Cả hai đều chạy đúng, chỉ là chậm hoặc sót.

:::hoi loi-1
In ra gì?
```
ds = [2, 4, 6, 7]
for x in ds:
    if x % 2 == 0:
        ds.remove(x)
print(ds)
```
- [ ] [7] :: Đó là điều người viết mong muốn. Nhưng xóa một phần tử thì các phần tử sau dồn lên.
- [x] [4, 7] :: Xóa 2 thì 4 dồn về ô 0, còn vòng lặp đã sang ô 1 nên bỏ sót 4. Hãy tạo list mới: `[x for x in ds if x % 2]`.
- [ ] Báo lỗi :: Với dict thì báo lỗi, còn list thì im lặng cho ra kết quả sai.
:::

:::hoi loi-2 tay
Lấy lần lượt từng việc ở **đầu** một list dài 100 000 bằng `ds.pop(0)` thì sao?
- [ ] Nhanh, vì mỗi lần chỉ lấy một phần tử :: Lấy một phần tử, nhưng dời 99 999 phần tử còn lại.
- [x] Chậm, mỗi lần đều dời cả dãy :: Tổng là O(n²). Dùng `collections.deque` thì mỗi lần `popleft` là O(1).
- [ ] Báo lỗi :: `pop(0)` hợp lệ, chỉ là tốn kém.
:::

# 8. Bài tập
> Cả ba bài đều sửa mảng tại chỗ, không tạo list mới.

:::baitap don-so-khong xoay-mang tich-tru-minh
:::

# 9. Kiểm tra
> Vẽ các ô ra giấy khi trả lời.

:::giaithich giai-thich
Giải thích vì sao `append` được gọi là O(1) dù thỉnh thoảng có lần phải chép cả mảng.
- Khi đầy, mảng mới lớn gấp một hệ số nào đó chứ không chỉ thêm một ô.
- Sau mỗi lần dọn, phải thêm rất nhiều phần tử nữa mới tới lần dọn kế tiếp.
- Tổng số lần chép cho n lần thêm chỉ khoảng vài lần n, chia đều ra thì mỗi lần là hằng số.
:::

:::hoi kt-1 tay
Việc nào trên list là O(1)?
- [ ] `ds.insert(0, x)` :: Phải dời mọi phần tử sang phải.
- [x] `ds[len(ds) // 2]` :: Đọc theo chỉ số luôn là tính địa chỉ rồi nhảy tới.
- [ ] `ds.index(x)` :: Phải dò từ đầu tới khi gặp.
:::
