---
title: Linked List
phase: 3
order: 9
summary: Các nút nằm rải rác, mỗi nút chỉ biết nút sau nó. Đảo chiều chỉ bằng ba con trỏ.
pattern: con trỏ trước và sau, con trỏ nhanh chậm
needs: [class-object, two-pointers]
mainTask: dao-danh-sach
lab:
  id: linked-list
  title: Linked List
  text: Đảo chiều từng mũi tên, và tìm nút giữa bằng con trỏ nhanh chậm.
videos:
  - "G0_I-ZF0S38 | Reverse Linked List - Iterative AND Recursive - Leetcode 206 - Python | NeetCode | Xem sau khi nộp bài chính | Vẽ đúng thứ tự ba phép gán khi đảo. | Vì sao phải nhớ nút sau trước khi đổi mũi tên?"
sources:
  - "functools.lru_cache | https://docs.python.org/3/library/functools.html#functools.lru_cache | Cache bỏ phần tử lâu không dùng nhất, bên trong là dict và danh sách liên kết hai chiều"
---

# 1. Chèn vào giữa
> Dãy một triệu phần tử, chèn thêm một phần tử vào chính giữa.

:::hoi doan-1 tay
Với list, phải dời nửa triệu phần tử. Với danh sách liên kết, khi **đã đứng sẵn** ở chỗ cần chèn, phải sửa bao nhiêu chỗ?
- [ ] Nửa triệu :: Các nút không nằm liền nhau nên không ai phải dời.
- [x] Hai mũi tên :: Nút trước trỏ sang nút mới, nút mới trỏ sang nút sau. Xong.
- [ ] Một mũi tên :: Thiếu mũi tên từ nút mới sang nút sau thì phần đuôi bị rơi mất.
:::

:::hoi nhac-1
Nhắc bài class. In ra gì?
```
class Nut:
    def __init__(self, val):
        self.val = val
        self.next = None

a, b = Nut(1), Nut(2)
a.next = b
b.val = 9
print(a.next.val)
```
- [ ] 2 :: `a.next` không giữ bản sao của `b`.
- [x] 9 :: `a.next` và `b` cùng trỏ tới một object. Đổi qua tên này thì nhìn từ tên kia cũng thấy.
- [ ] None :: `a.next` đã được gán là `b`.
:::

# 2. Trò truy tìm kho báu
> Mỗi mảnh giấy ghi một chữ, và chỗ giấu mảnh tiếp theo.

Bạn chỉ biết mảnh đầu tiên ở đâu. Muốn tới mảnh thứ 10 thì phải đọc 9 mảnh trước, không có đường tắt.

Bù lại, thêm một mảnh vào giữa rất dễ: sửa mảnh trước cho nó chỉ tới mảnh mới, còn mảnh mới chỉ tới mảnh cũ. Không phải dời kho báu nào cả.

Mỗi mảnh giấy là một **nút**: một giá trị, và một mũi tên `next`. Nút cuối có `next = None`.

# 3. So với mảng
> Mỗi bên thắng ở chỗ bên kia thua.

| | Mảng | Linked list |
|---|---|---|
| Đọc phần tử thứ i | O(1) | O(n), phải đi từ đầu |
| Chèn, xóa khi đã đứng ở đó | O(n), phải dời | O(1) |
| Bộ nhớ | Chỉ giá trị | Thêm một mũi tên mỗi nút |
| Tốc độ duyệt thật | Nhanh, các ô nằm sát nhau | Chậm hơn, nhảy lung tung trong bộ nhớ |

Trong code Python hằng ngày bạn gần như không tự viết linked list. Vì sao vẫn học? Vì nó nằm bên trong LRU cache, vì cây và đồ thị cũng là các nút trỏ tới nhau, và vì nó tập cho bạn **không làm rơi mũi tên**.

# 4. Đảo chiều
> Mỗi nút đang trỏ sang phải. Cần cho nó trỏ sang trái mà không lạc mất phần còn lại.

## Vì sao dễ làm rơi mũi tên

Danh sách `1 → 2 → 3`. Muốn cho 2 trỏ về 1. Nếu viết ngay `nut2.next = nut1` thì mũi tên từ 2 sang 3 **mất luôn**. Không ai còn biết 3 ở đâu, và cả phần đuôi trôi đi.

Quy tắc vàng: **trước khi đổi một mũi tên, giữ lại thứ nó đang trỏ tới.**

:::chay noi_nut.py
class Nut:
    def __init__(self, val, next=None):
        self.val, self.next = val, next
def in_ra(nut):
    while nut:  #: Đi theo mũi tên tới khi gặp `None`. Đây là vòng lặp cơ bản nhất trên linked list.
        print(nut.val, end=" → ")
        nut = nut.next  #: Dời nhãn `nut` sang nút kế. Không nút nào bị sửa cả.
    print("hết")
dau = Nut(1, Nut(3))
in_ra(dau)
moi = Nut(2, dau.next)  #: Chèn 2 vào giữa: cho nút mới trỏ tới phần sau **trước**.
dau.next = moi  #: Rồi mới cho nút trước trỏ tới nút mới. Đảo thứ tự hai dòng này là mất số 3.
in_ra(dau)
dau.next = dau.next.next  #: Xóa nút đứng sau `dau`: chỉ việc nhảy qua nó. Không ai trỏ tới số 2 nữa nên Python tự dọn.
in_ra(dau)
:::

**Mẹo nút giả** (*dummy node*): chèn hoặc xóa ở **đầu** danh sách luôn là trường hợp riêng phiền phức. Đặt thêm một nút giả phía trước, thì mọi nút thật đều có nút đứng trước, và trường hợp riêng biến mất.


:::thuat khoa=dao-danh-sach
## Đảo chiều
goi: dao(tao(ds))
nhap: ds = [1, 2, 3, 4] :: Các giá trị
mau: Một nút | ds=[7]
mau: Hai nút | ds=[1, 2]
kiem: 1 <= len(ds) <= 7 :: Nhập từ 1 tới 7 số.
ve: lk dau | tro=truoc_do,nay,sau | ten=Các nút trong bộ nhớ
do: ds = list(range(n)) | 1,2,4,8,16,32,64
---
class Nut:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

def _tao(ds):
    dau = None
    for x in reversed(ds):
        dau = Nut(x, dau)
    return dau

tao = _tao
#%%
def dao(dau):
    truoc_do, nay = None, dau  #= Chưa có gì ở phía trước, đứng ở nút đầu  #: Đứng ở nút {nay.val}. Phía trước chưa có gì.
    while nay:  #= Còn nút thì lặp  #+ mũi tên
        sau = nay.next  #= Nhớ nút phía sau  #: Nhớ nút phía sau là {sau.val if sau else "None"}, kẻo lát nữa mất đường tới nó.
        nay.next = truoc_do  #= Quay mũi tên về phía trước  #: Nút {nay.val} giờ trỏ về {truoc_do.val if truoc_do else "None"}.
        truoc_do = nay  #= Dời truoc_do lên
        nay = sau  #= Dời nay lên  #: Cả hai con trỏ tiến một nút.
    return truoc_do  #= truoc_do là đầu mới  #: Hết nút. Đầu mới là {truoc_do.val}.
## Nút giữa
goi: giua(tao(ds))
nhap: ds = [1, 2, 3, 4, 5] :: Các giá trị
mau: Số nút chẵn | ds=[1, 2, 3, 4]
mau: Một nút | ds=[7]
kiem: 1 <= len(ds) <= 7 :: Nhập từ 1 tới 7 số.
ve: lk dau | tro=cham,nhanh | ten=Các nút
---
class Nut:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

def _tao(ds):
    dau = None
    for x in reversed(ds):
        dau = Nut(x, dau)
    return dau

tao = _tao
#%%
def giua(dau):
    cham = nhanh = dau  #: Hai con trỏ cùng đứng ở nút đầu.
    while nhanh and nhanh.next:  #: Con nhanh còn đi được hai bước không? || Còn. || Hết đường.
        cham = cham.next
        nhanh = nhanh.next.next  #: Chậm đi một bước tới {cham.val}, nhanh đi hai bước tới {nhanh.val if nhanh else "None"}.
    return cham  #: Con nhanh tới cuối thì con chậm mới đi được nửa đường: nút {cham.val}.
:::

Con trỏ nhanh chậm còn phát hiện được **vòng lặp**: nếu danh sách cắn đuôi chính nó, con nhanh sẽ đuổi kịp con chậm từ phía sau. Giống hai người chạy quanh sân vận động.

# 5. Tự code: đảo danh sách
> Ba con trỏ, bốn phép gán. Thứ tự của chúng là tất cả.

:::code dao-danh-sach
:::

# 6. Trong AI: cache bỏ thứ lâu không dùng
> KV cache và cache câu trả lời đều có hạn. Đầy thì bỏ cái nào?

:::chay lru.py
from collections import OrderedDict
class LRU:
    """Giữ tối đa n mục, đầy thì bỏ mục lâu không dùng nhất."""
    def __init__(self, n):
        self.n = n
        self.d = OrderedDict()  #: Dict có nhớ thứ tự, và chuyển được một mục xuống cuối trong O(1).
    def lay(self, k):
        if k not in self.d:
            return None
        self.d.move_to_end(k)  #: Vừa được dùng nên thành mục mới nhất. Quên dòng này thì cache chỉ bỏ theo thứ tự thêm vào, không còn là LRU.
        return self.d[k]
    def dat(self, k, v):
        self.d[k] = v
        self.d.move_to_end(k)  #: Key cũ được ghi lại cũng tính là vừa dùng.
        if len(self.d) > self.n:
            bo, _ = self.d.popitem(last=False)  #: `last=False` là lấy ở **đầu**, tức mục lâu nhất chưa đụng tới.
            print("bỏ", bo)
c = LRU(2)
c.dat("câu A", 1)
c.dat("câu B", 2)
c.lay("câu A")  #: Hỏi lại câu A, nên giờ câu B mới là mục cũ nhất.
c.dat("câu C", 3)  #: Đầy: bỏ câu B chứ không phải câu A.
print(list(c.d))
:::

`OrderedDict` là dict ghép với danh sách liên kết hai chiều. Dict để tìm nhanh, danh sách để chuyển một mục xuống cuối trong O(1). Bài tập khó cho bạn tự ghép hai thứ đó.

# 7. Lỗi hay gặp
> Một phép gán sai thứ tự là mất cả đuôi.

:::hoi loi-1
In ra gì?
```
class Nut:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

nay, truoc = Nut(1, Nut(2, Nut(3))), None
while nay:
    nay.next = truoc
    truoc = nay
    nay = nay.next

ra = []
while truoc:
    ra.append(truoc.val)
    truoc = truoc.next
print(ra)
```
- [ ] [3, 2, 1] :: Quên nhớ nút phía sau trước khi đổi mũi tên.
- [x] [1] :: Sau `nay.next = truoc`, đường tới nút 2 đã mất. `nay.next` giờ là None nên vòng lặp dừng ngay.
- [ ] Báo AttributeError :: Vòng lặp kiểm tra `nay` nên không gọi `.next` trên None.
:::

:::hoi loi-2 tay
Xóa nút đầu của danh sách khác gì xóa nút ở giữa?
- [ ] Không khác gì, cứ nối nút trước với nút sau là xong :: Nút đầu không có nút nào đứng trước để sửa mũi tên.
- [x] Phải đổi luôn biến giữ nút đầu :: Mẹo thường dùng: thêm một nút giả đứng trước nút đầu. Khi đó nút nào cũng có nút đứng trước, khỏi viết trường hợp riêng.
- [ ] Không xóa được :: Xóa được, chỉ là có một trường hợp riêng.
:::

# 8. Bài tập
> Vẽ ba nút ra giấy trước khi viết dòng nào.

:::baitap co-vong xoa-tu-cuoi lru-cache
:::

# 9. Kiểm tra
> Trả lời mà không nhìn lại code.

:::giaithich giai-thich
Khi đảo danh sách, vì sao phải có biến nhớ nút phía sau?
- Nút hiện tại chỉ có một mũi tên, và mũi tên đó là đường duy nhất tới phần còn lại.
- Quay mũi tên về phía trước thì đường tới phần còn lại mất.
- Nên phải cất nút phía sau vào một biến trước khi quay mũi tên.
:::

:::hoi kt-1 tay
Vì sao danh sách liên kết thường chậm hơn mảng khi duyệt, dù cùng O(n)?
- [x] Các nút nằm rải rác nên CPU phải chờ bộ nhớ nhiều hơn :: Mảng nằm liền nên một lần đọc lấy được nhiều phần tử. Bài về bộ nhớ ở Phase 2 đo điều này.
- [ ] Vì phải đi hai lượt, một lượt để đếm và một lượt để lấy giá trị :: Cả hai đều đi một lượt.
- [ ] Vì Big O của nó lớn hơn :: Big O giống nhau. Khác nhau ở hằng số.
:::
