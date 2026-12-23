---
title: Binary Search
phase: 3
order: 5
minutes: 70
summary: Tìm một số trong một tỷ số chỉ bằng 30 lần so sánh, và vì sao thiếu một dấu bằng là hỏng.
pattern: chia đôi, binary search
needs: [vong-lap, ham-scope]
mainTask: binary-search
lab:
  id: binary-search
  title: Binary Search
  text: Nhập dãy của bạn, đoán nửa nào bị bỏ, lùi lại từng bước.
videos:
  - id: s4DPM8ct1pI
    title: Binary Search - Leetcode 704 - Python
    channel: NeetCode
    start: 58
    range: Trước khi nộp bài, chỉ xem 0:58 đến 5:10. Từ 5:10 là lời giải
    why: Giải thích bằng hình vẽ tay, ngắn, đúng dạng bài phỏng vấn.
    ask: Khi nào thì dời con trỏ trái, khi nào dời con trỏ phải?
books:
  - title: Grokking Algorithms, bản 2
    author: Aditya Bhargava
    part: Chương 1, phần Binary search và Big O notation
    why: Nhiều hình, dễ đọc, code Python. Sách không đi sâu vào lỗi ở mép dãy, phần đó làm ở bước 7.
    url: https://www.manning.com/books/grokking-algorithms-second-edition
sources:
  - title: Tài liệu module bisect
    url: https://docs.python.org/3/library/bisect.html
    note: Binary Search có sẵn trong Python, dùng để đối chiếu bài Vị trí chèn
    checked: "2026-12-22"
  - title: numpy.searchsorted
    url: https://numpy.org/doc/stable/reference/generated/numpy.searchsorted.html
    note: Hàm tìm vị trí chèn của NumPy, dùng binary search
    checked: "2026-12-22"
  - title: BatchSizeFinder của Lightning
    url: https://lightning.ai/docs/pytorch/latest/api/lightning.pytorch.callbacks.BatchSizeFinder.html
    note: Chế độ binsearch tìm batch size lớn nhất
    checked: "2026-12-22"
  - title: git bisect
    url: https://git-scm.com/docs/git-bisect
    note: Tìm commit gây lỗi bằng binary search
    checked: "2026-12-22"
---

# 1. Đoán số từ 1 đến 100
> Trả lời theo trực giác trước. Sai thì nhớ lâu hơn.

:::hoi doan
Tôi nghĩ một số từ 1 đến 100. Mỗi lần bạn đoán, tôi chỉ nói cao quá, thấp quá hay đúng. Cần nhiều nhất mấy lần để chắc chắn trúng?
- [ ] 100 lần :: Đó là khi bạn đoán lần lượt 1, 2, 3 và bỏ phí câu trả lời cao hay thấp. Mỗi câu trả lời loại được nhiều số hơn thế.
- [ ] 50 lần :: Đoán 50 trước là ý hay: loại ngay một nửa. Nhưng lần sau bạn lại làm y như vậy với nửa còn lại.
- [ ] 10 lần :: Đủ, nhưng chưa phải ít nhất. Thử đếm: 100, 50, 25, 12, 6, 3, 1.
- [x] 7 lần :: Luôn đoán số ở giữa thì số khả năng còn lại là 100, 50, 25, 12, 6, 3, 1. Sau 6 lần chỉ còn một số, lần thứ 7 chắc chắn trúng.
:::

## Nhắc lại bài trước

:::hoi nhac-lai
Lỗi nào bị Python phát hiện trước khi dòng đầu tiên chạy?
- [ ] Cộng số với string :: Lúc dịch, Python chưa biết hai bên là kiểu gì. Lỗi này chỉ lộ ra khi máy ảo chạy tới lệnh cộng.
- [x] Thiếu dấu đóng ngoặc :: Cả file phải dịch được ra bytecode thì mới bắt đầu chạy. Sai cú pháp thì không dịch được.
- [ ] Dùng một tên chưa gán :: Lúc dịch, tên đó chỉ thành lệnh `LOAD_NAME`. Tới khi chạy lệnh này Python mới biết là không có.
:::

# 2. Bạn đã làm việc này với cuốn từ điển
> Tra chữ "neural" trong từ điển giấy, không ai lật từ trang đầu.

Bạn mở khoảng giữa cuốn, thấy chữ L. Chữ N đứng sau L, nên cả nửa đầu cuốn từ điển không cần nhìn tới nữa. Mở tiếp giữa nửa sau, và cứ thế.

Cách này dựa vào hai điều. Thiếu một trong hai là hỏng:

- **Từ điển đã xếp theo thứ tự.** Nhờ vậy, nhìn một trang là biết chắc cả một phía không chứa từ cần tìm.
- **Mở ngay được trang bất kỳ.** Nếu là cuộn giấy phải trải từ đầu thì nhảy tới giữa cũng tốn công như đọc lần lượt.

:::khung GuessGame
:::

# 3. Tìm từng ô thì dữ liệu lớn là chịu
> Trước Binary Search, cách tự nhiên nhất là duyệt từ đầu đến cuối.

Với một mảng lộn xộn, duyệt lần lượt là cách duy nhất chắc chắn đúng: số cần tìm có thể nằm ở ô cuối cùng. Dãy có n số thì nhiều nhất phải so sánh n lần.

Khi dãy đã tăng dần, duyệt lần lượt bỏ phí thông tin. Mỗi lần so sánh, nó chỉ loại được **một** ô, trong khi có thể loại được **một nửa**.

| Số phần tử | Duyệt lần lượt, nhiều nhất | Binary Search, nhiều nhất |
|---:|---:|---:|
| 1 000 | 1 000 | 10 |
| 1 000 000 | 1 000 000 | 20 |
| 1 000 000 000 | 1 000 000 000 | 30 |

**Cái giá phải trả** là dãy phải được sắp xếp trước. Sắp xếp tốn công hơn duyệt một lượt. Vì vậy Binary Search chỉ có lợi khi dữ liệu đã có sẵn thứ tự, hoặc bạn sắp một lần rồi tìm rất nhiều lần.

:::hoi vi-sao
Bạn có một file log chưa sắp xếp, và chỉ cần tìm đúng một mã lỗi, đúng một lần. Nên làm gì?
- [x] Duyệt lần lượt :: Duyệt một lượt là xong. Sắp xếp trước còn tốn công hơn chính việc tìm.
- [ ] Sắp xếp rồi Binary Search :: Sắp xếp tốn khoảng n log n phép so sánh, nhiều hơn n phép của một lần duyệt. Chỉ đáng nếu bạn còn tìm nhiều lần nữa.
- [ ] Binary Search luôn :: Dãy lộn xộn thì nhìn ô giữa không biết bỏ nửa nào. Kết quả có thể sai mà không báo lỗi.
:::

# 4. Mỗi lần so sánh, bỏ được một nửa
> Dãy phải tăng dần. Nhờ vậy, chỉ cần nhìn ô ở giữa là biết chắc nửa nào không thể chứa số cần tìm.

:::khung BinarySearchLab
:::

## Thử theo thứ tự này

1. **Mặc định**, để bật Đoán trước khi chạy. Đoán đúng hết một lượt.
2. **Xấu nhất.** Đếm số lần so sánh, đối chiếu với số hàng trong phần Vùng còn phải tìm.
3. **Trùng nhau.** Nó dừng ở ô nào? Có phải số 4 đầu tiên không?
4. Tự nhập một dãy lộn xộn, xem trang làm gì với nó.

## Vì sao là O(log n)

Lúc đầu còn n ô. Sau mỗi lần so sánh, số ô còn lại không quá một nửa. Sau k lần, còn nhiều nhất n chia cho 2 nhân với chính nó k lần, tức n / 2<sup>k</sup>.

Khi con số này nhỏ hơn 1 thì hết ô để tìm. Muốn vậy, 2<sup>k</sup> phải vượt qua n. Số k đó chính là **log₂ n**: phải nhân đôi bao nhiêu lần thì từ 1 lên tới n. Với một tỷ, nhân đôi 30 lần là đủ.

Bộ nhớ thì chỉ cần ba biến `lo`, `hi`, `mid`, dãy dài bao nhiêu cũng vậy. Đó là O(1).

## Ba chi tiết quyết định đúng sai

Binary Search có tiếng là dễ hiểu mà khó viết đúng. Trước khi sang bước 5, hãy chắc bạn trả lời được ba câu này:

**1. Vùng tìm gồm những ô nào?** Chọn một quy ước và giữ nguyên suốt bài. Ở đây `lo` và `hi` **đều thuộc** vùng tìm. Vậy ban đầu `hi` phải là ô cuối cùng, không phải độ dài.

**2. Khi nào thì hết?** Vùng gồm cả hai đầu, nên `lo = hi` nghĩa là vẫn còn **một** ô chưa xem. Chỉ hết khi `lo` vượt qua `hi`.

**3. Thu hẹp thế nào cho chắc chắn nhỏ đi?** Ô `mid` vừa xem xong và không phải đáp án, nên phải bị loại. Nếu giữ nó lại thì có lúc vùng tìm không nhỏ đi nữa, và vòng lặp chạy mãi.

Kiểm tra bằng tay với dãy **hai** phần tử trước tiên. Hầu hết bug của Binary Search lộ ra ngay ở đó.

**Bất biến** (*invariant*) của vòng lặp: *nếu số cần tìm có trong dãy thì nó nằm giữa `lo` và `hi`*. Câu này đúng lúc đầu, đúng sau mỗi lượt. Tới khi vùng rỗng thì suy ra ngay: không có trong dãy. Đó là cách chứng minh thuật toán đúng, và cũng là cách viết ra nó mà không cần học thuộc.

# 5. Giờ tự viết lại, không nhìn minh họa
> Bài chấm có dãy rỗng, một phần tử, số trùng nhau và một triệu số.

<details>
<summary>Chưa học Python mà đã biết C++? Mở bảng cú pháp</summary>

| C++ | Python |
|---|---|
| `int f(int x) { return x; }` | `def f(x):` rồi xuống dòng, thụt vào 4 dấu cách, `return x` |
| `while (i < 3) { i++; }` | `while i < 3:` rồi xuống dòng, thụt vào, `i = i + 1` |
| `if` … `else if` … `else` | `if` … `elif` … `else`, mỗi dòng kết thúc bằng dấu `:` |
| `v.size()` | `len(v)` |
| `7 / 2` ra 3 | `7 // 2` ra 3, còn `7 / 2` ra 3.5 |
| `v[0]` | `v[0]` |

</details>

:::code binary-search
:::

# 6. LLM chọn token tiếp theo cũng cần tìm kiểu này
> Model trả về xác suất cho từng token. Muốn bốc ngẫu nhiên theo xác suất đó thì làm thế nào?

Một cách làm: cộng dồn các xác suất, lấy một số ngẫu nhiên từ 0 đến 1, rồi xem nó rơi vào khoảng của token nào. Xác suất không âm nên dãy cộng dồn không bao giờ giảm. Có thứ tự rồi thì tìm khoảng bằng Binary Search.

:::chay chon_token.py
import random  #: Để bốc ngẫu nhiên.
from bisect import bisect_right  #: Trả về vị trí để chèn một số vào dãy đã xếp mà vẫn giữ thứ tự.

tokens = ["học", "chơi", "ngủ", "code"]  #: Bốn token ứng với bốn xác suất. Tổng phải bằng 1.
xac_suat = [0.5, 0.2, 0.2, 0.1]

cong_don = []  #: Sẽ thành `[0.5, 0.7, 0.9, 1.0]`.
tong = 0
for p in xac_suat:  #: Mỗi mốc là tổng của mọi xác suất tới đó.
    tong = tong + p
    cong_don.append(tong)
print("Cộng dồn:", [round(c, 2) for c in cong_don])

random.seed(1)  #: Cố định để lần nào chạy cũng ra cùng kết quả.
dem = {t: 0 for t in tokens}  #: Bảng đếm, token nào cũng bắt đầu từ 0.
for _ in range(10_000):
    r = random.random()  #: Số từ 0 tới gần 1, mọi chỗ đều dễ rơi vào như nhau.
    i = bisect_right(cong_don, r)  #: `r = 0.6` nằm giữa 0.5 và 0.7 nên ra vị trí 1, tức "chơi". Khoảng rộng hơn thì dễ rơi vào hơn, đúng bằng xác suất.
    i = min(i, len(tokens) - 1)  #: Cộng số thực bị lệch nên mốc cuối có thể là 0.9999. Dòng này đề phòng `r` rơi ra ngoài.
    dem[tokens[i]] += 1
print("Bốc 10 000 lần:", dem)  #: Tỉ lệ gần đúng 50, 20, 20, 10 phần trăm.
:::

Đổi `xac_suat` rồi chạy lại, xem số lần bốc có bám theo không. Từ điển của một LLM có hàng chục nghìn token trở lên, nên tìm bằng 17 lần so sánh hay bằng cả trăm nghìn lần là khác nhau nhiều.

## Hai chỗ khác bạn sẽ gặp

**Tìm batch size lớn nhất vừa bộ nhớ GPU.** Batch size nào vừa thì mọi số nhỏ hơn cũng vừa. Kết quả thử là một dãy vừa, vừa, vừa, rồi tràn, tràn. Lightning có sẵn [BatchSizeFinder](https://lightning.ai/docs/pytorch/latest/api/lightning.pytorch.callbacks.BatchSizeFinder.html): ở chế độ `binsearch`, nó nhân đôi batch cho tới khi tràn bộ nhớ rồi mới chia đôi. Bài khó ở bước 8 cho bạn tự viết cái này.

**Tìm commit làm hỏng model.** Điểm đánh giá tuần trước tốt, hôm nay tụt, ở giữa có 200 commit. [git bisect](https://git-scm.com/docs/git-bisect) chọn commit ở giữa cho bạn chạy thử, rồi bỏ một nửa. Khoảng 8 lần thử là ra.

Cả ba chỗ đều không có sẵn một mảng số tăng dần nằm đó. Việc của bạn là nhận ra **có một thứ tự**: từ một điểm nào đó trở đi, câu trả lời đổi từ đúng sang sai và không đổi lại.

# 7. Sai một dấu là hỏng
> Binary Search ngắn nhưng rất dễ viết sai. Với mỗi dòng lỗi dưới đây, tìm dữ liệu làm nó lộ ra.

:::hoi loi-1 after=binary-search
Điều kiện lặp viết là `while lo < hi`, còn lại đều đúng. Dữ liệu nào làm hàm trả về sai?
- [x] `[7]`, tìm 7 :: Chỉ có một ô nên `lo` bằng `hi` ngay từ đầu. Vòng lặp không chạy lần nào, hàm trả về -1 dù số 7 nằm ngay đó.
- [ ] `[]`, tìm 7 :: Dãy rỗng thì trả về -1 là đúng, lỗi này không lộ ra.
- [ ] `[1, 7, 9]`, tìm 7 :: Ô giữa trúng ngay lần đầu nên vẫn đúng. Đây là lý do test một ví dụ thì chưa đủ.
:::

:::hoi loi-2 after=binary-search
Khi bỏ nửa trái, bạn viết `lo = mid` thay vì `lo = mid + 1`. Chạy với `[3, 8]`, tìm 8 thì sao?
- [ ] Trả về 1, vẫn đúng :: Thử chạy tay: `lo = 0`, `hi = 1`, `mid = 0`. Ô 0 chứa 3, nhỏ hơn 8, nên `lo = mid`, tức vẫn là 0.
- [ ] Trả về -1 :: Hàm chỉ trả về -1 khi vòng lặp dừng. Ở đây nó không dừng.
- [x] Chạy mãi không dừng :: `mid` cứ bằng 0, `lo` cứ bằng 0, vùng tìm không nhỏ đi. Quy tắc kiểm tra: sau mỗi vòng, vùng tìm phải nhỏ đi ít nhất một ô.
:::

:::hoi loi-3 after=binary-search
Bạn đưa vào dãy `[9, 2, 7, 1]`, chưa sắp xếp, và tìm 9. Chuyện gì xảy ra?
- [ ] Python báo lỗi vì dãy chưa sắp xếp :: Python không biết hàm của bạn cần dãy tăng dần. Không ai kiểm tra giúp bạn cả.
- [x] Trả về -1, không báo lỗi gì :: Ô giữa là 2, nhỏ hơn 9, nên nửa trái bị bỏ, và số 9 nằm đúng ở đó. Kết quả sai trong im lặng là loại bug khó tìm nhất.
- [ ] Vẫn tìm ra, chỉ chậm hơn :: Phần đã bỏ thì không bao giờ được xem lại.
:::

## Một lỗi có trong C++ mà Python không có

Trong C++, `(lo + hi) / 2` với kiểu `int` có thể tràn số khi dãy rất dài, vì `lo + hi` vượt quá giới hạn của `int`. Người ta viết `lo + (hi - lo) / 2` để tránh. Số nguyên trong Python không bị giới hạn như vậy nên viết thẳng được. Nhưng nhớ dùng `//`: viết `/` thì ra số thực, và Python báo `TypeError: list indices must be integers or slices, not float`.

# 8. Cùng một ý, ba hình dạng khác nhau
> Đừng chép lại code bước 5 rồi sửa. Tự hỏi trước, bài này đang tìm điểm nào?

:::baitap vi-tri-chen dem-so-lan batch-lon-nhat
:::

Xong cả ba thì nộp bài [704. Binary Search](https://leetcode.com/problems/binary-search/) trên LeetCode, viết lại từ đầu, không mở code cũ.

# 9. Thuyết phục một người chưa tin
> Không mở lại các bước trước. Viết như đang trả lời phỏng vấn.

:::giaithich giai-thich
Có người hỏi: bỏ đi một nửa mà không xem, sao dám chắc không bỏ sót? Và vì sao một tỷ số chỉ cần 30 lần so sánh?
- Dãy tăng dần, nên ô giữa nhỏ hơn số cần tìm thì mọi ô bên trái nó cũng nhỏ hơn.
- Vì vậy, nếu số đó có trong dãy thì nó luôn nằm trong vùng còn lại. Điều này đúng sau mỗi vòng lặp.
- Mỗi lần so sánh, vùng còn lại không quá một nửa vùng cũ, và luôn nhỏ đi ít nhất một ô nên chắc chắn dừng.
- Nhân đôi 1 khoảng 30 lần thì vượt một tỷ, nên chia đôi một tỷ khoảng 30 lần thì hết. Đó là log₂ n.
- Nêu được điều kiện: dãy phải có thứ tự và đọc được ngay ô bất kỳ.
:::

:::hoi kt-1
Dãy dài gấp đôi, từ 1 000 000 lên 2 000 000 số. Số lần so sánh nhiều nhất tăng thêm bao nhiêu?
- [ ] Gấp đôi :: Đó là duyệt lần lượt. Ở đây, lần so sánh đầu tiên đã bỏ đi một triệu số.
- [x] Thêm 1 lần :: Một lần so sánh là quay về đúng bài toán một triệu số lúc nãy.
- [ ] Thêm 20 lần :: 20 là tổng số lần cho một triệu số. Phần thêm vào chỉ là một lần chia đôi.
:::

:::hoi kt-2
Một linked list đã sắp xếp. Dùng Binary Search trên nó có nhanh hơn duyệt lần lượt không?
- [ ] Có, vì dãy đã có thứ tự :: Mới đủ một trong hai điều kiện. Muốn tới node ở giữa thì phải làm gì?
- [x] Không, vì tới được node giữa đã phải đi qua cả nửa dãy :: Số lần so sánh vẫn ít, nhưng việc đi tới node giữa tốn O(n). Mảng thì đọc `a[mid]` ngay lập tức.
- [ ] Không, vì linked list không so sánh được :: So sánh giá trị trong node thì vẫn bình thường. Vấn đề là đường đi tới node đó.
:::

# 10. Đọc và xem thêm
> Một video ngắn và một chương sách. Xem phần lời giải trong video sau khi đã nộp bài.
