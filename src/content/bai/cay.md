---
title: Cây nhị phân
phase: 3
order: 13
summary: Mỗi nút có tối đa hai con. Đi hết cây bằng ba dòng đệ quy, và hỏi đúng câu cho từng nút.
pattern: đệ quy trên cây, duyệt trước giữa sau
needs: [de-quy, linked-list, queue]
mainTask: do-sau
lab:
  id: cay
  title: Duyệt cây
  text: Ba cách duyệt theo chiều sâu và một cách theo từng tầng, trên cây của bạn.
videos:
  - "OnSn2XEQ4MY | Invert Binary Tree - Depth First Search - Leetcode 226 | NeetCode | Xem sau khi nộp bài Lật cây | Ngắn, cho thấy đệ quy trên cây gọn tới mức nào. | Trường hợp dừng của mọi hàm trên cây là gì?"
sources:
  - "ast, Abstract Syntax Trees | https://docs.python.org/3/library/ast.html | Python dịch code của bạn thành một cây trước khi chạy"
---

# 1. Đếm người trong gia phả
> Mỗi người có tối đa hai con. Bạn muốn đếm cả dòng họ.

:::hoi doan-1 tay
Bạn hỏi ông tổ: "Nhà ta có bao nhiêu người?" Ông trả lời nhanh nhất bằng cách nào?
- [ ] Đi gõ cửa từng nhà trong họ, đếm từng người một, vừa đếm vừa ghi tên ra giấy để khỏi trùng :: Được, nhưng phải tự nhớ nhà nào đã đi.
- [x] Hỏi từng người con "nhánh của con có bao nhiêu người", cộng lại, rồi cộng thêm mình :: Mỗi người con lại hỏi y như vậy. Đó là đệ quy trên cây.
- [ ] Đếm số tầng rồi nhân lên :: Không phải ai cũng có đủ hai con.
:::

:::hoi nhac-1
Nhắc bài đệ quy. In ra gì?
```
def f(n):
    if n == 0:
        return 0
    return 1 + f(n // 2)
print(f(8))
```
- [ ] 3 :: Quên đếm lần gọi với n = 1, nó vẫn cộng 1.
- [x] 4 :: 8, 4, 2, 1 rồi 0. Bốn lần cộng 1. Đây cũng chính là chiều cao của một cây có 8 lá chia đôi đều.
- [ ] 8 :: Mỗi lần chia đôi chứ không giảm 1.
:::

# 2. Cây mọc ngược
> Gốc ở trên cùng, lá ở dưới cùng.

- **Gốc** (root): nút trên cùng, không có cha.
- **Lá** (leaf): nút không có con.
- **Cây con**: lấy một nút bất kỳ, nó cùng mọi thứ bên dưới cũng là một cây.

Ý cuối là chìa khóa. Cây con cũng là cây, nên hàm nào làm được cho cả cây thì cũng làm được cho cây con. Vì vậy gần như mọi bài về cây đều viết bằng đệ quy.

# 3. Cây có ở khắp nơi
> Bất cứ thứ gì có quan hệ chứa nhau đều là cây.

Thư mục trong máy, thẻ HTML, JSON lồng nhau, mục lục sách. Code Python bạn viết cũng được dịch thành một cây trước khi chạy. Trong Machine Learning, decision tree là một cây các câu hỏi.

So với danh sách liên kết, cây chỉ khác một điều: mỗi nút có **hai** mũi tên thay vì một. Nhưng nhờ rẽ nhánh, một cây cân đối có một triệu nút chỉ cao khoảng 20 tầng.

:::hoi vi-sao tay
Cây nhị phân có 1 000 nút, cao nhất có thể là bao nhiêu tầng?
- [ ] 10 tầng :: Đó là khi cây cân đối, và là thấp nhất.
- [x] 1 000 tầng :: Nếu mỗi nút chỉ có một con thì cây thành danh sách liên kết. Vì vậy mọi lời hứa "O(log n)" trên cây đều kèm chữ **cân đối**.
- [ ] 500 tầng :: Không có gì bắt mỗi tầng phải có hai nút.
:::

## Các con số của một cái cây

- **Chiều cao** (*height*): số tầng, tính từ gốc tới lá xa nhất.
- **Độ sâu** (*depth*) của một nút: cách gốc bao nhiêu bước.
- **Cân đối** (*balanced*): hai bên của mọi nút cao gần bằng nhau.

Tầng đầu có 1 nút, tầng sau 2, rồi 4, 8, 16. Cây cao h tầng chứa được tới 2ʰ − 1 nút. Lật ngược lại: n nút cân đối thì cao khoảng log₂ n. Một triệu nút chỉ 20 tầng, một tỷ nút chỉ 30 tầng.

:::chay cay_bang_tay.py
class Nut:  #: Một nút: giá trị, và hai mũi tên. Không có con thì mũi tên là `None`.
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right
cay = Nut("A", Nut("B", Nut("D")), Nut("C"))  #: Dựng từ trong ra ngoài: A có hai con B và C, B có con trái D.
def dem(nut):  #: Đếm số nút. Viết bằng đúng khuôn đệ quy trên cây.
    if nut is None:  #: Trường hợp dừng là cây **rỗng**, không phải là lá. Nhờ vậy không cần hỏi "có con trái không, có con phải không".
        return 0
    return 1 + dem(nut.left) + dem(nut.right)  #: Tôi, cộng mọi nút bên trái, cộng mọi nút bên phải.
def ve(nut, sau=0):
    if nut:
        print("  " * sau + nut.val)  #: Làm việc với nút **trước** rồi mới xuống con: đó là duyệt trước.
        ve(nut.left, sau + 1)
        ve(nut.right, sau + 1)
print("số nút:", dem(cay))
ve(cay)
:::

Gần như mọi bài về cây đều là khuôn trên, chỉ thay hai chỗ: **cây rỗng thì trả về gì**, và **ghép kết quả hai bên thế nào**.

# 4. Bốn cách đi hết cây
> Khác nhau đúng một chỗ: ghi lại nút hiện tại lúc nào.

:::thuat
## Trước: gốc, trái, phải
goi: duyet(dung(ds), [])
nhap: ds = [4, 2, 6, 1, 3, None, 7] :: Các nút theo từng tầng, None là trống
mau: Lệch hẳn một bên | ds=[1, None, 2, None, None, None, 3]
mau: Một nút | ds=[5]
kiem: 1 <= len(ds) <= 15 and ds[0] is not None :: Từ 1 tới 15 ô, ô đầu không được trống.
ve: cay goc | sang=nut | xong=da | ten=Cây
ve: hang ra | ten=Thứ tự ghi lại
---
class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def _dung(ds, i=0):
    if i >= len(ds) or ds[i] in (None, "None"):
        return None
    return Nut(ds[i], _dung(ds, 2 * i + 1), _dung(ds, 2 * i + 2))

da, goc = [], None
def dung(ds):
    global goc
    goc = _dung(ds)
    return goc
#%%
def duyet(nut, ra):
    if nut is None:
        return ra
    da.append(nut)
    ra.append(nut.val)  #: Tới nút {nut.val}: ghi ngay, rồi mới đi xuống.
    duyet(nut.left, ra)
    duyet(nut.right, ra)  #: Xong cả hai nhánh dưới nút {nut.val}, quay lên.
    return ra
## Giữa: trái, gốc, phải
goi: duyet(dung(ds), [])
nhap: ds = [4, 2, 6, 1, 3, 5, 7] :: Các nút theo từng tầng, None là trống
mau: Lệch hẳn một bên | ds=[1, None, 2, None, None, None, 3]
kiem: 1 <= len(ds) <= 15 and ds[0] is not None :: Từ 1 tới 15 ô, ô đầu không được trống.
ve: cay goc | sang=nut | xong=da | ten=Cây
ve: hang ra | ten=Thứ tự ghi lại
---
class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def _dung(ds, i=0):
    if i >= len(ds) or ds[i] in (None, "None"):
        return None
    return Nut(ds[i], _dung(ds, 2 * i + 1), _dung(ds, 2 * i + 2))

da, goc = [], None
def dung(ds):
    global goc
    goc = _dung(ds)
    return goc
#%%
def duyet(nut, ra):
    if nut is None:
        return ra
    trai = nut.left  #: Tới nút {nut.val}: chưa ghi, đi sang trái trước.
    duyet(trai, ra)
    da.append(nut)
    ra.append(nut.val)  #: Nhánh trái của {nut.val} đã xong, giờ mới ghi {nut.val}.
    duyet(nut.right, ra)
    return ra
## Sau: trái, phải, gốc
goi: cao(dung(ds))
nhap: ds = [4, 2, 6, 1, 3, None, 7] :: Các nút theo từng tầng, None là trống
mau: Lệch hẳn một bên | ds=[1, None, 2, None, None, None, 3]
kiem: 1 <= len(ds) <= 15 and ds[0] is not None :: Từ 1 tới 15 ô, ô đầu không được trống.
ve: cay goc | sang=nut | xong=da | ten=Cây, tính chiều cao từ dưới lên
ve: tu bang | ten=Chiều cao tính được của từng nút
---
class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def _dung(ds, i=0):
    if i >= len(ds) or ds[i] in (None, "None"):
        return None
    return Nut(ds[i], _dung(ds, 2 * i + 1), _dung(ds, 2 * i + 2))

da, goc, bang = [], None, {}
def dung(ds):
    global goc
    goc = _dung(ds)
    return goc
#%%
def cao(nut):
    if nut is None:
        return 0
    t = cao(nut.left)
    p = cao(nut.right)
    da.append(nut)
    bang[nut.val] = 1 + max(t, p)  #? Trái cao {t}, phải cao {p}. Nút {nut.val} cao mấy? | {1 + max(t, p)} | {t + p + 1 if t and p else max(t, p)} | {max(t, p) + 2}  #: Nút {nut.val}: trái cao {t}, phải cao {p}, vậy nó cao {1 + max(t, p)}.
    return bang[nut.val]
## Từng tầng, dùng queue
goi: tang(dung(ds))
nhap: ds = [4, 2, 6, 1, 3, None, 7] :: Các nút theo từng tầng, None là trống
mau: Lệch hẳn một bên | ds=[1, None, 2, None, None, None, 3]
kiem: 1 <= len(ds) <= 15 and ds[0] is not None :: Từ 1 tới 15 ô, ô đầu không được trống.
ve: cay goc | sang=nut | xong=da | ten=Cây
ve: hang [x.val for x in q] | ten=Queue
ve: hang ra | ten=Thứ tự ghi lại
---
class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def _dung(ds, i=0):
    if i >= len(ds) or ds[i] in (None, "None"):
        return None
    return Nut(ds[i], _dung(ds, 2 * i + 1), _dung(ds, 2 * i + 2))

da, goc = [], None
def dung(ds):
    global goc
    goc = _dung(ds)
    return goc
#%%
def tang(nut):
    q, ra = [nut], []  #: Cho gốc vào queue.
    while q:
        nut = q.pop(0)
        da.append(nut)
        ra.append(nut.val)  #: Lấy {nut.val} ở đầu queue ra, ghi lại.
        for con in (nut.left, nut.right):
            if con:
                q.append(con)  #: Cho con {con.val} vào cuối queue.
    return ra
:::

- **Trước:** hợp khi phải xử lý cha rồi mới tới con, như in cây thư mục.
- **Giữa:** trên cây tìm kiếm thì cho ra dãy tăng dần. Bài sau dùng nó.
- **Sau:** hợp khi cha cần kết quả của con, như tính chiều cao, tính dung lượng thư mục.
- **Từng tầng:** hợp khi cần chỗ gần gốc nhất trước.

# 5. Tự code: chiều sâu của cây
> Chỉ cần trả lời hai câu. Cây rỗng thì sâu bao nhiêu? Biết hai cây con thì tính ra sao?

:::code do-sau
:::

# 6. Trong AI: đường đi của một dự đoán
> Decision tree chỉ là một cây các câu hỏi có hoặc không.

:::chay cay_quyet_dinh.py
cay = {  #: Mỗi nút hỏi "cột này có lớn hơn ngưỡng không". Trả lời có hoặc không thì đi về một nhánh. Lá là một chuỗi, tức là kết luận.
    "hoi": ("so_tu", 200),
    "co": {"hoi": ("co_link", 0.5), "co": "spam", "khong": "thường"},
    "khong": {"hoi": ("viet_hoa", 0.6), "co": "spam", "khong": "thường"},
}

def du_doan(nut, thu, sau=0):  #: `thu` là một email, `sau` chỉ để in thụt vào cho đẹp.
    if isinstance(nut, str):  #: Gặp chuỗi nghĩa là tới lá.
        return nut
    ten, nguong = nut["hoi"]  #: Lấy câu hỏi của nút này.
    re = "co" if thu[ten] > nguong else "khong"  #: So với ngưỡng để chọn nhánh.
    print("  " * sau + f"{ten} = {thu[ten]} > {nguong}? {re}")
    return du_doan(nut[re], thu, sau + 1)  #: Đi xuống **một** nhánh duy nhất. Nhánh kia không bao giờ được xem tới.

print("→", du_doan(cay, {"so_tu": 40, "co_link": 1, "viet_hoa": 0.9}))
:::

Dự đoán là đi từ gốc xuống lá, O(chiều cao). Phase 5 sẽ dạy cách máy tự tìm ra các câu hỏi đó. Random Forest và XGBoost là hàng trăm cây như vậy.

# 7. Lỗi hay gặp
> Gần như luôn là quên cây rỗng.

:::hoi loi-1
In ra gì?
```
class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def tong(nut):
    if nut.left is None and nut.right is None:
        return nut.val
    return nut.val + tong(nut.left) + tong(nut.right)

print(tong(Nut(1, Nut(2))))
```
- [ ] 3 :: Nút 1 chỉ có con trái, nên hàm vẫn gọi `tong(None)` cho bên phải.
- [x] Báo AttributeError :: Dừng ở lá là chưa đủ. Hãy dừng ở `if nut is None: return 0`, vừa ngắn hơn vừa đúng cho mọi hình dạng.
- [ ] 1 :: Nút 1 không phải là lá.
:::

:::hoi loi-2 tay
Hàm đệ quy trên cây lệch hẳn một bên có 50 000 nút sẽ ra sao?
- [ ] Chạy bình thường, O(n) :: Số bước đúng là O(n), nhưng còn độ sâu.
- [x] Báo RecursionError :: Đệ quy sâu bằng chiều cao của cây. Cây lệch thì cao 50 000 tầng. Khi đó phải tự dùng stack thay cho đệ quy.
- [ ] Sai kết quả :: Nó dừng hẳn chứ không cho kết quả sai.
:::

# 8. Bài tập
> Với mỗi bài, hỏi: nút này cần biết gì từ hai cây con?

:::baitap lat-cay duyet-tang duong-kinh-cay
:::

# 9. Kiểm tra
> Vẽ một cây 5 nút ra giấy.

:::giaithich giai-thich
Vì sao bài về cây hay viết được chỉ bằng vài dòng đệ quy?
- Cây con của một nút cũng là một cây, nên dùng lại được đúng hàm đó.
- Trường hợp dừng rất tự nhiên: cây rỗng.
- Chỉ cần nghĩ xem ghép kết quả của hai cây con với nút hiện tại thế nào, không phải nghĩ về cả cây.
:::

:::hoi kt-1 tay
Tính dung lượng của mỗi thư mục, biết dung lượng của nó gồm cả thư mục con. Dùng cách duyệt nào?
- [ ] Trước :: Lúc tới thư mục cha thì chưa biết gì về các thư mục con.
- [ ] Từng tầng :: Tầng trên cũng được xử lý trước tầng dưới.
- [x] Sau :: Tính xong mọi con rồi mới cộng cho cha.
:::
