---
title: JOIN và index
phase: 2
order: 10
summary: Tách dữ liệu ra nhiều bảng rồi ghép lại khi cần. Và vì sao thêm một dòng CREATE INDEX làm câu hỏi nhanh gấp nghìn lần.
pattern: chuẩn hóa, ghép bằng khóa, tra index
needs: [sql, big-o]
mainTask: don-kem-ten
lab:
  id: join-index
  title: Ba cách ghép bảng
  text: Đếm số lần đọc khi ghép bằng vòng lặp lồng nhau và khi có index.
videos:
  - "-qNSXK7s7_w | Database Indexing Explained (with PostgreSQL) | Hussein Nasser | Cả video | Đo thật trên một bảng lớn, trước và sau khi có index. | Vì sao tìm bằng LIKE '%abc%' không dùng được index?"
sources:
  - "SQLite, Query Planning | https://www.sqlite.org/queryplanner.html | Cách database chọn index, có hình từng bước"
  - "Use The Index, Luke | https://use-the-index-luke.com/ | Sách miễn phí về index trong SQL, dành cho lập trình viên"
---

# 1. Khách đổi số điện thoại
> Bảng đơn hàng ghi luôn tên và số điện thoại của khách trong từng dòng.

:::hoi doan-1 tay
An có 200 đơn cũ, giờ đổi số điện thoại. Chuyện gì phải làm?
- [ ] Sửa một chỗ :: Số điện thoại đang nằm ở 200 dòng.
- [x] Sửa 200 dòng, và nếu sửa sót thì An có hai số điện thoại :: Cùng một sự thật mà ghi nhiều chỗ thì sớm muộn cũng lệch nhau. Tách khách ra một bảng riêng, đơn hàng chỉ giữ **mã khách**.
- [ ] Không phải làm gì, database tự hiểu 200 dòng đó là cùng một khách nên tự cập nhật :: Sửa được, chỉ là dễ sai.
:::

:::hoi nhac-1 tay
Nhắc bài SQL. Muốn lọc các nhóm có tổng lớn hơn 50 thì dùng gì?
- [ ] WHERE :: Lúc chạy WHERE chưa có tổng.
- [x] HAVING :: Lọc sau khi gom nhóm.
- [ ] ORDER BY :: Nó xếp thứ tự chứ không lọc.
:::

# 2. Danh bạ và nhật ký cuộc gọi
> Nhật ký chỉ ghi số. Muốn biết tên thì tra danh bạ.

**Khóa ngoại** (foreign key) là cột chứa khóa chính của bảng khác. `don.khach_id` trỏ tới `khach.id`. Ghép hai bảng lại theo khóa đó gọi là **JOIN**:

```
SELECT khach.ten, don.tien
FROM don JOIN khach ON don.khach_id = khach.id
```

- `JOIN`: chỉ giữ những cặp khớp nhau.
- `LEFT JOIN`: giữ **mọi** hàng của bảng bên trái, không khớp thì phần bên phải là NULL. Dùng khi hỏi "khách nào chưa mua gì".

# 3. Vì sao cần index
> Tìm một từ trong sách 1 000 trang không có mục lục.

## Vì sao tách ra nhiều bảng

Để tên khách ngay trong bảng đơn thì tiện, nhưng khách đổi số điện thoại là phải sửa hàng trăm dòng. Sót một dòng thì có hai số khác nhau, không biết số nào đúng. Nguyên tắc: **mỗi sự thật chỉ ghi ở một chỗ**. Khách nằm ở bảng khách, đơn chỉ ghi mã khách. Việc tách này gọi là **chuẩn hóa** (*normalization*).

JOIN là việc ghép lại lúc cần đọc:

:::chay ghep_bang.py
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE lop (id INTEGER PRIMARY KEY, ten TEXT);
CREATE TABLE sv (ten TEXT, lop_id INTEGER REFERENCES lop(id));
INSERT INTO lop VALUES (1, 'AI1'), (2, 'AI2'), (3, 'AI3');
INSERT INTO sv VALUES ('An', 1), ('Bình', 1), ('Chi', 2);
""")  #: `REFERENCES` nói rằng `lop_id` phải là mã của một lớp có thật. Lớp `AI3` chưa có ai.
print(db.execute("SELECT sv.ten, lop.ten FROM sv JOIN lop ON sv.lop_id = lop.id").fetchall())  #: Với mỗi sinh viên, tìm lớp có mã khớp. Hai bảng đều có cột `ten` nên phải ghi rõ của bảng nào.
print(db.execute("SELECT lop.ten, sv.ten FROM lop LEFT JOIN sv ON sv.lop_id = lop.id").fetchall())  #: Giữ **mọi** lớp. `AI3` không có ai nên ô tên là `None`.
print(db.execute("SELECT lop.ten, COUNT(sv.ten) FROM lop LEFT JOIN sv ON sv.lop_id = lop.id GROUP BY lop.id").fetchall())  #: `COUNT(sv.ten)` bỏ qua `NULL` nên `AI3` ra 0. Viết `COUNT(*)` thì ra 1, vì vẫn có một hàng.
:::


Không có gì giúp thì database phải đọc **cả bảng**. Index là một mục lục được xếp sẵn: tìm bằng cách đi xuống một cái cây thấp, chỉ vài lần đọc ổ đĩa dù bảng có một tỷ dòng. Đó là B-tree, giống BST nhưng mỗi nút có hàng trăm nhánh nên cây rất thấp.

**Index không miễn phí:** tốn chỗ, và mỗi lần thêm, sửa, xóa đều phải cập nhật nó. Bảng ghi nhiều đọc ít thì đừng thêm bừa.

Index trên hai cột `(khach_id, ngay)` xếp như danh bạ theo họ rồi tới tên. Tìm theo họ được, theo cả hai được, chỉ theo tên thì **không**.

:::hoi vi-sao tay
Có index trên `(khach_id, ngay)`. Câu nào **không** dùng được index này?
- [ ] `WHERE khach_id = 5` :: Dùng được, đó là cột đầu.
- [ ] `WHERE khach_id = 5 AND ngay > '2026-01-01'` :: Dùng được trọn vẹn.
- [x] `WHERE ngay > '2026-01-01'` :: Các ngày nằm rải rác trong từng khách, như tìm mọi người tên An trong danh bạ xếp theo họ.
:::

# 4. Ghép bảng, đếm số lần đọc
> Hai bảng nhỏ thôi mà đã chênh nhau nhiều.

:::thuat
## Lồng hai vòng lặp
goi: ghep(don, khach)
nhap: don = [[1, 30], [3, 10], [1, 25], [2, 40]] :: Đơn [mã khách, tiền]
nhap: khach = [[1, "an"], [2, "binh"], [3, "chi"], [4, "dung"]] :: Khách [mã, tên]
kiem: 1 <= len(don) <= 6 and 1 <= len(khach) <= 6 :: Tối đa 6 hàng mỗi bảng.
ve: bang don | cot=["khach_id", "tien"] | o=(i, 0) | ten=don
ve: bang khach | cot=["id", "ten"] | o=(j, 0) | ten=khach
ve: bang kq | cot=["ten", "tien"] | ten=Kết quả
do: don, khach = [[i, 1] for i in range(n)], [[i, "x"] for i in range(n)] | 1,2,4,8,16,32,64
---
def ghep(don, khach):
    kq, i, j = [], 0, 0
    for i, (ma, tien) in enumerate(don):
        for j, (id_, ten) in enumerate(khach):
            if id_ == ma:  #+ lần đọc  #: Đơn của khách {ma}, đọc hàng {id_} của bảng khach. || Khớp. || Không phải, đọc tiếp.
                kq.append([ten, tien])
    return kq  #: Xong sau {dem["lần đọc"]} lần đọc.
## Dựng hash table trước
goi: ghep(don, khach)
nhap: don = [[1, 30], [3, 10], [1, 25], [2, 40]] :: Đơn [mã khách, tiền]
nhap: khach = [[1, "an"], [2, "binh"], [3, "chi"], [4, "dung"]] :: Khách [mã, tên]
kiem: 1 <= len(don) <= 6 and 1 <= len(khach) <= 6 :: Tối đa 6 hàng mỗi bảng.
ve: bang don | cot=["khach_id", "tien"] | o=(i, 0) if i >= 0 else None | ten=don
ve: tu tra | sang=ma | ten=Hash table dựng từ bảng khach
ve: bang kq | cot=["ten", "tien"] | ten=Kết quả
do: don, khach = [[i, 1] for i in range(n)], [[i, "x"] for i in range(n)] | 1,2,4,8,16,32,64
---
def ghep(don, khach):
    kq, tra, i, ma = [], {}, -1, None
    for id_, ten in khach:
        tra[id_] = ten  #+ lần đọc  #: Đọc hàng {id_} của bảng khach, cất vào hash table.
    for i, (ma, tien) in enumerate(don):
        if ma in tra:  #+ lần đọc  #: Đơn của khách {ma}, tra hash table. || Ra ngay {tra[ma]}. || Không có khách này.
            kq.append([tra[ma], tien])
    return kq  #: Xong sau {dem["lần đọc"]} lần đọc.
:::

Database thật có cả hai cách này và vài cách nữa, tự chọn theo kích thước bảng và index có sẵn. Bạn hỏi nó đã chọn gì bằng `EXPLAIN QUERY PLAN`:

:::chay explain.py
import sqlite3, time
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE don (id INTEGER PRIMARY KEY, khach_id INT, tien INT)")
db.executemany("INSERT INTO don (khach_id, tien) VALUES (?, ?)", ((i % 20000, i) for i in range(200000)))  #: 200 000 đơn của 20 000 khách, mỗi khách 10 đơn.
cau = "SELECT SUM(tien) FROM don WHERE khach_id = 77"  #: Câu hỏi: khách số 77 mua tổng bao nhiêu.

def do():  #: Vừa hỏi cách làm, vừa bấm giờ 20 lần chạy.
    print("  cách làm:", db.execute("EXPLAIN QUERY PLAN " + cau).fetchone()[3])  #: Thêm `EXPLAIN QUERY PLAN` phía trước thì database **không chạy** mà chỉ nói định làm thế nào.
    t = time.perf_counter()
    for _ in range(20): db.execute(cau).fetchall()
    return time.perf_counter() - t

print("Chưa có index"); a = do()  #: Phải đọc cả 200 000 hàng để tìm ra 10 hàng.
db.execute("CREATE INDEX don_khach ON don (khach_id)")  #: Dựng mục lục theo cột `khach_id`.
print("Có index"); b = do()  #: Không sửa câu hỏi một chữ nào. Database tự thấy có mục lục và dùng.
print("Nhanh hơn trên 20 lần:", a / b > 20)  #: So hai thời gian.
:::

`SCAN` là đọc cả bảng, `SEARCH ... USING INDEX` là tra mục lục.

# 5. Tự code: đơn kèm tên khách
> Có khách chưa mua gì, họ vẫn phải xuất hiện.

:::code don-kem-ten
:::

# 6. Trong AI: lọc trước rồi mới tìm vector
> "Tìm đoạn giống câu hỏi nhất, chỉ trong tài liệu của công ty A."

:::chay loc_truoc.py
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""  #: Hai bảng: tài liệu của công ty nào, và các đoạn cắt ra từ tài liệu. `v0`, `v1` là vector hai chiều cho dễ nhìn, thật thì hàng nghìn chiều.
CREATE TABLE tai_lieu (id INTEGER PRIMARY KEY, cong_ty TEXT, ten TEXT);
CREATE TABLE doan (id INTEGER PRIMARY KEY, tai_lieu_id INT REFERENCES tai_lieu(id), chu TEXT, v0 REAL, v1 REAL);
CREATE INDEX doan_tl ON doan (tai_lieu_id);
INSERT INTO tai_lieu VALUES (1, 'A', 'Nội quy A'), (2, 'B', 'Nội quy B');
INSERT INTO doan VALUES (1, 1, 'A nghỉ 12 ngày', 0.9, 0.1), (2, 2, 'B nghỉ 20 ngày', 1.0, 0.0), (3, 1, 'A đi làm lúc 8 giờ', 0.1, 0.9);
""")
hoi = (1.0, 0.0)  #: Vector của câu hỏi "được nghỉ mấy ngày".
print(db.execute("""
SELECT doan.chu, tai_lieu.ten, doan.v0 * ? + doan.v1 * ? AS diem  #: `v0 * ? + v1 * ?` là tích vô hướng, đo độ giống nhau.
FROM doan JOIN tai_lieu ON doan.tai_lieu_id = tai_lieu.id  #: Mỗi đoạn cần biết nó thuộc tài liệu của ai.
WHERE tai_lieu.cong_ty = ?  #: Lọc theo quyền **trước**, rồi mới xếp hạng.
ORDER BY diem DESC LIMIT 1""", (*hoi, "A")).fetchone())  #: Lấy đoạn giống nhất. `*hoi` rải hai số vào hai dấu `?` đầu, `"A"` vào dấu cuối.
:::

Đoạn của công ty B có điểm cao nhất nhưng không được lấy. Quyền xem tài liệu phải nằm trong câu truy vấn, không phải trong prompt. PostgreSQL với pgvector làm đúng kiểu này ở quy mô lớn.

# 7. Lỗi hay gặp
> Đều chạy được, một cái chậm, một cái sai.

:::hoi loi-1 tay
Lấy 100 đơn, rồi trong vòng lặp gọi thêm một câu SQL cho mỗi đơn để lấy tên khách. Vấn đề là gì?
- [ ] Tên khách có thể bị gán nhầm giữa các đơn :: Kết quả vẫn đúng.
- [x] 101 lần đi về database thay vì 1 :: Gọi là lỗi N+1, rất hay gặp khi dùng ORM. Hãy JOIN, hoặc lấy tất cả khách cần thiết bằng một câu `IN (...)`.
- [ ] Tốn RAM :: RAM không phải vấn đề, thời gian đi về mới là vấn đề.
:::

:::hoi loi-2
Đếm số đơn của mỗi khách. In ra gì?
```
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("CREATE TABLE k (id, ten); CREATE TABLE d (kid); INSERT INTO k VALUES (1,'an'),(2,'chi'); INSERT INTO d VALUES (1),(1);")
print(db.execute("SELECT ten, COUNT(*) FROM k LEFT JOIN d ON d.kid = k.id GROUP BY k.id").fetchall())
```
- [ ] [('an', 2), ('chi', 0)] :: Đó là điều mong muốn, nhưng phải đếm `COUNT(d.kid)`.
- [x] [('an', 2), ('chi', 1)] :: LEFT JOIN tạo cho chi một hàng toàn NULL, và `COUNT(*)` đếm cả hàng đó. `COUNT(cột)` thì bỏ qua NULL.
- [ ] [('an', 2)] :: Đó là JOIN thường, chi bị loại.
:::

# 8. Bài tập
> Vẽ hai bảng và các mũi tên ra giấy trước.

:::baitap khach-chua-mua ban-chay-cung chon-index
:::

# 9. Kiểm tra
> Nối lại với Big O.

:::giaithich giai-thich
Index giúp tìm nhanh hơn bằng cách nào, và cái giá là gì?
- Index là một bản sao đã xếp thứ tự của cột cần tìm, kèm chỗ của hàng.
- Đi xuống cây chỉ tốn khoảng log n bước thay vì đọc cả n hàng.
- Mỗi lần thêm hoặc sửa hàng phải cập nhật cả index, nên ghi chậm hơn.
- Index còn tốn thêm chỗ trên ổ đĩa.
:::

:::hoi kt-1 tay
Muốn liệt kê **mọi** nhân viên, kể cả người chưa thuộc phòng nào, kèm tên phòng nếu có. Dùng gì?
- [ ] `nhan_vien JOIN phong` :: Người chưa có phòng sẽ biến mất.
- [x] `nhan_vien LEFT JOIN phong` :: Giữ mọi hàng bên trái, cột tên phòng là NULL nếu không có.
- [ ] `phong LEFT JOIN nhan_vien` :: Giữ mọi phòng, chứ không giữ mọi nhân viên.
:::
