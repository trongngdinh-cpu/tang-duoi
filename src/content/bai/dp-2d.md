---
title: Dynamic Programming hai chiều
phase: 3
order: 28
summary: Hai thứ cùng thay đổi thì cần một bảng. So hai chuỗi, xếp ba lô, và đo hai câu khác nhau bao nhiêu.
pattern: bảng hai chiều, lần ngược lời giải
needs: [dp-1d]
mainTask: khoang-cach-sua
lab:
  id: dp-2d
  title: DP hai chiều
  text: Bảng khoảng cách sửa giữa hai từ, mỗi ô nhìn ba ô bên cạnh.
videos:
  - "Ua0GhsJSlWM | Longest Common Subsequence - Dynamic Programming - Leetcode 1143 | NeetCode | Xem sau khi làm bài Dãy con chung | Giải thích vì sao đi chéo khi hai chữ giống nhau. | Vì sao điền bảng từ góc dưới phải cũng được?"
sources:
  - "difflib | https://docs.python.org/3/library/difflib.html | So hai văn bản trong Python, dùng để hiện chỗ khác nhau"
---

# 1. Gõ nhầm
> Bạn gõ "hocj" thay vì "học". Máy đoán ra bằng cách nào?

:::hoi doan-1 tay
Mỗi bước được thêm một chữ, xóa một chữ, hoặc đổi một chữ. Ít nhất mấy bước để biến "meo" thành "mua"?
- [ ] 3 :: Chữ m giữ nguyên được.
- [x] 2 :: Đổi e thành u, đổi o thành a.
- [ ] 1 :: Có hai chữ khác nhau.
:::

:::hoi nhac-1 tay
Nhắc bài DP một chiều. Bước đầu tiên khi giải một bài DP là gì?
- [ ] Vẽ bảng ra giấy, điền trước hàng đầu và cột đầu :: Chưa biết mỗi ô nghĩa là gì thì vẽ bảng cũng vô ích.
- [x] Viết bằng lời câu hỏi nhỏ: f nghĩa là gì :: Ở bài này câu đó là: f(i, j) là số bước ít nhất để biến i chữ đầu của a thành j chữ đầu của b.
- [ ] Viết vòng lặp :: Đó là bước cuối.
:::

# 2. Hai con trỏ, mọi vị trí
> Câu hỏi nhỏ giờ phụ thuộc vào hai con số.

Ở bài đổi tiền, biết còn bao nhiêu tiền là đủ. So hai chuỗi thì phải biết đã đi tới đâu ở chuỗi thứ nhất **và** ở chuỗi thứ hai. Hai con số thì cần một bảng.

Dấu hiệu cần hai chiều: hai chuỗi, một lưới ô, một dãy cộng thêm một giới hạn như sức chứa ba lô, hoặc một đoạn từ i tới j.

# 3. Hỏi về cặp chữ cuối
> Bí quyết vẫn là lựa chọn cuối cùng.

Biến `a[:i]` thành `b[:j]`. Nhìn chữ cuối của hai bên:

- **Giống nhau:** không tốn gì, còn lại f(i−1, j−1).
- **Khác nhau:** tốn 1 bước, chọn cách rẻ nhất trong ba cách:
  - đổi chữ cuối: còn f(i−1, j−1), ô chéo
  - xóa chữ cuối của a: còn f(i−1, j), ô trên
  - thêm chữ cuối của b: còn f(i, j−1), ô trái

Trường hợp gốc: biến i chữ thành chuỗi rỗng thì xóa i lần. Biến chuỗi rỗng thành j chữ thì thêm j lần. Đó là hàng đầu và cột đầu.

Chi phí: số ô nhân 3, tức O(n × m). Con số tìm được tên là **khoảng cách Levenshtein**.

:::hoi vi-sao tay
Mỗi ô chỉ nhìn ô trên, ô trái và ô chéo. Vậy có cần giữ cả bảng không?
- [ ] Cần giữ cả bảng, vì ô cuối phụ thuộc vào mọi ô phía trước :: Chỉ cần nếu muốn lần ngược ra từng bước sửa.
- [x] Chỉ cần hai hàng, nếu chỉ hỏi con số cuối :: Hàng đang tính và hàng ngay trên. Bộ nhớ từ O(n × m) còn O(m).
- [ ] Chỉ cần một ô :: Ba ô bên cạnh nằm ở hai hàng.
:::

# 4. Bảng khoảng cách sửa
> Đoán số trong ô trước khi bấm Tiến.

## Làm thử bằng tay

Biến `mèo` thành `mẹo` rồi nhìn bảng. Ô ở hàng i, cột j là số bước để biến i chữ đầu của `mèo` thành j chữ đầu của `mẹo`.

| | rỗng | m | ẹ | o |
|---|---|---|---|---|
| **rỗng** | 0 | 1 | 2 | 3 |
| **m** | 1 | **0** | 1 | 2 |
| **è** | 2 | 1 | **1** | 2 |
| **o** | 3 | 2 | 2 | **1** |

Cách tính một ô, lấy ô (è, ẹ): hai chữ khác nhau, nên lấy số nhỏ nhất trong ba ô: chéo 0, trên 1, trái 1. Nhỏ nhất là 0, cộng 1 được **1**. Ô cuối (o, o): hai chữ giống nhau, chép thẳng ô chéo, vẫn là 1.

Đáp án là ô góc dưới bên phải: 1 bước, đổi `è` thành `ẹ`.

Mỗi ô chỉ nhìn **hàng ngay trên** và **ô bên trái**. Vì vậy chỉ cần giữ hai hàng trong bộ nhớ, từ O(n × m) xuống O(m). Muốn biết **đã sửa những gì** thì phải giữ cả bảng để lần ngược.


:::thuat khoa=khoang-cach-sua
## Khoảng cách sửa
goi: sua(a, b)
nhap: a = "meo" :: Từ thứ nhất
nhap: b = "mua" :: Từ thứ hai
mau: Thêm chữ | a="an" | b="xoan"
mau: Giống hệt | a="hoc" | b="hoc"
mau: Một bên rỗng | a="" | b="ai"
kiem: len(a) <= 6 and len(b) <= 7 :: Tối đa 6 và 7 chữ.
ve: bang f | o=(i, j) | tu=[(i - 1, j - 1), (i - 1, j), (i, j - 1)] if i and j else [] | hang=["∅"] + list(a) | cot=["∅"] + list(b) | xong=duong | ten=f(i, j): số bước biến phần đầu của từ thứ nhất thành phần đầu của từ thứ hai
bien: i, j
do: a, b = "a" * n, "b" * n | 1,2,4,8,16,32
---
def sua(a, b):
    i = j = 0
    duong = []
    f = [[i + j if i * j == 0 else "" for j in range(len(b) + 1)] for i in range(len(a) + 1)]  #= Hàng đầu và cột đầu: chỉ thêm hoặc chỉ xóa  #: Hàng đầu và cột đầu: chỉ toàn thêm hoặc toàn xóa.
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):  #= Điền từng ô, từ trái sang phải, từ trên xuống dưới  #+ ô
            if a[i - 1] == b[j - 1]:  #= Hai chữ cuối giống nhau thì lấy ô chéo
                f[i][j] = f[i - 1][j - 1]  #: "{a[i-1]}" giống "{b[j-1]}", không tốn gì. Lấy ô chéo: {f[i][j]}.
            else:
                f[i][j] = 1 + min(f[i - 1][j - 1], f[i - 1][j], f[i][j - 1])  #= Khác nhau thì 1 cộng số nhỏ nhất trong ba ô bên cạnh  #? "{a[i-1]}" khác "{b[j-1]}". Chéo {f[i-1][j-1]}, trên {f[i-1][j]}, trái {f[i][j-1]}. Ô này là mấy? | {f[i][j]} | {f[i][j] - 1} | {f[i][j] + 1}  #: "{a[i-1]}" khác "{b[j-1]}". Nhỏ nhất trong chéo {f[i-1][j-1]}, trên {f[i-1][j]}, trái {f[i][j-1]}, cộng 1 được {f[i][j]}.
    while i or j:  #= Đáp án ở góc dưới phải. Lần ngược để biết đã sửa gì
        duong.append((i, j))
        if i and j and (a[i - 1] == b[j - 1] or f[i][j] == 1 + f[i - 1][j - 1]):
            i, j = i - 1, j - 1  #: Lần ngược: {f"giữ {a[i]}" if a[i] == b[j] else f"đổi {a[i]} thành {b[j]}"}.
        elif i and f[i][j] == 1 + f[i - 1][j]:
            i -= 1  #: Lần ngược: xóa {a[i]}.
        else:
            j -= 1  #: Lần ngược: thêm {b[j]}.
    return f[-1][-1]  #: Tổng cộng {f[-1][-1]} bước.
## Ba lô
goi: ba_lo(do, suc)
nhap: do = [[1, 15], [3, 20], [4, 30]] :: Các món [nặng, giá trị]
nhap: suc = 5 :: Sức chứa
mau: Chỗ tham lam thua | do=[[1, 6], [2, 10], [3, 12]] | suc=5
mau: Món nào cũng quá nặng | do=[[9, 50]] | suc=5
kiem: 1 <= len(do) <= 5 and 1 <= suc <= 9 and all(k > 0 for k, _ in do) :: Tối đa 5 món, sức chứa từ 1 tới 9.
ve: bang f | o=(i, w) | tu=([(i - 1, w)] + ([(i - 1, w - do[i-1][0])] if w >= do[i-1][0] else [])) if i else [] | hang=["∅"] + [f"{k}kg" for k, _ in do] | cot=range(suc + 1) | ten=f(i, w): giá trị lớn nhất khi dùng i món đầu và ba lô chứa w
bien: i, w
---
def ba_lo(do, suc):
    i = w = 0
    f = [[0] * (suc + 1) for _ in range(len(do) + 1)]  #: Không có món nào thì giá trị bằng 0.
    for i, (nang, gia) in enumerate(do, 1):
        for w in range(1, suc + 1):
            f[i][w] = f[i - 1][w]
            if nang <= w:
                f[i][w] = max(f[i][w], gia + f[i - 1][w - nang])  #: Sức chứa {w}: bỏ món {nang} kg thì được {f[i-1][w]}, lấy thì {gia} + {f[i-1][w-nang]} = {gia + f[i-1][w-nang]}. Chọn {f[i][w]}.
    return f[-1][-1]  #: Giá trị lớn nhất là {f[-1][-1]}.
:::

Bài ba lô hỏi về món cuối cùng: **lấy hay không lấy**. Để ý nó nhìn lên hàng **trên**, tức là các món trước đó, nên mỗi món chỉ lấy một lần.

# 5. Tự code: khoảng cách sửa
> Viết hàng đầu, cột đầu trước. Kiểm tra với chuỗi rỗng.

:::code khoang-cach-sua
:::

# 6. Trong AI: chấm điểm hệ thống nhận dạng giọng nói
> WER, tỷ lệ từ sai, chính là khoảng cách sửa tính theo từ.

:::chay wer.py
def khoang_cach(a, b):  #: Đúng thuật toán của bài, chỉ khác là `a` và `b` giờ là list các **từ**, không phải chuỗi ký tự.
    truoc = list(range(len(b) + 1))  #: Hàng đầu: biến chuỗi rỗng thành `j` từ thì thêm `j` lần.
    for i, x in enumerate(a, 1):  #: `enumerate(a, 1)` đếm từ 1.
        nay = [i]  #: Cột đầu: biến `i` từ thành rỗng thì xóa `i` lần.
        for j, y in enumerate(b, 1):
            nay.append(truoc[j - 1] if x == y else 1 + min(truoc[j - 1], truoc[j], nay[-1]))  #: Giống nhau thì chép ô chéo. Khác nhau thì 1 cộng số nhỏ nhất trong ba ô: chéo, trên, trái.
        truoc = nay  #: Hàng này thành hàng trên của lượt sau.
    return truoc[-1]

dung = "hôm nay trời mưa rất to".split()  #: Câu người nói thật.
may_nghe = "hôm nay trời mua to lắm".split()
k = khoang_cach(dung, may_nghe)
print(f"Sai {k} trên {len(dung)} từ, WER = {k / len(dung):.0%}")  #: `:.0%` nhân 100 và thêm dấu phần trăm. WER có thể vượt 100% nếu máy bịa thêm nhiều từ.
:::

Whisper và mọi model nhận dạng giọng nói đều được so bằng con số này. Ý "nhìn mọi cặp vị trí của hai chuỗi" cũng là bảng attention bạn sẽ gặp ở Phase 7.

# 7. Lỗi hay gặp
> Lỗi đầu tiên là lỗi của Python, không phải của DP.

:::hoi loi-1
In ra gì?
```
f = [[0] * 2] * 2
f[0][0] = 7
print(f)
```
- [ ] [[7, 0], [0, 0]] :: Đó là kết quả của `[[0] * 2 for _ in range(2)]`.
- [x] [[7, 0], [7, 0]] :: Hai hàng là **cùng một** list. Bảng DP tạo kiểu này thì sửa một ô là hỏng cả cột.
- [ ] [[7, 7], [7, 7]] :: Chỉ có hàng bị dùng chung, các ô trong hàng vẫn riêng.
:::

:::hoi loi-2
Ba lô dùng một mảng, duyệt sức chứa từ nhỏ tới lớn. Chỉ có **một** món nặng 1, giá 10. In ra gì?
```
f = [0] * 4
for nang, gia in [(1, 10)]:
    for w in range(nang, 4):
        f[w] = max(f[w], gia + f[w - nang])
print(f[3])
```
- [ ] 10 :: Đúng ra phải vậy, vì chỉ có một món.
- [x] 30 :: `f[w - nang]` vừa được cập nhật ở chính lượt này, nên món đó bị lấy ba lần. Duyệt w từ lớn về nhỏ thì đúng.
- [ ] 0 :: Món đó vừa sức chứa.
:::

# 8. Bài tập
> Vẽ bảng 3 × 3 ra giấy trước.

:::baitap duong-tren-luoi day-con-chung chia-deu-hai-ben
:::

# 9. Kiểm tra
> Tập trung vào ý nghĩa của một ô.

:::giaithich giai-thich
Trong bảng khoảng cách sửa, ba ô bên cạnh ô (i, j) ứng với ba thao tác nào?
- Ô chéo: hai chữ cuối giống nhau thì giữ, khác nhau thì đổi chữ này thành chữ kia.
- Ô trên: xóa chữ cuối của chuỗi thứ nhất.
- Ô trái: thêm chữ cuối của chuỗi thứ hai.
- Lấy cách rẻ nhất, vì cả ba đều dẫn tới một bài nhỏ hơn đã biết đáp án.
:::

:::hoi kt-1 tay
So hai chuỗi dài 10 000 ký tự bằng bảng đầy đủ cần bao nhiêu ô?
- [ ] 20 000 :: Đó là khi chỉ giữ hai hàng.
- [x] 100 triệu :: 10 000 × 10 000. Với Python mỗi ô vài chục byte thì tốn hàng GB. Đây là lúc nên chỉ giữ hai hàng.
- [ ] 10 000 :: Mỗi cặp vị trí là một ô.
:::
