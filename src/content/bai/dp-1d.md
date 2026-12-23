---
title: Dynamic Programming một chiều
phase: 3
order: 25
summary: Đừng tính lại thứ đã tính. Từ đệ quy chậm khủng khiếp tới một vòng lặp gọn, qua ba bước.
pattern: ghi nhớ, bảng một chiều
needs: [backtracking, de-quy]
mainTask: doi-tien
lab:
  id: dp-1d
  title: DP một chiều
  text: Điền bảng từng ô, xem mỗi ô lấy kết quả từ những ô nào.
videos:
  - "Y0lT9Fck7qI | Climbing Stairs - Dynamic Programming - Leetcode 70 - Python | NeetCode | Xem trước bước 5 cũng được, không lộ bài chính | Đi từ cây đệ quy tới bảng rồi tới hai biến. | Cây đệ quy có bao nhiêu nút giống hệt nhau?"
books:
  - "Grokking Algorithms, bản 2 | Aditya Bhargava | Chương 11, Dynamic programming | Làm bằng bảng trên giấy, giải thích vì sao mỗi ô chỉ cần nhìn vài ô trước. | https://www.manning.com/books/grokking-algorithms-second-edition"
sources:
  - "functools.cache | https://docs.python.org/3/library/functools.html#functools.cache | Ghi nhớ kết quả của hàm theo đối số, chỉ cần một dòng"
---

# 1. Leo cầu thang
> Mỗi lần bước 1 hoặc 2 bậc.

:::hoi doan-1 tay
Biết có 5 cách leo 4 bậc và 3 cách leo 3 bậc. Có mấy cách leo 5 bậc?
- [ ] 15 :: Hai trường hợp khác nhau thì cộng chứ không nhân.
- [x] 8 :: Bước cuối cùng là 1 bậc (từ bậc 4, có 5 cách) hoặc 2 bậc (từ bậc 3, có 3 cách). 5 + 3 = 8. Bạn vừa làm dynamic programming.
- [ ] 7 :: Đủ cả hai trường hợp thì là 5 + 3.
:::

:::hoi nhac-1 tay
Nhắc bài đệ quy. `fib(40)` viết đệ quy thường mất hàng chục giây, thêm `@cache` thì xong ngay. Vì sao?
- [ ] `@cache` dịch hàm sang C nên mỗi lần gọi nhanh hơn hàng nghìn lần so với trước :: Nó chỉ cất kết quả vào dict.
- [x] Cùng một `fib(k)` được hỏi hàng triệu lần, giờ chỉ tính một lần :: Chỉ có 41 bài toán khác nhau. Bài hôm nay là ý này, làm cho có hệ thống.
- [ ] Nó bỏ bớt bước cộng :: Số phép cộng khác nhau vẫn vậy, chỉ bỏ phần lặp lại.
:::

# 2. Cuốn sổ của người lười
> Ai hỏi gì, trả lời xong ghi vào sổ. Hỏi lại thì mở sổ.

DP không phải một thuật toán, nó là đệ quy cộng với một cuốn sổ. Dùng được khi có đủ hai điều:

1. **Đáp án lớn ghép từ đáp án nhỏ.** Số cách leo 5 bậc tính được từ 4 bậc và 3 bậc.
2. **Bài nhỏ bị hỏi lại nhiều lần.** Nếu mỗi bài nhỏ chỉ được hỏi một lần thì ghi sổ chẳng ích gì. Merge sort là ví dụ: các nửa không trùng nhau.

# 3. Ba bước để nghĩ ra
> Đừng cố nhìn ra bảng ngay. Đi từ đệ quy.

**Bước 1. Đặt câu hỏi nhỏ bằng lời.** "f(i) là gì?" Phải viết được thành một câu rõ ràng. Đây là bước quan trọng nhất và hay bị bỏ qua nhất.

**Bước 2. Hỏi về lựa chọn cuối cùng.** Bước cuối là 1 bậc hay 2 bậc? Đồng tiền cuối cùng là đồng nào? Mỗi lựa chọn dẫn tới một bài nhỏ hơn. Ghép lại thành công thức.

**Bước 3. Trường hợp gốc.** Bài nhỏ nhất, biết ngay đáp án.

Có công thức rồi thì viết theo hai kiểu:

| Từ trên xuống | Từ dưới lên |
|---|---|
| Đệ quy cộng `@cache` | Vòng lặp điền bảng |
| Viết y như công thức | Phải nghĩ thứ tự điền |
| Có thể tràn đệ quy | Không tràn, thường tiết kiệm bộ nhớ hơn |

:::hoi vi-sao tay
Bài nào **không** hợp với DP?
- [ ] Đếm số cách leo n bậc :: Bài nhỏ lặp lại rất nhiều.
- [x] Liệt kê mọi hoán vị của một dãy :: Phải in ra n! kết quả thì không có cách nào nhanh hơn n!. DP giúp khi hỏi **bao nhiêu**, **lớn nhất**, **có hay không**.
- [ ] Đổi tiền với ít đồng nhất :: Đúng dạng DP, và là bài chính hôm nay.
:::

# 4. Điền bảng từng ô
> Ô cam đang được tính. Ô viền xanh là các ô nó nhìn tới.

## Làm thử bằng tay

Đồng 1, 3, 4. Hỏi `f(t)`: số đồng ít nhất để có đúng `t`.

Lựa chọn cuối cùng: đồng cuối là 1, 3 hay 4? Nếu là 3 thì trước đó phải có `t − 3`, tốn `f(t − 3)` đồng, cộng đồng này là 1. Vậy:

> f(t) = 1 + nhỏ nhất của f(t−1), f(t−3), f(t−4)

| t | f(t−1) | f(t−3) | f(t−4) | f(t) |
|---|---|---|---|---|
| 0 | | | | 0 |
| 1 | 0 | | | 1 |
| 2 | 1 | | | 2 |
| 3 | 2 | 0 | | 1 |
| 4 | 1 | 1 | 0 | 1 |
| 5 | 1 | 2 | 1 | 2 |
| 6 | 2 | **1** | 2 | **2** |

Dòng cuối: 6 = 3 + 3. Tham lam lấy đồng 4 trước rồi mắc kẹt với 1 + 1.

Muốn điền `f(6)` phải có sẵn `f(5)`, `f(3)`, `f(2)`. Điền từ nhỏ tới lớn là tự khắc có. **Thứ tự điền** suy ra từ chỗ công thức nhìn tới.

:::chay cau_thang.py
from functools import cache
def cham(n):  #: Số cách leo `n` bậc, mỗi bước 1 hoặc 2 bậc. Viết thẳng từ câu "bước cuối là 1 hay 2".
    return 1 if n <= 1 else cham(n - 1) + cham(n - 2)
nhanh = cache(lambda n: 1 if n <= 1 else nhanh(n - 1) + nhanh(n - 2))  #: Y hệt công thức trên, thêm cuốn sổ.
def bang(n):  #: Từ dưới lên. Công thức chỉ nhìn lại hai ô, nên chỉ cần giữ **hai** con số, không cần cả bảng.
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b
print(cham(20), nhanh(20), bang(20))
print(bang(100))  #: Bản `cham` thì tới khi mặt trời tắt cũng chưa xong số này.
:::


:::thuat khoa=doi-tien
## Đổi tiền ít đồng nhất
goi: doi(dong, tien)
nhap: dong = [1, 3, 4] :: Các loại đồng
nhap: tien = 6 :: Số tiền
mau: Không đổi được | dong=[4, 6] | tien=9
mau: Một loại đồng | dong=[2] | tien=8
mau: Tiền bằng 0 | tien=0
kiem: 1 <= len(dong) <= 5 and min(dong) > 0 and 0 <= tien <= 14 :: Tối đa 5 loại đồng dương, số tiền từ 0 tới 14.
ve: bang [f] | o=(0, t) | tu=[(0, t - d)] if t >= d else [] | cot=range(tien + 1) | hang=["f"] | ten=f(t) là số đồng ít nhất để có đúng t
bien: t, d
do: dong, tien = [1, 3, 4], n | 1,2,4,8,16,32,64
---
def doi(dong, tien):
    t = d = 0
    f = [0] + [INF] * tien  #= f(0) = 0, các ô khác chưa biết  #: Có 0 đồng thì đổi được 0. Các ô khác chưa biết, coi là ∞.
    for t in range(1, tien + 1):  #= Tính từng số tiền, từ nhỏ tới lớn
        for d in dong:  #= Thử từng loại làm đồng cuối cùng  #+ phép thử
            if d <= t and f[t - d] + 1 < f[t]:  #= Dùng nó thì còn lại t − d, đã biết đáp án  #: Tính f({t}), thử đồng cuối là {d}: {f"còn lại {t - d}, cần f({t - d}) + 1 = {show(f[t - d] + 1)}" if d <= t else "lớn hơn cả số tiền"}. || Tốt hơn số đang có. || Không tốt hơn.
                f[t] = f[t - d] + 1  #= Tốt hơn thì ghi lại  #: Ghi f({t}) = {f[t]}.
    return f[tien] if f[tien] < INF else -1  #= Đáp án là f(tien)  #: Đáp án là f({tien}) = {f[tien]}. {"Không đổi được." if f[tien] == INF else ""}
## Leo cầu thang bằng đệ quy
goi: leo(n)
nhap: n = 5 :: Số bậc
mau: 6 bậc | n=6
kiem: 1 <= n <= 6 :: Từ 1 tới 6 bậc.
ve: caygoi | ten=Cây các lần gọi. Tìm những nút giống hệt nhau
nhan: {n}
do: n = n | 1,2,4,6,8,10,12,14
---
def leo(n):
    if n <= 1:  #+ lần gọi
        return 1  #: leo({n}) = 1, biết ngay.
    a = leo(n - 1)
    b = leo(n - 2)
    return a + b  #: leo({n}) = {a} + {b} = {a + b}.
:::

Chương trình thứ hai cho thấy vấn đề: `leo(2)` bị tính lại nhiều lần, và số lần gọi tăng theo cấp số nhân. Ghi sổ thì mỗi số chỉ tính một lần.

Bài đổi tiền còn cho thấy chỗ greedy thua: với đồng 1, 3, 4 và số tiền 6, bảng tìm ra 2 đồng, trong khi tham lam ra 3.

# 5. Tự code: đổi tiền
> Viết câu "f(t) là..." thành chú thích trước khi viết code.

:::code doi-tien
:::

# 6. Trong AI: tách một chuỗi thành các token tốt nhất
> Tokenizer Unigram của T5 và LLaMA đời đầu dùng đúng cách này.

:::chay tach_tu.py
from math import inf
# Điểm càng gần 0 càng hay gặp (log xác suất)
diem = {"học": -2.0, "h": -5.0, "ọc": -4.0, "máy": -2.2, "họcmáy": -9.0, "m": -5.0, "áy": -4.5}  #: Lấy log của xác suất, nên nhân xác suất thành **cộng** điểm.
def tach(s):
    tot = [(0.0, 0)] + [(-inf, 0)] * len(s)  #: `tot[i]` là (điểm tốt nhất để tách `i` ký tự đầu, mảnh cuối dài bao nhiêu). Chuỗi rỗng có điểm 0, còn lại chưa biết cách nào nên là âm vô cực.
    for i in range(1, len(s) + 1):  #: Tính lần lượt cho phần đầu dài 1, 2, 3...
        for k in range(1, i + 1):  #: Lựa chọn cuối cùng: mảnh cuối dài `k` ký tự.
            manh = s[i - k:i]
            if manh not in diem:
                continue
            moi = tot[i - k][0] + diem[manh]  #: Điểm tốt nhất của phần trước, cộng điểm của mảnh này.
            if moi > tot[i][0]:
                tot[i] = (moi, k)  #: Nhớ cả điểm lẫn **lựa chọn**.
    ra, i = [], len(s)
    while i:  #: Lần ngược: đứng ở cuối, xem mảnh cuối dài bao nhiêu, cắt ra, lùi lại.
        k = tot[i][1]
        ra.append(s[i - k:i])
        i -= k
    return ra[::-1], tot[-1][0]  #: Các mảnh được lấy từ cuối về nên phải đảo.
print(tach("họcmáy"))
:::

Câu hỏi nhỏ: "điểm tốt nhất để tách i ký tự đầu là bao nhiêu". Lựa chọn cuối cùng: mảnh cuối là gì. Khác bài đổi tiền ở chỗ nhớ thêm lựa chọn để lần ngược lại, lấy được cả lời giải chứ không chỉ con số.

# 7. Lỗi hay gặp
> Trường hợp gốc và thứ tự vòng lặp.

:::hoi loi-1
Đếm số **cách** đổi tiền. In ra gì?
```
f = [1] + [0] * 3
for t in range(1, 4):
    for d in [1, 2]:
        if d <= t:
            f[t] += f[t - d]
print(f[3])
```
- [ ] 2 :: Có đúng 2 bộ khác nhau: 1+1+1 và 1+2. Nhưng code này không đếm như vậy.
- [x] 3 :: Nó đếm 1+2 và 2+1 là hai cách khác nhau. Muốn không tính thứ tự thì phải đổi vòng lặp: đồng ở ngoài, số tiền ở trong.
- [ ] 1 :: Còn hai cách có dùng đồng 2.
:::

:::hoi loi-2 tay
Trong bài đổi tiền, đặt `f = [0] * (tien + 1)` thay vì ∞ cho các ô chưa biết. Kết quả ra sao?
- [ ] Vẫn đúng :: Bài này lấy giá trị nhỏ nhất, mà 0 nhỏ hơn mọi đáp án thật.
- [x] Luôn ra 0 :: Không có gì nhỏ hơn 0 nên không ô nào được cập nhật. Tìm nhỏ nhất thì ô chưa biết phải là ∞, tìm lớn nhất thì là −∞.
- [ ] Báo lỗi :: Chạy êm, chỉ có đáp án sai.
:::

# 8. Bài tập
> Với mỗi bài, viết ra ba dòng: f(i) là gì, công thức, trường hợp gốc.

:::baitap trom-nha tach-cau day-con-tang
:::

# 9. Kiểm tra
> Không nhìn lại bước 3.

:::giaithich giai-thich
Khi gặp một bài mới, bạn nghi nó là DP. Bạn làm gì, theo thứ tự nào?
- Viết ra bằng lời câu hỏi nhỏ: f(i) nghĩa là gì.
- Hỏi lựa chọn cuối cùng có những khả năng nào, mỗi khả năng dẫn tới bài nhỏ nào.
- Ghép lại thành công thức và tìm trường hợp gốc.
- Kiểm tra các bài nhỏ có lặp lại không. Rồi viết bằng đệ quy có ghi nhớ hoặc bằng bảng.
:::

:::hoi kt-1 tay
Bảng có n ô, mỗi ô phải nhìn k ô trước đó. Tổng chi phí?
- [ ] O(2ⁿ) :: Đó là khi không ghi nhớ.
- [x] O(n × k) :: Số ô nhân với chi phí tính một ô. Bài DP nào cũng tính độ phức tạp như vậy.
- [ ] O(n + k) :: Mỗi ô đều phải làm k việc.
:::
