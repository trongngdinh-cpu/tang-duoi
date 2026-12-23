---
title: Sliding Window
phase: 3
order: 4
summary: Đoạn liền nhau dài nhất, ngắn nhất, nhiều nhất. Mở rộng một đầu, thu hẹp đầu kia, không tính lại từ đầu.
pattern: cửa sổ trượt, giữ trạng thái khi dời
needs: [two-pointers, hash-table]
mainTask: chuoi-khong-lap
lab:
  id: sliding-window
  title: Sliding Window
  text: Xem cửa sổ nở ra rồi co lại trên chuỗi của bạn.
videos:
  - "wiGpQwVHdE0 | Longest Substring Without Repeating Characters - Leetcode 3 - Python | NeetCode | Chỉ xem sau khi nộp bài chính | Đúng bài chính, dùng set thay cho dict. | Khi gặp chữ trùng, vì sao phải bỏ dần từ bên trái?"
sources:
  - "Longest Substring Without Repeating Characters | https://leetcode.com/problems/longest-substring-without-repeating-characters/ | Bài gốc của bài tự code"
---

# 1. Dời cửa sổ một bước
> Tổng 1 000 số liền nhau, bạn vừa tính xong. Giờ dời sang phải một ô.

:::hoi doan-1 tay
Cần bao nhiêu phép cộng trừ để có tổng của cửa sổ mới?
- [ ] 999 phép :: Đó là cộng lại từ đầu, dù 999 số vẫn y nguyên.
- [x] 2 phép :: Cộng số mới vào, trừ số vừa ra khỏi cửa sổ. 999 số ở giữa không cần đụng tới.
- [ ] 1 phép :: Thiếu bước bỏ số cũ ra thì cửa sổ dài thêm chứ không trượt.
:::

:::hoi nhac-1 tay
Nhắc bài Two Pointers. Điều kiện nào cho phép bỏ hẳn một phần tử mà không sợ mất đáp án?
- [x] Chứng minh được mọi cặp có phần tử đó đều sai :: Bài này cũng dùng lập luận y như vậy cho đầu trái của cửa sổ.
- [ ] Phần tử đó nhỏ nhất dãy :: Nhỏ nhất chưa chắc đã vô dụng.
- [ ] Đã so nó với một phần tử khác :: Một lần so chưa đủ, trừ khi lần so đó loại được cả loạt.
:::

# 2. Khung nhìn qua cửa sổ tàu
> Tàu chạy, cảnh bên phải hiện vào, cảnh bên trái trôi ra.

Bạn đếm số cột điện đang thấy. Không ai đếm lại từ đầu mỗi giây. Có cột mới hiện ra thì cộng một, có cột khuất đi thì trừ một.

Sliding window giống hệt vậy: giữ một **trạng thái** (tổng, bảng đếm, số chữ khác nhau) và chỉ sửa phần thay đổi ở hai mép.

# 3. Hai loại cửa sổ
> Phân biệt được hai loại này là làm được đa số bài.

**Kích thước cố định:** "tổng lớn nhất của k số liền nhau". Mỗi bước thêm một, bỏ một.

**Kích thước thay đổi:** "đoạn dài nhất mà không có chữ trùng". Đầu phải luôn tiến. Khi cửa sổ vi phạm điều kiện, đầu trái tiến tới khi hợp lệ trở lại.

Điều kiện để dùng được loại thứ hai: **cửa sổ đã vi phạm thì có dài thêm vẫn vi phạm**. Đoạn có chữ trùng, thêm chữ vào vẫn trùng. Tổng các số dương đã vượt quá, thêm số dương vào vẫn vượt.

:::hoi vi-sao tay
Tìm đoạn dài nhất có tổng không quá 10, trong dãy có cả **số âm**. Cửa sổ thay đổi kích thước có dùng được không?
- [ ] Được, số âm cũng là số, chỉ cần cộng vào khi mở rộng và trừ ra khi thu hẹp :: Tổng tính đúng, nhưng quyết định thu hẹp có thể sai.
- [x] Không, vì tổng đã vượt 10 vẫn có thể giảm xuống khi gặp số âm :: Bỏ đầu trái quá sớm có thể bỏ mất đáp án. Dạng này phải dùng tổng tích lũy.
- [ ] Không, vì số âm không cộng được :: Cộng được, chỉ là lập luận không còn đúng.
:::

## Làm thử bằng tay

Tìm đoạn dài nhất không có chữ trùng trong `abcab`:

| Thêm | Cửa sổ khi vừa thêm | Trùng? | Co lại thành | Dài nhất |
|---|---|---|---|---|
| a | `a` | Không | | 1 |
| b | `ab` | Không | | 2 |
| c | `abc` | Không | | 3 |
| a | `abca` | Có | `bca` | 3 |
| b | `bcab` | Có | `cab` | 3 |

Để ý: không bao giờ phải dời đầu trái **lùi lại**. Đoạn bắt đầu từ `a` thứ nhất đã hỏng thì dài thêm vẫn hỏng, nên bỏ nó mãi mãi.

Khuôn chung viết bằng lời, dùng được cho hầu hết bài loại này:

1. Đầu phải nuốt thêm một phần tử, cập nhật trạng thái.
2. **Trong khi** cửa sổ còn vi phạm: nhả phần tử ở đầu trái, cập nhật trạng thái, đầu trái tiến một bước.
3. Giờ cửa sổ hợp lệ: ghi nhận kết quả.

Ba câu phải trả lời trước khi viết: trạng thái là gì, thế nào là vi phạm, ghi nhận kết quả lúc nào.

# 4. Xem cửa sổ nở ra và co lại
> Ô mờ là phần nằm ngoài cửa sổ.

:::thuat khoa=chuoi-khong-lap
## Đoạn không có chữ trùng
goi: dai_nhat(s)
nhap: s = "abcbda" :: Chuỗi
mau: Toàn chữ giống nhau | s="aaaa"
mau: Không trùng chữ nào | s="abcdef"
mau: Trùng ở xa | s="abcdaef"
mau: Rỗng | s=""
kiem: len(s) <= 14 :: Tối đa 14 ký tự.
ve: day s | tro=trai,phai | sang=phai | vung=trai,phai | ten=Chuỗi
ve: hang sorted(trong) | ten=Các chữ đang ở trong cửa sổ
bien: trai, phai, tot
do: s = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+-"[:n] | 1,2,4,8,16,32,64
---
def dai_nhat(s):
    trong, trai, tot = set(), 0, 0  #= Cửa sổ rỗng, trai ở đầu  #: Cửa sổ rỗng, chuỗi dài {len(s)} ký tự.
    for phai in range(len(s)):  #= Mỗi lần nhận thêm một chữ bên phải
        while s[phai] in trong:  #= Chữ đó đang trùng thì  #: Nhận chữ "{s[phai]}". || Nó đang có trong cửa sổ, phải thu hẹp. || Chưa có trong cửa sổ.
            trong.remove(s[trai])  #= bỏ dần từ bên trái  #+ lần dời
            trai += 1  #: Bỏ "{s[trai - 1]}" ở đầu trái. Cửa sổ bắt đầu từ ô {trai}.
        trong.add(s[phai])  #= Hết trùng: cho chữ mới vào  #+ lần dời
        tot = max(tot, phai - trai + 1)  #= Ghi lại độ dài lớn nhất  #? Độ dài lớn nhất giờ là mấy? | {max(tot, phai - trai + 1)} | {max(tot, phai - trai + 1) + 1} | {phai - trai + 1 if phai - trai + 1 < tot else phai + 2}  #: Cửa sổ "{s[trai:phai+1]}" dài {phai - trai + 1}. Dài nhất tới giờ: {tot}.
    return tot
## Tổng lớn nhất của k số
goi: lon_nhat(ds, k)
nhap: ds = [2, 1, 5, 1, 3, 2] :: Dãy số
nhap: k = 3 :: Độ dài cửa sổ
mau: Cả dãy | k=6
mau: Có số âm | ds=[-2, -1, -5, -3] | k=2
kiem: 1 <= k <= len(ds) <= 14 :: k phải từ 1 tới độ dài dãy, dãy tối đa 14 số.
ve: day ds | vung=i-k+1,i | sang=i | ten=Dãy
bien: tong, tot
---
def lon_nhat(ds, k):
    i = k - 1
    tong = tot = sum(ds[:k])  #: Cửa sổ đầu tiên: {ds[:k]}, tổng {tong}.
    for i in range(k, len(ds)):
        tong += ds[i] - ds[i - k]  #: Thêm {ds[i]}, bỏ {ds[i - k]}. Tổng thành {tong}.
        tot = max(tot, tong)  #: Lớn nhất tới giờ: {tot}.
    return tot
:::

Vòng `while` nằm trong vòng `for`, nhưng đây **không** phải O(n²). Đầu trái chỉ tiến, cả đời nó đi tối đa n bước. Đồ thị đếm thật ở trên cho thấy điều đó.

# 5. Tự code: đoạn không lặp chữ
> Viết xong hãy thử với chuỗi rỗng và "aa".

:::code chuoi-khong-lap
:::

# 6. Trong AI: cắt tài liệu và context có hạn
> LLM chỉ đọc được một số token nhất định, nên cũng phải nhìn qua cửa sổ.

:::chay cat_doan.py
def cat(tu, dai, chong):  #: `dai` là số từ mỗi đoạn, `chong` là số từ dùng chung giữa hai đoạn liền nhau.
    """Cắt văn bản thành các đoạn `dai` từ, đoạn sau chồng lên đoạn trước `chong` từ."""
    buoc = dai - chong  #: Mỗi lần cửa sổ trượt đi bao xa. Dài 6, chồng 2 thì trượt 4.
    return [" ".join(tu[i:i + dai]) for i in range(0, max(len(tu) - chong, 1), buoc)]  #: `range` nhảy theo `buoc`. Dừng ở `len(tu) - chong` để không sinh ra một đoạn cuối chỉ gồm phần chồng. `max(..., 1)` để văn bản rất ngắn vẫn ra một đoạn.

tu = "RAG cắt tài liệu thành từng đoạn rồi tìm đoạn liên quan nhất với câu hỏi".split()
for doan in cat(tu, 6, 2):  #: Nhìn hai từ cuối của đoạn trước và hai từ đầu của đoạn sau.
    print("-", doan)

lich_su = ["chào", "tôi tên An", "tôi học AI", "tôi tên gì?"]  #: Cửa sổ của một chatbot.
print("\nChỉ giữ 2 tin cuối:", lich_su[-2:])  #: `[-2:]` lấy hai phần tử cuối. Câu "tôi tên An" đã rơi ra ngoài, nên model không trả lời được câu cuối.
:::

Hai đoạn liền nhau chồng lên vài từ để một ý không bị cắt đôi. Còn chatbot chỉ giữ các tin gần nhất thì quên mất tên bạn: cửa sổ đã trượt qua. Phase 9 sẽ giải quyết chuyện này bằng bộ nhớ dài hạn.

# 7. Lỗi hay gặp
> Độ dài và thời điểm ghi kết quả.

:::hoi loi-1 tay
Cửa sổ gồm các ô từ `trai` tới `phai`, tính cả hai đầu. Độ dài là bao nhiêu?
- [ ] `phai - trai` :: Thử trai = phai = 3: cửa sổ có một ô mà công thức cho 0.
- [x] `phai - trai + 1` :: Đếm cả hai đầu thì phải cộng 1.
- [ ] `phai - trai - 1` :: Đó là số ô nằm giữa, không tính hai đầu.
:::

:::hoi loi-2
Hàm tìm đoạn **ngắn nhất** có tổng ít nhất k. In ra gì?
```
def ngan_nhat(ds, k):
    trai = tong = 0
    tot = len(ds) + 1
    for phai, x in enumerate(ds):
        tong += x
        if tong >= k:
            tot = min(tot, phai - trai + 1)
            tong -= ds[trai]
            trai += 1
    return tot

print(ngan_nhat([1, 1, 1, 7], 7))
```
- [ ] 1 :: Đúng ra phải là 1, vì chỉ riêng số 7 là đủ.
- [x] 4 :: Dùng `if` nên chỉ bỏ được một số rồi hết dãy. Đổi thành `while` thì cửa sổ co tiếp tới khi chỉ còn số 7.
- [ ] 3 :: Cửa sổ chỉ co đúng một lần, và lần ghi kết quả xảy ra trước khi co.
:::

# 8. Bài tập
> Với mỗi bài, viết ra: trạng thái là gì, và khi nào cửa sổ vi phạm.

:::baitap lai-lon-nhat thay-k-chu cua-so-nho-nhat
:::

# 9. Kiểm tra
> Nhắm mắt hình dung hai đầu cửa sổ khi trả lời.

:::giaithich giai-thich
Vì sao bài đoạn không lặp chữ là O(n), dù có vòng `while` nằm trong vòng `for`?
- `phai` đi từ đầu tới cuối đúng một lượt, tổng cộng n bước.
- `trai` chỉ tiến chứ không lùi, nên tổng số bước của nó cũng không quá n.
- Cộng lại tối đa 2n bước, và mỗi bước tốn O(1) nhờ set.
:::

:::hoi kt-1 tay
Bài nào **không** hợp với cửa sổ trượt?
- [ ] Tổng lớn nhất của 7 ngày liên tiếp :: Đúng dạng cửa sổ cố định.
- [ ] Đoạn dài nhất có không quá 2 loại quả :: Đúng dạng cửa sổ thay đổi. Quá 2 loại rồi thì dài thêm vẫn quá.
- [x] Nhóm số bất kỳ, không cần liền nhau, có tổng lớn nhất :: Cửa sổ chỉ nói về đoạn **liền nhau**. Các phần tử rời rạc là bài khác.
:::
