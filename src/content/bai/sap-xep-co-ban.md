---
title: Sắp xếp cơ bản
phase: 3
order: 10
summary: Bubble, insertion, selection. Ba cách O(n²) dễ hiểu, và vì sao một trong số đó vẫn nằm trong sorted của Python.
pattern: bất biến của vòng lặp
needs: [mang-dong, big-o]
mainTask: chen-dan
lab:
  id: sap-xep-co-ban
  title: Ba cách sắp xếp O(n²)
  text: So số lần so sánh và đổi chỗ của bubble, insertion và selection.
videos:
  - "JU767SDMDvA | Insertion sort in 2 minutes | Michael Sambol | Cả video, dừng lại đoán trước mỗi bước | Hai phút, chỉ có hình. | Dãy đã sắp sẵn thì insertion sort tốn bao nhiêu bước?"
  - "g-PGLbMth_g | Selection sort in 3 minutes | Michael Sambol | Cả video | Đặt cạnh video kia để so hai cách làm. | Cách nào ít lần đổi chỗ hơn?"
sources:
  - "Sorting Techniques | https://docs.python.org/3/howto/sorting.html | sorted giữ nguyên thứ tự của phần tử bằng nhau, và cách dùng key"
  - "listsort.txt trong CPython | https://github.com/python/cpython/blob/main/Objects/listsort.txt | Python dùng binary insertion sort cho đoạn ngắn trước khi trộn"
---

# 1. Xếp bài trên tay
> Bạn nhận từng lá bài và muốn chúng luôn theo thứ tự.

:::hoi doan-1 tay
Trên tay đang có 3, 5, 9. Nhận thêm lá 4 thì bạn làm gì?
- [ ] Trộn cả bốn lá lại rồi xếp từ đầu cho chắc, vì chỉ có bốn lá thôi :: Không ai làm vậy, vì ba lá kia đã đúng thứ tự.
- [x] Dò từ phải sang, gặp lá nhỏ hơn 4 thì chèn vào sau nó :: Đó chính là insertion sort. Bạn đã biết thuật toán này từ lâu.
- [ ] Đổi chỗ 4 với 3 :: Sẽ ra 4, 5, 9, 3, chưa đúng thứ tự.
:::

:::hoi nhac-1 tay
Nhắc bài Big O. Hai vòng lặp lồng nhau, vòng trong chạy 0, 1, 2, ..., n − 1 lượt. Tổng số lượt là O gì?
- [ ] O(n) :: Cộng lại là n(n − 1)/2, có n² ở trong.
- [x] O(n²) :: n(n − 1)/2 bằng nửa n² trừ nửa n. Bỏ hằng số và phần nhỏ, còn n².
- [ ] O(n log n) :: Vòng trong giảm đều từng lượt, không giảm một nửa.
:::

# 2. Ba cách xếp một hàng người theo chiều cao
> Cùng một kết quả, ba cách nghĩ khác nhau.

- **Bubble sort:** đi dọc hàng, thấy hai người cạnh nhau sai thứ tự thì đổi chỗ. Hết một lượt, người cao nhất trôi về cuối. Lặp lại.
- **Selection sort:** nhìn cả hàng, tìm người thấp nhất, đưa lên đầu. Tìm người thấp nhất trong phần còn lại, đưa lên thứ hai.
- **Insertion sort:** phần đầu hàng luôn đúng thứ tự. Gọi từng người tiếp theo chèn vào đúng chỗ trong phần đó.

# 3. Vì sao học thứ sẽ không dùng
> Trong công việc, bạn gọi `sorted()`.

Ba lý do:

1. Chúng dạy cách **chứng minh vòng lặp đúng**. Hỏi: sau mỗi lượt, điều gì chắc chắn đúng? Với insertion sort: `ds[:i]` luôn đã xếp. Điều đó gọi là **bất biến** (invariant). Khi i chạy hết, cả dãy đã xếp.
2. Chúng cho thấy Big O không phải tất cả. Dãy **gần như đã xếp**, insertion sort chỉ tốn O(n).
3. Với dãy ngắn vài chục phần tử, insertion sort nhanh hơn cả merge sort. Vì vậy `sorted` của Python dùng nó cho các đoạn nhỏ.

:::hoi vi-sao tay
Dãy đã xếp sẵn, chỉ có một phần tử lệch chỗ hai ô. Cách nào gần như không tốn gì?
- [x] Insertion sort :: Mỗi phần tử chỉ so một lần rồi dừng, trừ phần tử lệch. Tổng khoảng n lần.
- [ ] Selection sort :: Luôn phải nhìn hết phần còn lại để chắc chắn đâu là nhỏ nhất, dãy thế nào cũng vậy.
- [ ] Cả ba như nhau :: Bộ đếm ở bước 4 cho thấy khác hẳn.
:::

## Làm thử bằng tay: insertion sort trên `[5, 2, 4, 1]`

Dấu `|` ngăn phần đã xếp với phần chưa xếp:

| Lượt | Cầm lên | Trước | Sau |
|---|---|---|---|
| 1 | 2 | `5 \| 2 4 1` | `2 5 \| 4 1` |
| 2 | 4 | `2 5 \| 4 1` | `2 4 5 \| 1` |
| 3 | 1 | `2 4 5 \| 1` | `1 2 4 5 \|` |

Mỗi lượt: cầm một số lên, đẩy những số lớn hơn nó sang phải một ô, tới khi thấy chỗ thì đặt xuống. Giống hệt cách bạn xếp bài trên tay.

**Đếm công việc.** Lượt thứ i phải dời nhiều nhất i số. Tổng nhiều nhất là 1 + 2 + ... + (n−1) = n(n−1)/2, tức O(n²). Còn nếu dãy đã xếp sẵn thì lượt nào cũng chỉ so một lần rồi thôi, tổng O(n).

**Ổn định** (*stable*): hai phần tử bằng nhau có giữ nguyên thứ tự cũ không? Insertion sort có, vì chỉ dời những số **lớn hơn hẳn**. Tính chất này quan trọng khi bạn xếp theo tên rồi xếp tiếp theo điểm: người cùng điểm vẫn theo thứ tự tên. `sorted` của Python cũng ổn định.

# 4. Chạy cả ba trên cùng một dãy
> Bấm **Gần xếp** ở từng cách rồi so bộ đếm.

:::thuat khoa=chen-dan
## Insertion sort
goi: chen(ds)
nhap: ds = [5, 2, 8, 1, 9, 3] :: Dãy số
mau: Gần xếp | ds=[1, 2, 3, 5, 4, 6, 7]
mau: Ngược | ds=[6, 5, 4, 3, 2, 1]
mau: Đã xếp | ds=[1, 2, 3, 4, 5, 6]
kiem: 1 <= len(ds) <= 10 :: Nhập từ 1 tới 10 số.
ve: cot ds | tro=i,j | sang=j | vung=0,i | ten=Phần sáng luôn đã xếp, trừ số đang chèn
bien: i, j
do: ds = list(range(n, 0, -1)) | 2,4,8,16,32,64
---
def chen(ds):
    for i in range(1, len(ds)):  #= Lấy số tiếp theo ra chèn
        j = i  #: Chèn {ds[i]} vào phần đã xếp {ds[:i]}.
        while j > 0:
            if ds[j - 1] <= ds[j]:  #= So với số ngay bên trái  #+ so sánh  #: So {ds[j - 1]} với {ds[j]}. || Đúng thứ tự, dừng. || Sai thứ tự, đổi chỗ.
                break
            ds[j - 1], ds[j] = ds[j], ds[j - 1]  #= Bên trái lớn hơn thì đổi chỗ  #+ đổi chỗ
            j -= 1  #: Đổi xong, {ds[j]} lùi về ô {j}.
    return ds  #= Hết số: cả dãy đã xếp  #: Mọi số đã được chèn. Xong.
## Selection sort
goi: chon(ds)
nhap: ds = [5, 2, 8, 1, 9, 3] :: Dãy số
mau: Gần xếp | ds=[1, 2, 3, 5, 4, 6, 7]
mau: Đã xếp | ds=[1, 2, 3, 4, 5, 6]
kiem: 1 <= len(ds) <= 10 :: Nhập từ 1 tới 10 số.
ve: cot ds | tro=i,nho,j | sang=j | xong=range(i) | ten=Viền đôi là phần đã đúng chỗ
bien: i, j, nho
do: ds = list(range(n, 0, -1)) | 2,4,8,16,32,64
---
def chon(ds):
    for i in range(len(ds) - 1):
        nho = i  #: Tìm số nhỏ nhất từ ô {i} trở đi. Tạm coi là {ds[i]}.
        for j in range(i + 1, len(ds)):
            if ds[j] < ds[nho]:  #+ so sánh  #: So {ds[j]} với số nhỏ nhất tạm thời {ds[nho]}. || Nhỏ hơn. || Không nhỏ hơn.
                nho = j
        ds[i], ds[nho] = ds[nho], ds[i]  #+ đổi chỗ  #: Đưa {ds[i]} về ô {i}. Nó sẽ không bao giờ phải dời nữa.
    i = len(ds)
    return ds  #: Số cuối cùng tự đúng chỗ.
## Bubble sort
goi: noi(ds)
nhap: ds = [5, 2, 8, 1, 9, 3] :: Dãy số
mau: Gần xếp | ds=[1, 2, 3, 5, 4, 6, 7]
mau: Đã xếp | ds=[1, 2, 3, 4, 5, 6]
kiem: 1 <= len(ds) <= 10 :: Nhập từ 1 tới 10 số.
ve: cot ds | tro=j | sang=j,j+1 | xong=range(cuoi+1,len(ds)) | ten=Viền đôi là phần đã đúng chỗ
bien: j, cuoi, doi
do: ds = list(range(n, 0, -1)) | 2,4,8,16,32,64
---
def noi(ds):
    for cuoi in range(len(ds) - 1, 0, -1):
        doi = False
        for j in range(cuoi):
            if ds[j] > ds[j + 1]:  #+ so sánh  #: So {ds[j]} với {ds[j + 1]}. || Sai thứ tự. || Đúng thứ tự.
                ds[j], ds[j + 1] = ds[j + 1], ds[j]  #+ đổi chỗ  #: Đổi chỗ, {ds[j + 1]} nổi sang phải.
                doi = True
        if not doi:
            break  #: Cả lượt không phải đổi lần nào, nghĩa là đã xếp xong.
    return ds
:::

| | So sánh | Đổi chỗ | Dãy đã xếp |
|---|---|---|---|
| Insertion | tới n²/2 | tới n²/2 | O(n) |
| Selection | luôn n²/2 | tối đa n | vẫn O(n²) |
| Bubble | tới n²/2 | tới n²/2 | O(n), nếu có cờ `doi` |

# 5. Tự code: insertion sort
> Viết bất biến ra trước: sau lượt thứ i, đoạn nào chắc chắn đã xếp?

:::code chen-dan
:::

# 6. Trong AI: xếp theo nhiều tiêu chí
> Bạn sẽ gọi `sorted` với `key` hàng trăm lần.

:::chay xep_ket_qua.py
ket_qua = [  #: List các dict, mỗi dict là một model đã đo.
    {"ten": "model A", "f1": 0.82, "ms": 120},
    {"ten": "model B", "f1": 0.88, "ms": 450},
    {"ten": "model C", "f1": 0.88, "ms": 90},
    {"ten": "model D", "f1": 0.75, "ms": 30},
]
# F1 cao trước, bằng nhau thì nhanh hơn trước
for r in sorted(ket_qua, key=lambda r: (-r["f1"], r["ms"])):  #: `key` là hàm trả về thứ dùng để so. Ở đây là tuple `(-f1, ms)`: so F1 trước, dấu trừ để số lớn đứng trước. Bằng nhau mới so `ms`, số nhỏ đứng trước.
    print(f"{r['ten']}: F1 {r['f1']}, {r['ms']} ms")  #: Model C đứng trên model B: cùng F1 nhưng nhanh hơn năm lần.
:::

`key` trả về một tuple thì Python so phần tử đầu, bằng nhau mới so phần tử sau. Dấu trừ đảo chiều cho một tiêu chí. Khi chọn top-k token để sinh chữ, hay xếp hạng tài liệu trong RAG, bạn dùng đúng mẫu này.

# 7. Lỗi hay gặp
> Một lỗi về mép dãy, một lỗi về `sort`.

:::hoi loi-1
In ra gì?
```
ds = [3, 1, 2]
ds = ds.sort()
print(ds)
```
- [ ] [1, 2, 3] :: `sort` xếp tại chỗ và trả về None. Gán lại là mất luôn list.
- [x] None :: Hàm sửa tại chỗ trong Python thường trả về None để nhắc bạn. Muốn list mới thì dùng `sorted(ds)`.
- [ ] [3, 1, 2] :: `ds` không còn là list nữa.
:::

:::hoi loi-2
Insertion sort dưới đây viết `j >= 0` thay vì `j > 0`. In ra gì?
```
ds = [2, 1]
for i in range(1, len(ds)):
    j = i
    while j >= 0 and ds[j - 1] > ds[j]:
        ds[j - 1], ds[j] = ds[j], ds[j - 1]
        j -= 1
print(ds)
```
- [ ] [1, 2] :: Lần đổi đầu ra [1, 2], nhưng vòng lặp chưa dừng.
- [x] [2, 1] :: Khi j = 0, `ds[-1]` là phần tử cuối trong Python, không báo lỗi. Nó so 2 với 1 rồi đổi ngược trở lại. C++ thì đọc ra ngoài mảng.
- [ ] Báo IndexError :: Chỉ số −1 hợp lệ trong Python. Chính vì vậy lỗi này khó thấy.
:::

# 8. Bài tập
> Bài khó nối sang bài Quick Sort.

:::baitap k-nho-nhat xep-ba-mau dem-nghich-the
:::

# 9. Kiểm tra
> Dùng chữ "bất biến" trong câu trả lời.

:::giaithich giai-thich
Vì sao insertion sort đúng? Hãy nêu bất biến của nó.
- Trước mỗi lượt i, đoạn `ds[:i]` đã xếp.
- Lượt i chèn `ds[i]` vào đúng chỗ trong đoạn đó, nên `ds[:i+1]` cũng đã xếp.
- Lúc đầu `ds[:1]` có một phần tử, hiển nhiên đã xếp.
- Khi i chạy hết thì đoạn đó là cả dãy.
:::

:::hoi kt-1 tay
Một cách sắp xếp gọi là **ổn định** (stable) khi nào?
- [x] Hai phần tử bằng nhau giữ nguyên thứ tự trước sau như ban đầu :: `sorted` của Python ổn định. Nhờ vậy bạn có thể xếp theo tên, rồi xếp tiếp theo điểm, và người cùng điểm vẫn theo tên.
- [ ] Lần nào chạy cũng mất cùng một thời gian, dù dữ liệu có thứ tự hay không :: Đó là chuyện khác.
- [ ] Không dùng thêm bộ nhớ :: Đó gọi là sắp xếp tại chỗ (in-place).
:::
