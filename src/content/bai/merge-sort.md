---
title: Merge Sort
phase: 3
order: 11
summary: Chia đôi tới khi chỉ còn một phần tử, rồi trộn hai dãy đã xếp. Luôn O(n log n), dãy xấu thế nào cũng vậy.
pattern: chia để trị, trộn hai dãy đã xếp
needs: [de-quy, sap-xep-co-ban]
mainTask: merge-sort
lab:
  id: merge-sort
  title: Merge Sort
  text: Xem dãy bị chia nhỏ rồi trộn lại, đếm số lần so sánh.
videos:
  - "4VqmGXwpLqc | Merge sort in 3 minutes | Michael Sambol | Dài 3 phút, xem cả video | Có hình cho cả bước chia và bước trộn. | Bước nào thật sự làm công việc sắp xếp, chia hay trộn?"
books:
  - "Grokking Algorithms, bản 2 | Aditya Bhargava | Chương 4, phần Divide and conquer | Dạy cách nghĩ chia để trị bằng bài chia mảnh ruộng. | https://www.manning.com/books/grokking-algorithms-second-edition"
sources:
  - "Sorting Techniques | https://docs.python.org/3/howto/sorting.html | sorted và list.sort giữ nguyên thứ tự của các phần tử bằng nhau"
  - "listsort.txt trong CPython | https://github.com/python/cpython/blob/main/Objects/listsort.txt | Thuật toán của Python tìm các đoạn đã xếp sẵn rồi trộn chúng"
---

# 1. Hai chồng bài đã xếp
> Mỗi chồng có 5 lá, đã xếp tăng dần, ngửa mặt lên.

:::hoi doan-1 tay
Trộn hai chồng thành một chồng đã xếp. Cần nhiều nhất bao nhiêu lần so sánh hai lá trên cùng?
- [ ] 25 lần, mỗi lá so với mọi lá bên kia :: Không cần. Lá nhỏ nhất còn lại chắc chắn nằm trên cùng một trong hai chồng.
- [x] 9 lần :: Mỗi lần so lấy ra được một lá. 10 lá, lá cuối cùng không cần so với ai.
- [ ] 5 lần :: Đó là trường hợp may nhất, khi một chồng nhỏ hơn hẳn chồng kia.
:::

:::hoi nhac-1 tay
Nhắc bài đệ quy. Mọi hàm đệ quy cần trường hợp dừng. Với việc sắp xếp một dãy, trường hợp dừng tự nhiên nhất là gì?
- [x] Dãy có 0 hoặc 1 phần tử :: Không có gì để sai thứ tự, nên nó đã xếp sẵn.
- [ ] Dãy có 10 phần tử :: Có thể dừng ở đó rồi dùng cách khác, nhưng chưa phải đơn giản nhất.
- [ ] Dãy đã xếp :: Phải kiểm tra mới biết, và không chắc bao giờ gặp.
:::

# 2. Chấm bài thi cả khoa
> 800 bài, cần xếp theo mã sinh viên.

Một người làm thì oải. Bạn chia cho hai người, mỗi người 400 bài, hẹn nhận lại hai chồng đã xếp. Hai người đó lại chia tiếp cho người khác. Tới lúc mỗi người cầm đúng một bài thì khỏi làm gì, trả lại ngay.

Trên đường trả về, ai cũng chỉ làm một việc: **trộn hai chồng đã xếp**. Việc này rất dễ, chỉ cần nhìn hai lá trên cùng.

# 3. Vì sao nhanh hơn O(n²)
> Đếm công việc theo từng tầng.

Dãy n phần tử chia đôi liên tục thì có khoảng log₂ n tầng. Ở mỗi tầng, tổng số phần tử cần trộn luôn là n. Vậy tổng là **n × log n**.

| n | Insertion sort, xấu nhất | Merge sort |
|---:|---:|---:|
| 1 000 | 500 000 | 10 000 |
| 1 000 000 | 500 tỷ | 20 triệu |

Với một triệu số, đó là chênh lệch giữa nửa ngày và vài giây.

**Cái giá:** cần thêm O(n) bộ nhớ để trộn. Và với dãy ngắn, chi phí gọi hàm lớn hơn phần tiết kiệm được.

# 4. Chia xuống rồi trộn lên
> Cây bên dưới là các lần gọi hàm. Viền sáng là đoạn đã xếp xong.

## Trộn hai chồng đã xếp, làm bằng tay

Chồng A: `2 5 8`. Chồng B: `1 5 9`. Chỉ nhìn hai lá trên cùng, lấy lá nhỏ hơn:

| So | Lấy | Kết quả |
|---|---|---|
| 2 với 1 | 1 từ B | `1` |
| 2 với 5 | 2 từ A | `1 2` |
| 5 với 5 | 5 từ **A** | `1 2 5` |
| 8 với 5 | 5 từ B | `1 2 5 5` |
| 8 với 9 | 8 từ A | `1 2 5 5 8` |
| A hết | phần còn lại của B | `1 2 5 5 8 9` |

Vì sao đúng? Lá trên cùng là nhỏ nhất của chồng nó, nên lá nhỏ hơn trong hai lá trên cùng là nhỏ nhất của **tất cả**. Mỗi lần so thì lấy đi được một lá, nên n lá tốn nhiều nhất n − 1 lần so.

Khi bằng nhau thì lấy bên **trái** trước. Nhờ vậy thứ tự cũ được giữ, tức là sắp xếp ổn định.

Còn phần "chia" thì không làm gì thông minh cả, chỉ cắt đôi. Toàn bộ công sức nằm ở phần "trộn" khi đi ngược lên. Kiểu thiết kế này tên là **chia để trị** (*divide and conquer*).


:::thuat khoa=merge-sort
## Merge Sort
goi: sap(ds, 0, len(ds) - 1)
nhap: ds = [5, 2, 8, 1, 9, 3] :: Dãy số
mau: Ngược | ds=[6, 5, 4, 3, 2, 1]
mau: Đã xếp | ds=[1, 2, 3, 4, 5, 6]
mau: Một phần tử | ds=[4]
kiem: 1 <= len(ds) <= 10 :: Nhập từ 1 tới 10 số.
ve: cot ds | tro=i,j | vung=lo,hi | ten=Dãy đang xếp
ve: day ra | an=co | ten=Dãy trộn được
ve: caygoi | ten=Các lần gọi
bien: lo, giua, hi
nhan: {ds[lo:hi+1]}
chi: sap
do: ds = [((i * 7919) % 997) for i in range(n)] | 2,4,8,16,32,64
---
def tron(ds, lo, giua, hi):
    ra, i, j = [], lo, giua + 1  #= Đặt i, j ở đầu hai nửa  #: Trộn {ds[lo:giua+1]} với {ds[giua+1:hi+1]}. i đứng ở đầu nửa trái, j ở đầu nửa phải.
    while i <= giua and j <= hi:  #= Còn cả hai nửa thì so sánh
        if ds[i] <= ds[j]:  #?? So {ds[i]} với {ds[j]}: lấy số nào? | Số bên trái, {ds[i]} | Số bên phải, {ds[j]}  #+ so sánh
            ra.append(ds[i])  #= Lấy số nhỏ hơn  #: {ds[i]} không lớn hơn {ds[j]} nên lấy số bên trái.
            i += 1
        else:
            ra.append(ds[j])  #: {ds[j]} nhỏ hơn {ds[i]} nên lấy số bên phải.
            j += 1
    ra += ds[i:giua + 1] + ds[j:hi + 1]  #= Một nửa hết: chép phần còn lại  #: Một nửa đã hết. Phần còn lại vốn đã xếp rồi, chép nguyên sang.
    ds[lo:hi + 1] = ra  #: Ghi {ra} trở lại vào dãy.

def sap(ds, lo, hi):
    if lo >= hi:
        return  #= Một phần tử: đã xếp sẵn  #: {ds[lo]} đứng một mình, coi như đã xếp.
    giua = (lo + hi) // 2  #= Chia đôi  #: Chia {ds[lo:hi+1]} thành {ds[lo:giua+1]} và {ds[giua+1:hi+1]}.
    sap(ds, lo, giua)  #= Xếp nửa trái
    sap(ds, giua + 1, hi)  #= Xếp nửa phải
    tron(ds, lo, giua, hi)  #= Trộn hai nửa  #: Đoạn từ ô {lo} tới ô {hi} đã xếp xong: {ds[lo:hi+1]}.
:::

Bấm **Đã xếp**: số lần so sánh vẫn gần như cũ. Merge sort không biết tận dụng dãy đẹp. Bù lại, không có dãy nào làm nó chậm hơn O(n log n).

# 5. Tự code
> Viết hàm trộn trước, chạy thử riêng nó. Rồi mới viết phần chia.

:::code merge-sort
:::

# 6. Trong AI: xếp dữ liệu lớn hơn RAM
> 200 GB văn bản để train, máy chỉ có 16 GB RAM.

:::chay xep_ngoai.py
import heapq  #: Có sẵn hàm trộn nhiều dãy đã xếp.

# Mỗi mẻ vừa đủ RAM: xếp xong ghi ra một file. Ở đây dùng list thay cho file.
me = [[3, 9, 27], [1, 4, 30], [2, 8, 21]]  #: Ba mẻ, mỗi mẻ đã xếp riêng. Tưởng tượng mỗi mẻ là một file 16 GB.

# heapq.merge chỉ giữ một phần tử của mỗi mẻ trong bộ nhớ
ra = heapq.merge(*me)  #: Dấu `*` rải ba mẻ ra thành ba đối số. Kết quả là một generator, **chưa làm gì cả**.
print(next(ra), next(ra), next(ra))  #: Hỏi ba số đầu tiên. Lúc này nó mới đọc, và chỉ đọc đúng phần cần.
print(list(ra))  #: Lấy nốt phần còn lại.
:::

Chia thành các mẻ vừa RAM, xếp từng mẻ, rồi trộn. Khi trộn chỉ cần đọc phần tử đầu của mỗi file. Lọc tài liệu trùng cho dữ liệu train LLM dùng đúng cách này. Spark và lệnh `sort` của Linux cũng vậy.

# 7. Lỗi hay gặp
> Cả hai đều nằm trong hàm trộn.

:::hoi loi-1
In ra gì?
```
def tron(a, b):
    ra, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            ra.append(a[i]); i += 1
        else:
            ra.append(b[j]); j += 1
    return ra

print(tron([1, 2, 9], [3, 4]))
```
- [ ] [1, 2, 3, 4, 9] :: Khi b hết thì vòng lặp dừng, số 9 còn nằm lại trong a.
- [x] [1, 2, 3, 4] :: Quên nối phần còn lại. Phải `return ra + a[i:] + b[j:]`.
- [ ] Báo IndexError :: Điều kiện vòng lặp chặn cả hai chỉ số nên không đọc ra ngoài.
:::

:::hoi loi-2 tay
Đổi `a[i] <= b[j]` thành `a[i] < b[j]` thì sao?
- [ ] Kết quả sai thứ tự ở những chỗ có số bằng nhau :: Các số vẫn tăng dần.
- [x] Vẫn tăng dần, nhưng mất tính ổn định :: Hai phần tử bằng nhau, cái bên phải được lấy trước nên thứ tự ban đầu bị đảo. Với số thì không thấy, với bản ghi có nhiều trường thì hỏng.
- [ ] Chạy chậm hơn hẳn :: Số lần so sánh gần như không đổi.
:::

# 8. Bài tập
> Cả ba bài đều dùng lại ý trộn các dãy đã xếp.

:::baitap tron-hai-day tron-tai-cho tron-k-day
:::

# 9. Kiểm tra
> Vẽ cây các lần gọi ra giấy.

:::giaithich giai-thich
Vì sao merge sort là O(n log n)?
- Mỗi lần gọi chia đôi dãy, nên có khoảng log₂ n tầng.
- Ở mỗi tầng, tổng các đoạn phải trộn dài đúng n phần tử.
- Trộn tốn thời gian tỷ lệ với số phần tử, nên mỗi tầng tốn n.
- Nhân lại là n × log n, và không phụ thuộc dãy ban đầu thế nào.
:::

:::hoi kt-1 tay
Khi nào nên chọn insertion sort thay vì merge sort?
- [x] Dãy rất ngắn, hoặc gần như đã xếp :: Đó là lý do `sorted` của Python ghép cả hai.
- [ ] Dãy rất dài và lộn xộn :: Đó là lúc O(n²) thua nặng nhất.
- [ ] Khi cần kết quả chính xác hơn :: Cả hai đều cho cùng kết quả.
:::
