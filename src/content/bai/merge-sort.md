---
title: Merge Sort
phase: 3
order: 12
summary: Chia đôi tới khi chỉ còn một phần tử, rồi trộn hai dãy đã sắp. Luôn O(n log n).
pattern: chia để trị, trộn hai dãy
needs: [de-quy, binary-search]
mainTask: tron-hai-day
lab:
  id: merge-sort
  title: Merge Sort
  text: Xem dãy bị chia nhỏ rồi trộn lại, đếm số lần so sánh.
sources:
  - title: Sorting Techniques
    url: https://docs.python.org/3/howto/sorting.html
    note: sorted và list.sort giữ nguyên thứ tự của các phần tử bằng nhau
    checked: "2026-12-23"
---

# 1. Trộn hai chồng bài
> x

:::hoi doan-1
In ra gì?
```
a = [3, 1]
b = sorted(a)
print(a, b)
```
- [ ] [1, 3] [1, 3] :: `sorted` không đổi list gốc.
- [x] [3, 1] [1, 3] :: `sorted` trả về list mới, `a.sort()` mới đổi tại chỗ.
:::

# 2. x
> y

z

# 3. x
z

# 4. x
> y

:::thuat khoa=tron-hai-day
## Merge Sort
goi: sap(ds, 0, len(ds) - 1)
nhap: ds = [5, 2, 8, 1, 9, 3] :: Dãy số
mau: Ngược | ds=[6, 5, 4, 3, 2, 1]
mau: Đã sắp | ds=[1, 2, 3, 4, 5, 6]
mau: Một phần tử | ds=[4]
kiem: 1 <= len(ds) <= 10 :: Nhập từ 1 tới 10 số.
ve: cot ds | tro=i,j | vung=lo,hi | ten=Dãy đang sắp
ve: day ra | ten=Dãy trộn được
ve: caygoi | ten=Các lần gọi
bien: lo, giua, hi
nhan: {ds[lo:hi+1]}
chi: sap
do: ds = [((i * 7919) % 997) for i in range(n)] | 1,2,4,8,16,32,64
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
    sap(ds, lo, giua)  #= Sắp nửa trái
    sap(ds, giua + 1, hi)  #= Sắp nửa phải
    tron(ds, lo, giua, hi)  #= Trộn hai nửa  #: Đoạn từ {lo} tới {hi} đã xếp xong: {ds[lo:hi+1]}.
:::

# 5. x
:::code tron-hai-day
:::

# 6. x
z

# 7. x
:::hoi loi-1 tay
Câu
- [x] a :: b
- [ ] c :: d
:::

# 8. x
:::baitap tron-hai-day
:::

# 9. x
:::hoi kt-1 tay
Câu
- [x] a :: b
- [ ] c :: d
:::
