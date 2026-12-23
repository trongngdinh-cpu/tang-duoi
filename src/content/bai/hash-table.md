---
title: Hash table
phase: 3
order: 2
summary: Mở dict ra xem bên trong. Đổi key thành số ô, và xử lý khi hai key rơi vào cùng một ô.
pattern: băm key, đổi bộ nhớ lấy tốc độ
needs: [mang-dong, dict-set]
mainTask: bang-bam
lab:
  id: hash-table
  title: Hash table
  text: Nhập các từ, xem từng từ rơi vào ngăn nào và khi nào thì đụng nhau.
videos:
  - "KyUTuwz_b7Q | Hash Tables and Hash Functions | Computer Science Lessons | Dài 13 phút, xem cả video | Vẽ từng bước việc băm key và xử lý khi hai key đụng nhau. | Độ đầy của bảng bao nhiêu thì nên lớn lên?"
books:
  - "Grokking Algorithms, bản 2 | Aditya Bhargava | Chương 5, Hash tables | Giải thích va chạm bằng quầy hàng, rất dễ nhớ. | https://www.manning.com/books/grokking-algorithms-second-edition"
sources:
  - "dictobject.c trong CPython | https://github.com/python/cpython/blob/main/Objects/dictobject.c | Dict của Python dò ô khác khi đụng nhau, và lớn lên khi đầy khoảng 2/3"
  - "object.__hash__ | https://docs.python.org/3/reference/datamodel.html#object.__hash__ | Hai object bằng nhau phải có cùng hash"
---

# 1. Dict tìm key bằng cách nào
> Dict có một triệu key. Bạn hỏi `d["an"]`.

:::hoi doan-1 tay
Python tìm key `"an"` ra sao?
- [ ] So với từng key cho tới khi gặp :: Vậy thì một triệu key sẽ chậm gấp nghìn lần một nghìn key. Thực tế gần như bằng nhau.
- [ ] Binary Search theo thứ tự chữ cái, vì dict luôn giữ các key đã xếp sẵn :: Dict giữ thứ tự thêm vào, không xếp theo chữ cái.
- [x] Tính từ chính chữ "an" ra một số ô, rồi nhảy tới ô đó :: Phép tính này tên là hash. Nhờ nó, dict dùng lại được cách nhảy thẳng tới ô của mảng.
:::

:::hoi nhac-1
Nhắc bài dict. In ra gì?
```
d = {}
d[[1, 2]] = "a"
print(len(d))
```
- [ ] 1 :: List không làm key được.
- [ ] 0 :: Chương trình dừng trước khi tới dòng `print`.
- [x] Báo TypeError :: List đổi được nên không có hash cố định. Cuối bài này bạn sẽ hiểu vì sao điều đó quan trọng.
:::

# 2. Tủ thư ở ký túc xá
> 26 ngăn, thư xếp theo chữ cái đầu của tên.

Thư của An vào ngăn A. Khi An tới lấy, bác quản lý mở đúng ngăn A, không lục cả tủ. Quy tắc "lấy chữ cái đầu" chính là **hàm hash**: từ tên ra số ngăn.

Có hai chuyện phải lo:

- **Đụng nhau.** An, Anh, Ánh cùng vào ngăn A. Trong ngăn phải có danh sách nhỏ, và phải đọc tên trên từng lá.
- **Quy tắc dở.** Ở Việt Nam, xếp theo chữ đầu của **họ** thì ngăn N (Nguyễn) nhét không nổi trong khi các ngăn khác trống. Hàm hash tốt phải rải đều.

# 3. Vì sao đáng để làm phức tạp vậy
> Đếm từ trong một tỷ từ, mỗi từ phải tra một lần.

## Một hàm hash cần gì

1. **Cùng key thì cùng kết quả**, lần nào cũng vậy. Nếu không thì cất xong không tìm lại được.
2. **Nhanh**, vì tính ở mỗi lần đọc và ghi.
3. **Rải đều.** Hai key gần giống nhau như `user1` và `user2` nên ra hai số khác hẳn.

Hash chỉ đi **một chiều**: từ key ra số thì dễ, từ số ngược về key thì không được. Và hai key khác nhau **có thể** ra cùng một số, vì key thì vô hạn mà số ngăn thì có hạn. Vì vậy không bao giờ được kết luận "cùng hash nên cùng key", luôn phải so key thật.

:::chay thu_hash.py
def cong_ma(s):  #: Hàm hash dở: cộng mã các chữ cái.
    return sum(ord(c) for c in s)
def tot_hon(s):  #: Hàm tốt hơn: mỗi bước nhân lên rồi mới cộng, nên **vị trí** của chữ cũng có ảnh hưởng.
    h = 0
    for c in s:
        h = (h * 31 + ord(c)) % 1_000_003
    return h
for s in ("abc", "cba", "bca"):
    print(s, cong_ma(s), tot_hon(s))  #: Cột giữa giống hệt nhau vì cùng bộ chữ. Cột cuối thì tách ra.
try:
    hash([1, 2])
except TypeError as e:  #: List sửa được nên Python không cho hash. Sửa ruột xong thì hash đổi, và món đồ thành thất lạc.
    print(e)
:::


| Cách giữ | Tìm một key | Thêm một key |
|---|---|---|
| List chưa xếp | O(n) | O(1) |
| List đã xếp | O(log n) | O(n), vì phải dời |
| Hash table | O(1) trung bình | O(1) trung bình |

"Trung bình" có điều kiện: hàm hash rải đều, và bảng không quá đầy. Nếu mọi key rơi vào một ngăn thì hash table biến thành list, tìm một key là O(n).

Cái giá: tốn thêm ô trống, key phải là thứ không đổi được, và **không có thứ tự lớn nhỏ**. Muốn hỏi "key nhỏ nhất lớn hơn x" thì hash table không giúp được, phải dùng cây hoặc dãy đã xếp.

# 4. Xem từng key rơi vào ngăn
> Hàm hash ở đây cố tình đơn giản: cộng mã của từng chữ, rồi chia lấy dư cho số ngăn.

:::thuat khoa=bang-bam
## Thêm và tìm
goi: chay(ds, tim, so_ngan)
nhap: ds = ["an", "binh", "chi", "na", "dung"] :: Các key thêm vào
nhap: tim = "na" :: Key cần tìm
nhap: so_ngan = 5 :: Số ngăn
mau: Không có key đó | tim="hoa"
mau: Mọi key cùng ngăn | ds=["abc", "acb", "bac", "bca", "cab"] | tim="cab"
mau: Chỉ một ngăn | so_ngan=1
kiem: 1 <= so_ngan <= 12 and len(ds) <= 10 :: Từ 1 tới 12 ngăn, tối đa 10 key.
ve: tu ngan | sang=k | ten=Các ngăn
bien: key, h, k
---
def bam(key):
    return sum(ord(c) for c in key)

def chay(ds, tim, so_ngan):
    ngan = [[] for _ in range(so_ngan)]  #= Tạo các ngăn rỗng  #: Có {so_ngan} ngăn rỗng.
    for key in ds:
        h = bam(key)  #= Tính hash của key  #: hash của "{key}" là {h}.
        k = h % so_ngan  #= Lấy dư cho số ngăn  #? "{key}" vào ngăn nào? | Ngăn {h % so_ngan} | Ngăn {(h + 1) % so_ngan} | Ngăn {h // so_ngan}  #: {h} chia {so_ngan} dư {k}, nên vào ngăn {k}.
        if key not in ngan[k]:
            ngan[k].append(key)  #= Đặt key vào ngăn đó  #: Ngăn {k} giờ có {len(ngan[k])} key.
    key = tim
    h = bam(key)
    k = h % so_ngan  #= Muốn tìm: tính lại đúng như trên  #: Tìm "{tim}": hash là {h}, chỉ cần mở ngăn {k}.
    for x in ngan[k]:
        if x == tim:  #= Đọc từng key trong ngăn đó  #+ so sánh  #: So với "{x}". || Đúng rồi. || Không phải, xem key tiếp theo trong ngăn.
            return True
    return False  #= Hết ngăn: không có key đó  #: Hết ngăn {k}, chắc chắn không có "{tim}". Không cần mở ngăn khác.
:::

Bấm **Mọi key cùng ngăn** rồi nhìn bộ đếm so sánh. Các từ đó cùng bộ chữ cái, cộng lại ra cùng một số. Hàm hash thật của Python trộn cả vị trí của chữ nên không mắc lỗi này.

## Khi bảng đầy dần

Số key chia cho số ngăn gọi là **độ đầy** (load factor). Độ đầy 0,5 thì trung bình mở một ngăn gặp chưa tới một key. Độ đầy 10 thì mỗi lần tìm phải đọc khoảng 10 key.

Vì vậy khi độ đầy vượt ngưỡng, bảng tạo số ngăn gấp đôi rồi **tính lại chỗ cho mọi key**, vì số chia đã đổi. Cũng như mảng động, lần đó tốn O(n) nhưng hiếm.

Dict của Python không dùng danh sách trong ngăn mà dò sang ô khác theo một quy luật cố định. Ý chính vẫn vậy: hash ra chỗ, rồi so key.

# 5. Tự viết một dict
> Có đủ ba phần: hàm hash, ngăn, và tự lớn lên.

:::code bang-bam
:::

# 6. Trong AI: tra từ điển của tokenizer
> Mỗi lần bạn gửi chữ cho LLM, có một dict được tra liên tục.

:::chay tu_dien.py
van_ban = "tôi học ai và tôi viết code ai".split()  #: `split` cắt câu thành các từ.

# Mỗi từ mới nhận một số thứ tự
tu_dien = {}  #: Hash table, từ là key.
for tu in van_ban:
    if tu not in tu_dien:  #: Một lần tra, O(1).
        tu_dien[tu] = len(tu_dien)  #: Số thứ tự tiếp theo chính là số từ đã có.

ma = [tu_dien[tu] for tu in van_ban]  #: Đổi cả câu ra số. Từ lặp lại thì ra cùng một số.
nguoc = {so: tu for tu, so in tu_dien.items()}  #: Bảng ngược, để dịch từ số về chữ.

print("Từ điển:", tu_dien)
print("Mã hóa :", ma)
print("Giải mã:", " ".join(nguoc[i] for i in ma))  #: Ra đúng câu gốc nghĩa là không mất thông tin.
:::

Tokenizer thật có từ 50 000 tới 200 000 mục. Nếu tra bằng list thì mỗi token phải dò hàng chục nghìn ô. Hash table còn dùng để bỏ tài liệu trùng khi gom dữ liệu train, và để cache câu trả lời của LLM theo prompt.

# 7. Lỗi hay gặp
> Hai lỗi này đều do quên mất quy tắc của hash.

:::hoi loi-1
In ra gì?
```
class Diem:
    def __init__(self, x):
        self.x = x
    def __eq__(self, khac):
        return self.x == khac.x
    def __hash__(self):
        return hash(self.x)

p = Diem(1)
s = {p}
p.x = 2
print(p in s)
```
- [ ] True :: Object vẫn nằm trong set, nhưng set tìm nó ở ngăn của số 2.
- [x] False :: Nó được cất vào ngăn tính từ số 1. Đổi `x` xong, hash đổi theo nên set mở nhầm ngăn. Vì vậy key phải là thứ không đổi.
- [ ] Báo TypeError :: Có `__hash__` nên Python cho phép, và không cảnh báo gì.
:::

:::hoi loi-2 tay
Bạn cần duyệt các key **theo thứ tự tăng dần** rất nhiều lần, xen kẽ với thêm key mới. Dùng dict một mình thì sao?
- [ ] Được, dict luôn tự xếp theo key nên cứ duyệt thẳng là đúng thứ tự :: Dict giữ thứ tự lúc thêm vào, không phải thứ tự lớn nhỏ.
- [x] Mỗi lần duyệt phải `sorted(d)` lại, tốn O(n log n) :: Hash làm mất thứ tự lớn nhỏ. Nếu cần thứ tự liên tục thì nghĩ tới heap, cây, hoặc module `bisect`.
- [ ] Không thể duyệt dict :: Duyệt được, chỉ là theo thứ tự thêm vào.
:::

# 8. Bài tập
> Cả ba bài đều có cách O(n²) dễ thấy và cách O(n) nhờ dict.

:::baitap chu-dau-khong-lap k-hay-gap day-lien-tiep
:::

# 9. Kiểm tra
> Đừng dùng chữ "phép thuật".

:::giaithich giai-thich
Vì sao tìm trong hash table nhanh, và khi nào thì nó chậm lại?
- Hàm hash đổi key thành một số, lấy dư ra số ngăn, rồi nhảy thẳng tới ngăn đó.
- Chỉ phải so với các key trong cùng ngăn, thường rất ít.
- Chậm khi nhiều key dồn vào một ngăn, do hàm hash rải không đều hoặc bảng quá đầy.
- Bảng tránh điều đó bằng cách tăng số ngăn và xếp lại mọi key.
:::

:::hoi kt-1 tay
Vì sao khi tăng số ngăn phải tính lại chỗ cho mọi key?
- [x] Vì số ngăn của key là hash chia lấy dư cho số ngăn, số chia đổi thì chỗ đổi :: Giữ nguyên chỗ cũ thì lần sau tìm sẽ mở nhầm ngăn.
- [ ] Vì hash của key được tính lại từ đầu với một công thức khác mỗi khi bảng to ra :: Hash không đổi, chỉ có số chia đổi.
- [ ] Để các key nằm theo thứ tự :: Hash table không giữ thứ tự lớn nhỏ.
:::
