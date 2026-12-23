---
title: Cây tìm kiếm nhị phân
phase: 3
order: 14
summary: Nhỏ sang trái, lớn sang phải. Vừa tìm nhanh như Binary Search, vừa thêm nhanh như linked list.
pattern: giới hạn của cây con, duyệt giữa ra dãy tăng dần
needs: [cay, binary-search]
mainTask: bst-hop-le
lab:
  id: bst
  title: Cây tìm kiếm nhị phân
  text: Thêm từng số vào cây rồi tìm lại, xem thứ tự thêm làm cây cao hay thấp.
videos:
  - "s6ATEkipzow | Validate Binary Search Tree - Depth First Search - Leetcode 98 | NeetCode | Xem sau khi nộp bài chính | Chỉ ra đúng cái bẫy mà gần như ai cũng mắc. | Vì sao so một nút với hai con của nó là chưa đủ?"
sources:
  - "CREATE INDEX trong PostgreSQL | https://www.postgresql.org/docs/current/indexes-types.html | Index mặc định của database là B-tree, họ hàng nhiều nhánh của cây này"
---

# 1. Vừa tìm vừa thêm
> Bảng xếp hạng game: hàng triệu người, điểm đổi liên tục, lúc nào cũng cần biết ai đứng ngay trên bạn.

:::hoi doan-1 tay
Cấu trúc nào bạn đã học làm tốt cả hai việc: thêm nhanh, và tìm số lớn hơn gần nhất cũng nhanh?
- [ ] List đã xếp :: Tìm O(log n), nhưng thêm phải dời, O(n).
- [ ] Hash table :: Thêm O(1), nhưng không biết ai lớn hơn ai.
- [x] Chưa có cái nào :: Đó là chỗ của cây tìm kiếm nhị phân, viết tắt là BST.
:::

:::hoi nhac-1 tay
Nhắc bài Cây. Duyệt giữa đi theo thứ tự nào?
- [ ] Gốc, trái, phải :: Đó là duyệt trước.
- [x] Trái, gốc, phải :: Hôm nay bạn sẽ thấy vì sao thứ tự này đặc biệt.
- [ ] Trái, phải, gốc :: Đó là duyệt sau.
:::

# 2. Trò chơi đoán số, vẽ thành cây
> Gốc là lần đoán đầu tiên.

Trong bài Binary Search, mỗi lần đoán có hai câu trả lời: thấp hơn thì đi về nửa trái, cao hơn thì đi về nửa phải. Vẽ mọi khả năng ra giấy, bạn được một cái cây.

BST là cái cây đó, được cất hẳn trong bộ nhớ. Quy tắc duy nhất:

> Với **mỗi** nút: mọi số trong cây con trái đều nhỏ hơn nó, mọi số trong cây con phải đều lớn hơn nó.

Để ý chữ *mọi số trong cây con*, không phải chỉ *đứa con ngay dưới*. Bẫy nằm ở đó.

# 3. Được gì và mất gì
> Lại là câu chuyện chiều cao.

| | List đã xếp | Hash table | BST cân đối |
|---|---|---|---|
| Tìm | O(log n) | O(1) | O(log n) |
| Thêm, xóa | O(n) | O(1) | O(log n) |
| Số lớn hơn gần nhất | O(log n) | O(n) | O(log n) |
| Duyệt theo thứ tự | O(n) | O(n log n) | O(n) |

Tìm và thêm đều đi từ gốc xuống, tốn đúng bằng **chiều cao** của cây. Cây cân đối thì cao log n. Nhưng thêm 1, 2, 3, 4, 5 theo thứ tự thì mỗi số đều sang phải, cây thành một đường thẳng cao n tầng.

Vì vậy thực tế người ta dùng cây **tự cân bằng**, như red-black tree trong `std::map` của C++, hay B-tree trong database. Bạn không cần tự viết chúng, nhưng cần biết vì sao chúng tồn tại.

## Làm thử bằng tay

Thêm lần lượt 5, 2, 8, 6 vào cây rỗng:

```
5          5          5            5
          /          / \          / \
         2          2   8        2   8
                                    /
                                   6
```

Thêm 6: lớn hơn 5 nên sang phải. Gặp 8, nhỏ hơn nên sang trái. Chỗ đó trống, đặt xuống. Mỗi bước là một phép so, và mỗi phép so bỏ đi cả một nhánh.

**Tìm số nhỏ nhất:** cứ đi sang trái tới khi hết đường. **Lớn nhất:** cứ sang phải.

**Xóa** có ba trường hợp: lá thì bỏ luôn. Có một con thì cho con lên thay. Có **hai** con thì lấy số nhỏ nhất của nhánh phải lên thay, vì nó là số kế tiếp trong thứ tự tăng dần, đặt vào đó không phá quy tắc.

**Bẫy khi kiểm tra BST.** Cây này sai, dù nút nào cũng đúng với hai con trực tiếp của nó:

```
    5
   / \
  2   8
     /
    4      ← 4 < 8 thì đúng, nhưng nó nằm bên PHẢI của 5
```

So với con là chưa đủ. Mỗi nút phải nằm trong một **khoảng** do tất cả tổ tiên của nó quy định.

# 4. Thêm rồi tìm
> Bấm **Thêm theo thứ tự** để thấy cây lệch.

:::thuat
## Thêm và tìm
goi: chay(ds, x)
nhap: ds = [8, 3, 10, 1, 6, 14, 4] :: Các số thêm vào, theo thứ tự
nhap: x = 6 :: Số cần tìm
mau: Thêm theo thứ tự | ds=[1, 2, 3, 4, 5, 6] | x=6
mau: Không có | x=5
mau: Số nhỏ nhất | x=1
kiem: 1 <= len(ds) <= 12 :: Nhập từ 1 tới 12 số.
ve: cay goc | sang=nut | xong=moi | ten=Cây
bien: x, buoc
---
class Nut:
    def __init__(self, val):
        self.val, self.left, self.right = val, None, None

def them(goc, x):
    if goc is None:
        return Nut(x)
    nut = goc
    while True:
        if x < nut.val:  #+ so sánh
            if nut.left is None:
                nut.left = moi = Nut(x)  #: {x} nhỏ hơn {nut.val}, bên trái đang trống. Đặt vào đó.
                return goc
            nut = nut.left
        elif x > nut.val:
            if nut.right is None:
                nut.right = moi = Nut(x)  #: {x} lớn hơn {nut.val}, bên phải đang trống. Đặt vào đó.
                return goc
            nut = nut.right
        else:
            return goc

def tim(goc, x):
    nut, buoc = goc, 0
    while nut:
        buoc += 1
        if x == nut.val:
            return True  #: {nut.val} đúng là số cần tìm, sau {buoc} lần so sánh.
        if x < nut.val:  #?? Tìm {x}, đang ở {nut.val}. Đi hướng nào? | Trái | Phải  #: So {x} với {nut.val}. || Nhỏ hơn, bỏ cả nhánh phải. || Lớn hơn, bỏ cả nhánh trái.
            nut = nut.left
        else:
            nut = nut.right
    return False  #: Đi tới chỗ trống. Nếu {x} có trong cây thì nó phải ở đây, vậy là không có.

def chay(ds, x):
    goc = None
    for v in ds:
        goc = them(goc, v)
    return tim(goc, x)
:::

## Duyệt giữa ra dãy tăng dần

Mọi số nhỏ hơn gốc nằm bên trái, mọi số lớn hơn nằm bên phải. Đi hết bên trái, ghi gốc, rồi đi hết bên phải thì chắc chắn tăng dần. Đây là cách kiểm tra nhanh nhất xem một cây có phải BST không.

# 5. Tự code: cây này có hợp lệ không
> Cách nghĩ đầu tiên của đa số người là sai. Thử nghĩ xem vì sao trước khi viết.

:::code bst-hop-le
:::

# 6. Trong AI: tìm theo khoảng
> "Lấy mọi log có loss từ 0,1 tới 0,2."

:::chay khoang.py
import bisect

# Dãy đã xếp thay cho BST, vì ở đây chỉ đọc chứ không thêm
loss = [0.05, 0.09, 0.12, 0.13, 0.18, 0.25, 0.31, 0.40]  #: Các giá trị loss đã xếp tăng dần.
a = bisect.bisect_left(loss, 0.10)  #: Vị trí đầu tiên có giá trị từ 0.10 trở lên.
b = bisect.bisect_right(loss, 0.20)  #: Vị trí ngay **sau** giá trị cuối cùng không vượt quá 0.20.
print("Từ ô", a, "tới ô", b - 1, "→", loss[a:b])  #: Mọi thứ nằm giữa hai mốc là đáp án, vì dãy có thứ tự.

# Hash table thì phải xem hết
d = {f"run{i}": v for i, v in enumerate(loss)}  #: Cùng dữ liệu, cất trong hash table.
xem = 0
for v in d.values():  #: Không có thứ tự nên buộc phải xem từng mục.
    xem += 1
print("Hash table phải xem", xem, "mục, dãy đã xếp chỉ cần hai lần Binary Search")
:::

Câu hỏi theo khoảng là lý do database dùng B-tree làm index mặc định chứ không dùng hash. Metadata trong vector database, như lọc tài liệu theo ngày, cũng vậy.

# 7. Lỗi hay gặp
> Lỗi đầu tiên chính là cái bẫy của bài 5.

:::hoi loi-1
Hàm này so mỗi nút với hai con của nó. Cây dưới có nút 6 nằm **bên phải** gốc 10 (là con trái của 15). In ra gì?
```
class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def ok(n):
    if n is None:
        return True
    if n.left and n.left.val >= n.val:
        return False
    if n.right and n.right.val <= n.val:
        return False
    return ok(n.left) and ok(n.right)

print(ok(Nut(10, Nut(5), Nut(15, Nut(6), Nut(20)))))
```
- [x] True :: 6 nhỏ hơn 15 nên qua. Nhưng 6 nằm trong cây con phải của 10 mà lại nhỏ hơn 10, cây này sai. Phải mang theo giới hạn từ các nút phía trên.
- [ ] False :: Hàm không hề so 6 với 10.
- [ ] Báo AttributeError :: Các chỗ trống đều đã được kiểm tra.
:::

:::hoi loi-2 tay
Đọc 100 000 dòng đã xếp sẵn từ file rồi thêm lần lượt vào một BST tự viết. Chuyện gì xảy ra?
- [ ] Nhanh, vì dữ liệu đã xếp :: Đã xếp chính là trường hợp xấu nhất.
- [x] Khoảng 5 tỷ bước, cây thành một đường thẳng :: Số thứ k phải đi qua k − 1 nút. Xáo trộn dữ liệu trước, hoặc dùng cây tự cân bằng.
- [ ] Bình thường, 100 000 × 17 bước :: Đó là khi cây cân đối.
:::

# 8. Bài tập
> Tận dụng quy tắc trái nhỏ, phải lớn để khỏi đi hết cây.

:::baitap them-bst nho-thu-k to-tien-gan-nhat
:::

# 9. Kiểm tra
> Nói lại cái bẫy bằng lời của bạn.

:::giaithich giai-thich
Vì sao kiểm tra từng nút với hai con của nó là chưa đủ để biết cây có phải BST không?
- Quy tắc nói về mọi số trong cây con, không chỉ đứa con ngay dưới.
- Một nút ở sâu bên dưới có thể đúng với cha của nó nhưng sai với ông của nó.
- Cách đúng: mang theo khoảng cho phép khi đi xuống, hoặc duyệt giữa rồi xem dãy có tăng dần không.
:::

:::hoi kt-1 tay
Thứ tự thêm nào cho cây thấp nhất với các số 1 tới 7?
- [ ] 1, 2, 3, 4, 5, 6, 7 :: Ra một đường thẳng cao 7 tầng.
- [x] 4, 2, 6, 1, 3, 5, 7 :: Luôn thêm số ở giữa trước, cây cao 3 tầng.
- [ ] 7, 1, 6, 2, 5, 3, 4 :: Vẽ thử sẽ thấy nó cũng cao 7 tầng, chỉ là đi zic zac.
:::
