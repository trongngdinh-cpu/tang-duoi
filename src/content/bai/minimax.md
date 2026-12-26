---
title: Minimax và cắt tỉa alpha-beta
phase: 3
order: 24
summary: Chọn nước đi khi đối thủ luôn đánh lại hay nhất. Rồi bỏ qua những nhánh mà nhìn thêm cũng không đổi được gì.
pattern: tôi lấy lớn nhất, đối thủ lấy nhỏ nhất
needs: [backtracking, cay]
mainTask: minimax
lab:
  id: minimax
  title: Minimax và alpha-beta
  text: Điểm bò từ lá lên gốc, và những nhánh bị bỏ qua mà kết quả không đổi.
videos:
  - "l-hh51ncgDI | Algorithms Explained – minimax and alpha-beta pruning | Sebastian Lague | Xem sau khi nộp bài chính | Chạy tay cùng một cây hai lần, lần sau có cắt tỉa. | Lúc nào thì biết chắc một nhánh không cần nhìn nữa?"
sources:
  - "Alpha-Beta Search, CS 440 | https://courses.grainger.illinois.edu/cs440/fa2021/lectures/games4.html | Bài giảng Trí tuệ nhân tạo của Đại học Illinois, có ví dụ cắt tỉa từng bước"
  - "Alpha-beta pruning, CS 2510 | https://www.uvm.edu/~cbcafier/cs2510/content/03_adversarial_games/ab_pruning.html | Bài giảng của Đại học Vermont, có mã giả"
---

# 1. Một nước đi trông rất ngon
> Bạn có hai nước để chọn. Đi xong thì đối thủ đi, rồi hết ván.

:::hoi doan-1 tay
Nước A: đối thủ có thể đưa bạn tới 5 hoặc 9 điểm. Nước B: 2 hoặc 100 điểm. Đối thủ đánh giỏi, và muốn bạn được ít điểm nhất. Chọn nước nào?
- [ ] B, vì có cơ hội được 100 điểm và trung bình cũng cao hơn hẳn :: 100 điểm chỉ xảy ra khi đối thủ đi dại. Họ sẽ chọn 2.
- [x] A, vì chắc chắn được ít nhất 5 điểm :: Đối thủ sẽ chọn 5 ở nước A và 2 ở nước B. So 5 với 2.
- [ ] Hai nước như nhau vì đều do đối thủ quyết định :: Đối thủ chọn sau, nhưng bạn chọn cho họ những gì để chọn.
:::

:::hoi nhac-1 tay
Nhắc bài Backtracking. Mỗi lượt có 3 nước đi, nhìn trước 4 lượt thì có bao nhiêu cách ván cờ diễn ra?
- [ ] 12 :: Đó là 3 × 4.
- [x] 81 :: Mỗi lượt nhân thêm 3, vậy 3⁴. Cây lựa chọn lớn rất nhanh.
- [ ] 64 :: Đó là 4³, đếm ngược vai.
:::

# 2. Chia bánh
> Một người cắt, người kia chọn miếng trước.

Người cắt biết chắc người kia sẽ lấy miếng to. Vậy phần của mình là **miếng nhỏ nhất**, và cách tốt nhất là cắt sao cho miếng nhỏ nhất ấy càng to càng tốt.

Cả bài hôm nay là câu đó: *làm cho trường hợp xấu nhất trở nên tốt nhất có thể*. Đừng hỏi "nước này có thể đem lại gì", hãy hỏi "đối thủ sẽ làm gì sau nước này".

# 3. Hai người thay nhau chọn
> Một người muốn điểm lớn, gọi là Max. Người kia muốn điểm nhỏ, gọi là Min.

Vẽ ván cờ thành một cây. Gốc là thế cờ hiện tại, mỗi cạnh là một nước đi, mỗi lá là một ván đã xong và có điểm. Điểm luôn tính theo phía Max. Ví dụ thắng là 1, hòa là 0, thua là −1.

**Minimax** tính điểm từ dưới lên:

- Tới lá thì trả về điểm của lá.
- Lượt của Max thì lấy số **lớn nhất** trong các nhánh.
- Lượt của Min thì lấy số **nhỏ nhất** trong các nhánh.

## Tính tay một lần

Max có ba nước đi. Sau mỗi nước, Min có hai cách đáp lại, và điểm là:

| Nước của Max | Min chọn giữa | Min lấy |
|---|---|---|
| A | 5, 9 | 5 |
| B | 2, 7 | 2 |
| C | 8, 4 | 4 |

Max lấy số lớn nhất trong 5, 2, 4. Vậy đi nước A, và chắc chắn được ít nhất 5 điểm.

## Bỏ qua nhánh không cần nhìn

Tính lại bảng trên từ trái sang phải. Xong nước A, Max đã nắm chắc 5 điểm. Sang nước B, vừa thấy số 2:

- Min được chọn ở đây, nên nước B cho Max **nhiều nhất** là 2 điểm.
- Max đã có 5. Không đời nào Max đi nước B nữa.
- Vậy số 7 là gì cũng được. Khỏi nhìn.

Đó là **cắt tỉa alpha-beta**. Máy mang theo hai con số khi đi xuống cây:

- $\alpha$: điểm mà Max đã nắm chắc ở đâu đó phía trên. Lúc đầu là $-\infty$.
- $\beta$: điểm mà Min đã nắm chắc ở đâu đó phía trên. Lúc đầu là $+\infty$.

Khi $\alpha \ge \beta$ thì dừng nhánh đang xét. Một trong hai người đã có lựa chọn không kém hơn ở phía trên, nên ván cờ sẽ không đi tới đây.

Kết quả ở gốc **giống hệt** minimax. Cắt tỉa chỉ bớt việc, không đoán mò gì cả.

## Bớt được bao nhiêu

Gọi $b$ là số nước đi mỗi lượt, $d$ là số lượt nhìn trước.

| | Số lá phải nhìn | Cờ vua, $b$ khoảng 35, $d = 6$ |
|---|---|---|
| Minimax | $b^d$ | khoảng 1,8 tỷ |
| Alpha-beta, xét nước hay trước | khoảng $2 \times b^{d/2}$ | khoảng 86 nghìn |
| Alpha-beta, xét nước dở trước | $b^d$ | không bớt được gì |

Thứ tự xét quyết định tất cả. Nắm được số tốt sớm thì các nhánh sau bị cắt sớm. Vì vậy máy chơi cờ luôn đoán sơ qua nước nào hay để thử trước.

## Khi ván cờ quá dài

Cờ vua không thể nhìn tới cuối ván. Máy dừng ở một độ sâu, rồi **chấm điểm thế cờ dở dang** bằng một hàm đánh giá, ví dụ đếm quân. Đây lại là heuristic như ở bài A*: một lời đoán thay cho việc tính thật. Hàm chấm càng khéo thì máy chơi càng hay.

:::hoi vi-sao tay
Vì sao minimax giả sử đối thủ luôn đi nước hay nhất, dù người thật hay đi sai?
- [ ] Vì máy không biết đối thủ là ai nên phải đoán bừa một kiểu chơi :: Không phải đoán bừa. Đây là giả sử an toàn nhất.
- [x] Vì khi đó con số tính ra là mức **ít nhất** mình đạt được :: Đối thủ đi dở hơn thì mình chỉ được bằng hoặc hơn, không bao giờ kém.
- [ ] Vì tính như vậy nhanh hơn :: Tính trung bình cũng phải đi qua từng ấy nhánh.
:::

# 4. Điểm bò từ lá lên gốc
> Nút ghi `max` hoặc `min` là lượt của ai. Có số rồi là số tốt nhất người đó đang nắm.

:::thuat khoa=minimax
## Minimax
goi: minimax(dung(cay), True)
nhap: cay = [[5, 9], [2, 7], [8, 4]] :: Các nước đi lồng trong ngoặc, số là điểm ở lá
mau: Ba tầng | cay=[[[5, 6], [7, 4]], [[3, 8], [9, 1]]]
mau: Nhánh dài ngắn khác nhau | cay=[4, [6, [1, 8]], [3, 9]]
kiem: isinstance(cay, list) and "[]" not in str(cay) and str(cay).count(",") <= 11 and not str(cay).startswith("[[[[[") :: Tối đa 12 lá và 4 tầng, không để ngoặc rỗng.
ve: cay goc | sang=nut | ten=Cây trò chơi
bien: toi_max
---
class Nut:
    def __init__(self, x, toi_max=True):
        self.con = [Nut(c, not toi_max) for c in x] if isinstance(x, list) else []
        self.diem, self.ai = None if self.con else x, "max" if toi_max else "min"
    @property
    def val(self):
        return self.diem if not self.con else self.ai if self.diem is None else f"{self.ai} {self.diem}"

goc = None
def dung(x):
    global goc
    goc = Nut(x)
    return goc
#%%
def minimax(nut, toi_max):
    if not nut.con:
        return nut.diem  #= Tới lá: hết ván  #: Ván này kết thúc với {nut.diem} điểm.  #+ lá đã nhìn
    for c in nut.con:  #= Thử từng nước đi
        d = minimax(c, not toi_max)  #= Đi xuống, đổi lượt
        if nut.diem is None:
            nut.diem = d
        elif toi_max:
            nut.diem = max(nut.diem, d)  #= Lượt Max: giữ số lớn hơn  #: Lượt Max, vừa có thêm số {d}. Đang giữ {nut.diem}.
        else:
            nut.diem = min(nut.diem, d)  #= Lượt Min: giữ số nhỏ hơn  #: Lượt Min, vừa có thêm số {d}. Đang giữ {nut.diem}.
    return nut.diem  #: Thử hết các nước ở nút này. Trả {nut.diem} lên trên.
## Thêm alpha-beta
goi: tim(dung(cay), True, -INF, INF)
nhap: cay = [[5, 9], [2, 7], [8, 4]] :: Các nước đi lồng trong ngoặc, số là điểm ở lá
mau: Ba tầng | cay=[[[5, 6], [7, 4]], [[3, 8], [9, 1]]]
mau: Nước hay đứng trước | cay=[[8, 9], [2, 7], [4, 5], [1, 6]]
mau: Nước hay đứng cuối | cay=[[1, 6], [4, 5], [7, 2], [9, 8]]
kiem: isinstance(cay, list) and "[]" not in str(cay) and str(cay).count(",") <= 11 and not str(cay).startswith("[[[[[") :: Tối đa 12 lá và 4 tầng, không để ngoặc rỗng.
ve: cay goc | sang=nut | xong=bo | ten=Cây trò chơi. Nút trắng là nhánh bị bỏ qua, không hề nhìn
bien: a, b
---
class Nut:
    def __init__(self, x, toi_max=True):
        self.con = [Nut(c, not toi_max) for c in x] if isinstance(x, list) else []
        self.diem, self.ai = None if self.con else x, "max" if toi_max else "min"
    @property
    def val(self):
        return self.diem if not self.con else self.ai if self.diem is None else f"{self.ai} {self.diem}"

goc, bo = None, []
def dung(x):
    global goc
    goc = Nut(x)
    return goc

def cat(ds):
    for n in ds:
        bo.append(n)
        cat(n.con)
#%%
def tim(nut, toi_max, a, b):
    if not nut.con:
        return nut.diem  #= Tới lá: hết ván  #: Nhìn lá {nut.diem}.  #+ lá đã nhìn
    for i, c in enumerate(nut.con):  #= Thử từng nước đi
        d = tim(c, not toi_max, a, b)  #= Đi xuống, mang theo a và b
        if nut.diem is None or (d > nut.diem if toi_max else d < nut.diem):
            nut.diem = d  #: {"Max" if toi_max else "Min"} giờ nắm được {d} ở nút này.
        if toi_max:
            a = max(a, nut.diem)  #= Lượt Max thì chỉ nâng a
        else:
            b = min(b, nut.diem)  #= Lượt Min thì chỉ hạ b
        if a >= b and i + 1 < len(nut.con):  #= Đã chắc ván không đi tới đây?  #?? Max đã nắm {a}, Min đã nắm {b}. Có cần nhìn nốt nhánh này không? | Không, bỏ phần còn lại | Có, nhìn tiếp  #: So a = {a} với b = {b}. || a ≥ b, phần còn lại của nút này không đổi được gì. || Chưa đủ để kết luận.
            cat(nut.con[i + 1:])
            break
    return nut.diem  #: Xong nút này. Trả {nut.diem} lên trên.
:::

Chạy "Nước hay đứng trước" rồi "Nước hay đứng cuối". Hai cây có đúng những lá như nhau, chỉ khác thứ tự. So số lá phải nhìn.

# 5. Tự code minimax
> Chưa cần cắt tỉa. Viết cho đúng trước đã.

:::code minimax
:::

# 6. Trong AI: đếm số thế cờ được bỏ qua
> Cờ ca-rô 3 × 3, X đã đi vào ô giữa. Máy tính tới tận cuối ván.

:::chay caro_3x3.py
DAY = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]  #: Tám cách thẳng hàng. Ô đánh số từ 0 tới 8 theo từng hàng.

def thang(b):
    return next((b[x] for x, y, z in DAY if b[x] != "." and b[x] == b[y] == b[z]), None)  #: Trả về "X" hoặc "O" nếu có ba ô thẳng hàng, không thì `None`.

def tinh(b, toi_x, a, be, cat):  #: X là Max, O là Min. `cat` bật hoặc tắt cắt tỉa.
    global dem
    dem += 1
    if thang(b) or "." not in b:
        return {"X": 1, "O": -1, None: 0}[thang(b)]
    tot = -2 if toi_x else 2  #: Tệ hơn mọi điểm có thể có, nên nước đầu tiên luôn được nhận.
    for i in range(9):
        if b[i] == ".":
            d = tinh(b[:i] + ("X" if toi_x else "O") + b[i + 1:], not toi_x, a, be, cat)
            if toi_x:
                tot = max(tot, d)
                a = max(a, d)
            else:
                tot = min(tot, d)
                be = min(be, d)
            if cat and a >= be:  #: Dòng duy nhất làm nên khác biệt.
                break
    return tot

for ten, cat in [("Minimax", False), ("Alpha-beta", True)]:
    dem = 0
    diem = tinh("....X....", False, -2, 2, cat)
    print(f"{ten:<11} điểm {diem}, xét {dem} thế cờ")
:::

Điểm 0 nghĩa là hai bên đánh đúng thì hòa. Hai cách ra cùng một điểm, nhưng số việc khác nhau hơn hai mươi lần.

Ý "một bên làm lớn, một bên làm nhỏ" không chỉ để chơi cờ:

- **GAN**, một loại mạng sinh ảnh, cho hai mạng đấu với nhau. Một mạng vẽ ảnh giả, một mạng tìm ra ảnh giả. Hàm loss của nó là một bài toán min max.
- **Thử tấn công hệ thống AI**: người thử tìm câu hỏi tệ nhất, người làm hệ thống phải sửa cho trường hợp tệ nhất ấy.

Cờ vây có quá nhiều nước đi nên minimax bó tay. AlphaGo dùng cách khác: chơi thử rất nhiều nhánh có chọn lọc, và để mạng nơ-ron chấm thế cờ.

# 7. Lỗi hay gặp
> Sai một dấu là máy đi tìm nước dở nhất cho mình.

:::hoi loi-1
Người viết quên đổi lượt khi gọi đệ quy. Cây là `[[5, 9], [2, 7], [8, 4]]`, Max đi trước. In ra gì?
```
def minimax(t, toi_max):
    if not isinstance(t, list):
        return t
    ds = [minimax(c, toi_max) for c in t]
    return max(ds) if toi_max else min(ds)
print(minimax([[5, 9], [2, 7], [8, 4]], True))
```
- [ ] 5 :: Đó là đáp án đúng khi viết `not toi_max`.
- [ ] 2 :: Đó là khi cả hai tầng cùng lấy số nhỏ nhất.
- [x] 9 :: Cả hai tầng đều lấy số lớn nhất. Máy tưởng đối thủ đang giúp mình.
:::

:::hoi loi-2 tay
Bạn thêm bộ nhớ đệm vào alpha-beta: tính xong thế nào thì lưu điểm thế đó để dùng lại. Kết quả thỉnh thoảng sai. Vì sao?
- [ ] Vì cùng một thế cờ có thể có hai điểm khác nhau tùy đường đi tới nó :: Điểm thật của một thế cờ chỉ có một.
- [x] Vì điểm trả về khi bị cắt chỉ là một chặn, không phải điểm thật :: Ở nước B, máy trả về 2 vì đã bỏ qua số 7. Nó chỉ chắc "không quá 2". Muốn lưu thì phải lưu kèm: số này là đúng, là tối đa hay tối thiểu.
- [ ] Vì dict của Python không giữ được thứ tự các thế cờ :: Thứ tự trong dict không ảnh hưởng gì ở đây.
:::

# 8. Bài tập
> Bài đầu chỉ cần thắng hoặc thua, bài giữa thêm cắt tỉa, bài cuối là một máy chơi cờ không bao giờ thua.

:::baitap boc-soi alpha-beta ca-ro
:::

# 9. Kiểm tra
> Vẽ một cây nhỏ ra giấy rồi chỉ vào đó mà giải thích.

:::giaithich giai-thich
Vì sao cắt tỉa alpha-beta bỏ qua cả một nhánh mà kết quả vẫn đúng?
- Alpha là điểm Max đã nắm chắc, beta là điểm Min đã nắm chắc.
- Đang xét một nút của Min mà đã thấy số không lớn hơn alpha, thì nút đó chỉ có thể bằng số ấy hoặc nhỏ hơn nữa.
- Max đã có lựa chọn khác không kém, nên sẽ không bao giờ đi vào nhánh này.
- Phần còn lại của nhánh là số gì cũng không đổi được lựa chọn ở gốc.
- Bớt được nhiều hay ít tùy vào nước hay có được xét trước không.
:::

:::hoi kt-1 tay
Nút gốc là Max, đã nắm chắc 6 điểm. Đang xét nút con thứ hai, là lượt Min, và lá đầu tiên của nó là 6. Có cắt được không?
- [x] Được :: Nút này nhiều nhất là 6, mà Max đã có 6 rồi. Có nhìn tiếp cũng không hơn được.
- [ ] Chưa, phải thấy một lá nhỏ hơn hẳn 6 thì mới được phép dừng lại :: Bằng nhau là đủ. Điều kiện là alpha lớn hơn **hoặc bằng** beta.
- [ ] Được, nhưng kết quả ở gốc có thể lệch đi một chút :: Kết quả ở gốc luôn giống hệt minimax.
:::

:::hoi kt-2 tay
Trò chơi có tung xúc xắc giữa các lượt. Nút xúc xắc nên tính thế nào?
- [ ] Lấy nhỏ nhất, vì phải luôn nghĩ tới trường hợp xấu nhất có thể xảy ra :: Xúc xắc không cố tình chống lại bạn.
- [x] Lấy trung bình, có nhân với xác suất :: Đó là giá trị kỳ vọng. Cách làm này tên là expectimax, vẫn là cái cây cũ nhưng thêm một loại nút.
- [ ] Bỏ qua nút đó :: Mỗi mặt xúc xắc dẫn tới một thế cờ khác nhau, không bỏ được.
:::
