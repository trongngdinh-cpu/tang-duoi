---
title: Dict và set
phase: 1
order: 8
summary: Tra một key trong một triệu key mà không phải tìm. Bên dưới là hash table.
pattern: hash map, đếm tần suất
needs: [list-tuple]
mainTask: dem-tu
videos:
  - id: daefaLgNkw0
    title: "Python Tutorial for Beginners 5: Dictionaries - Working with Key-Value Pairs"
    range: Dài 9:59, xem cả video
    why: Ngắn, đủ get, update, items và cách lặp qua dict.
    ask: d["x"] và d.get("x") khác nhau khi không có key "x" ra sao?
pcc: Chương 6, dictionaries | Phần dict lồng trong list rất giống dữ liệu JSON sau này.
sources:
  - title: Data Structures, mục Dictionaries và Sets
    url: https://docs.python.org/3/tutorial/datastructures.html
    note: Key phải là thứ không sửa được, dict giữ thứ tự thêm vào
    checked: "2026-12-22"
---

# 1. Tìm một người trong danh bạ
> Một triệu người. Cách nào nhanh?

:::hoi doan-1 tay
Bạn có một triệu cái tên và phải kiểm tra 10.000 lần xem một tên có trong đó không. `ten in ds` với `ds` là **list** và `ten in s` với `s` là **set** khác nhau ra sao?
- [ ] Như nhau, vì cùng là `in` :: Viết giống nhau nhưng bên dưới làm việc khác hẳn. List phải nhìn từng phần tử.
- [ ] Set nhanh hơn khoảng 2 lần, vì nó bỏ bớt các phần tử trùng nhau trước khi tìm :: Khoảng cách lớn hơn thế rất nhiều, và càng nhiều phần tử thì càng xa.
- [x] List nhìn tới một triệu phần tử mỗi lần, set chỉ nhìn vài chỗ :: Set tính ra chỗ cần nhìn từ chính giá trị, nên gần như không phụ thuộc số phần tử. Bước 6 cho bạn tự đo.
:::

:::hoi nhac-1
Nhắc bài list. In ra gì?
```
a = [1, 2, 3]
b = a[:]
b.append(4)
print(len(a))
```
- [x] 3 :: Slice `a[:]` tạo list mới nên `a` không bị ảnh hưởng.
- [ ] 4 :: Sẽ ra 4 nếu viết `b = a`. Có `[:]` thì `b` là một list khác.
- [ ] 7 :: `append` thêm một phần tử, và nó thêm vào `b`.
:::

# 2. Tủ gửi đồ có số
> Không tìm tủ, mà tính ra số tủ.

Hãy tưởng tượng phòng gửi đồ có 8 tủ. Quy tắc: lấy tên bạn, cộng các chữ cái theo một công thức, ra một số từ 0 đến 7. Gửi ở tủ đó. Lúc lấy lại, tính đúng công thức đó là biết ngay tủ nào, không cần mở từng tủ.

Công thức đó gọi là **hash**. Dict và set của Python làm đúng như vậy, giống `unordered_map` và `unordered_set` của C++.

- **dict** cất cặp key và value: `{"An": 8, "Bình": 6}`
- **set** chỉ cất key, không có value: `{"An", "Bình"}`. Nhờ vậy không có phần tử trùng.

# 3. Vì sao key phải là thứ không sửa được
> Đổi tên rồi thì tìm sai tủ.

Bạn gửi đồ dưới tên "An", vào tủ 3. Sau đó bạn đổi tên thành "Ân". Tính lại công thức ra tủ 5, mở ra không thấy gì. Đồ vẫn ở tủ 3 mà không ai tìm ra.

Vì thế Python chỉ cho dùng làm key những thứ không sửa được: số, string, tuple chứa toàn thứ không sửa được. Dùng list làm key sẽ báo lỗi ngay.

| Thao tác | list | dict, set |
|---|---|---|
| Có x không? | Nhìn từng phần tử | Gần như ngay lập tức |
| Thêm | Nhanh ở cuối | Nhanh |
| Giữ thứ tự | Có | dict giữ thứ tự thêm vào, set thì không |
| Phần tử trùng | Được | Key không trùng |

## Hash table hoạt động từng bước

Viết `d["An"] = 8`, bên trong diễn ra thế này:

1. **Băm** (*hash*): `hash("An")` biến key thành một số nguyên rất lớn. Cùng một key trong cùng lần chạy thì luôn ra cùng một số.
2. **Tìm ô**: lấy số đó chia dư cho số ô đang có. Có 8 ô thì ra một số từ 0 tới 7.
3. **Đặt vào ô** đó cả key lẫn value.

Khi đọc `d["An"]`, làm lại đúng bước 1 và 2 là tới thẳng ô, không phải nhìn các ô khác. Đó là lý do tra dict có một triệu key cũng nhanh như có mười key.

**Hai key vào cùng một ô thì sao?** Gọi là **đụng độ** (*collision*), và nó chắc chắn xảy ra. Python thử ô khác theo một quy tắc cố định. Vì vậy mỗi ô phải giữ cả key: lúc tìm, nó so key trong ô với key bạn hỏi, đúng mới lấy. Khi bảng đầy khoảng hai phần ba, Python tạo bảng lớn hơn rồi xếp lại, để đụng độ không quá nhiều.

## Các thao tác hay dùng

:::chay thao_tac_dict.py
tuoi = {"An": 20, "Bình": 21}  #: Ngoặc nhọn, mỗi món là `key: value`.
print(tuoi["An"])  #: Tra theo key. Key không có thì báo `KeyError`.
print(tuoi.get("Chi"))  #: `get` thì không báo lỗi, chỉ trả về `None`.
print(tuoi.get("Chi", 0))  #: Hoặc trả về giá trị bạn chọn.
tuoi["Chi"] = 19  #: Key chưa có thì thêm mới. Có rồi thì ghi đè. Cùng một cách viết.
if "An" in tuoi:  #: `in` trên dict hỏi về **key**, không hỏi value.
    del tuoi["An"]  #: Xóa cả cặp.
for ten, t in tuoi.items():  #: `.items()` đưa ra từng cặp, tách luôn thành hai tên.
    print(ten, t)
print({1, 2, 2, 3} & {2, 3, 4})  #: Hai set, `&` lấy phần chung. Số 2 viết hai lần nhưng set chỉ giữ một.
:::

**Lưu ý:** `{}` là dict rỗng. Set rỗng phải viết `set()`.

# 4. Xem dict lớn dần
> Chương trình đầu là mẫu đếm, bạn sẽ dùng lại cả trăm lần.

:::lab
## Đếm
dem = {}
for c in "aba":
    dem[c] = dem.get(c, 0) + 1
print(dem)
? 3.3 dem | {'a': 1, 'b': 1} | {'a': 1, 'b': 1, 'a': 1}
## Ghi đè
gia = {"trà": 20}
gia["sữa"] = 25
gia["trà"] = 22
print(len(gia))
? 4 | 3 | 1
## Dict chứa list
lop = {}
lop["AI"] = []
lop["AI"].append("An")
lop["AI"].append("Bình")
print(lop)
? 5 | {'AI': []} | {'AI': 'Bình'}
## Set
a = {1, 2, 3}
b = {3, 4}
chung = a & b
tat_ca = a | b
print(chung, len(tat_ca))
? 5 | {3} 5 | {1, 2, 3, 4} 4
:::

`d.get(k, 0)` nghĩa là "lấy value của k, không có thì cho tôi 0". Lặp qua dict: `for k in d` đi qua key, `for k, v in d.items()` đi qua cả cặp.

Với set: `&` là phần chung, `|` là gộp, `-` là phần có ở trái mà không có ở phải.

# 5. Tự code: đếm từ
> Bước đầu tiên của mọi bài xử lý chữ.

:::code dem-tu
:::

# 6. Trong AI: từ điển của tokenizer
> LLM không đọc chữ, nó đọc số. Dict làm việc đổi qua lại.

:::chay tu_dien.py
import time  #: Để đo thời gian ở phần cuối.

van_ban = "con mèo ngủ con chó sủa con mèo kêu"  #: Văn bản mẫu.

ma = {}  #: Từ điển từ chữ sang số, bắt đầu rỗng.
for tu in van_ban.split():  #: `.split()` cắt chuỗi ở các khoảng trắng, ra list các từ.
    if tu not in ma:  #: Chỉ xử lý từ gặp lần đầu.
        ma[tu] = len(ma)  #: `len(ma)` là số từ đã có: 0, 1, 2... Từ mới nhận đúng số tiếp theo, không cần biến đếm riêng.
print(ma)

so = [ma[tu] for tu in "con chó kêu".split()]  #: Với mỗi từ trong câu mới, tra ra số. Kết quả là list số, thứ mà model thật sự nhận vào.
nguoc = {v: k for k, v in ma.items()}  #: Lật từ điển: số thành key, chữ thành value. Cần nó để đổi câu trả lời của model từ số về chữ.
print(so, "->", " ".join(nguoc[i] for i in so))  #: `" ".join(...)` ghép các từ lại, chèn khoảng trắng ở giữa.

# Đo chuyện ở bước 1
n = 200_000  #: Đủ lớn để thấy khác biệt.
ds, tap = list(range(n)), set(range(n))  #: Cùng 200 000 số, một bên là list, một bên là set.
for ten, noi in [("list", ds), ("set ", tap)]:  #: Đo hai kiểu bằng cùng một đoạn code, để so cho công bằng.
    t = time.perf_counter()
    for _ in range(50):  #: Làm 50 lần cho dễ đo. Tên `_` nghĩa là "tôi không dùng tới số thứ tự này".
        (n - 1) in noi  #: Tìm phần tử **cuối**, trường hợp xấu nhất của list: phải nhìn cả 200 000 ô. Set thì tính ra ô rồi tới thẳng.
    print(f"{ten}: {(time.perf_counter() - t) * 1000:.2f} ms cho 50 lần tìm")
:::

Tokenizer thật cắt chữ khéo hơn (Phase 7 sẽ tự viết), nhưng phần đổi token sang số vẫn là một dict như trên.

# 7. Lỗi hay gặp
> KeyError sẽ là lỗi bạn gặp nhiều nhất với dict.

:::hoi loi-1
In ra gì?
```
d = {"a": 1}
print(d["b"])
```
- [ ] None :: `d.get("b")` mới trả về None. Dùng ngoặc vuông mà không có key thì báo lỗi.
- [x] Báo KeyError :: Khác với C++: `map[key]` tự tạo phần tử mới, còn Python thì dừng lại. Dùng `.get` hoặc kiểm tra bằng `in` trước.
- [ ] 0 :: Đó là cách `unordered_map<string, int>` của C++ làm.
:::

:::hoi loi-2
In ra gì?
```
s = {}
s["x"] = 1
print(type(s).__name__)
```
- [ ] set :: Muốn set rỗng phải viết `set()`. Cặp ngoặc nhọn rỗng luôn là dict.
- [x] dict :: `{}` là dict rỗng. `{1, 2}` mới là set.
- [ ] Báo lỗi :: `{}` là dict nên gán key bình thường.
:::

:::hoi loi-3
In ra gì?
```
d = {[1, 2]: "a"}
print(d)
```
- [ ] {[1, 2]: 'a'} :: List sửa được nên không làm key được.
- [x] Báo TypeError :: Thông báo là "unhashable type: 'list'". Đổi sang tuple: `{(1, 2): "a"}`.
- [ ] {} :: Python không bỏ qua, nó dừng lại.
:::

# 8. Bài tập
> Two Sum là bài số 1 trên LeetCode.

:::baitap phan-chung cung-mon two-sum nhom-dao-chu
:::

# 9. Kiểm tra
> Dùng hình ảnh tủ gửi đồ nếu thấy dễ hơn.

:::giaithich giai-thich
Vì sao tìm một key trong dict gần như không chậm đi khi dict lớn gấp nghìn lần?
- Từ key tính ra một số bằng hàm hash.
- Số đó cho biết chỗ cất, nên tới thẳng đó thay vì tìm lần lượt.
- Hai key có thể rơi vào cùng chỗ, khi đó phải nhìn thêm vài ô.
- Dict tự nới rộng khi gần đầy để chuyện trùng chỗ hiếm xảy ra.
:::

:::hoi kt-1
In ra gì?
```
a = [3, 1, 3, 2, 1]
print(len(set(a)))
```
- [ ] 5 :: Set bỏ các giá trị trùng.
- [x] 3 :: Còn lại 1, 2 và 3. Đây là cách nhanh nhất để đếm số giá trị khác nhau.
- [ ] 2 :: Số 2 chỉ xuất hiện một lần nhưng vẫn được tính.
:::
