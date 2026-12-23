---
title: Database và SQL
phase: 2
order: 9
summary: Nói cho máy biết bạn muốn gì, không phải làm thế nào. Lọc, gom nhóm, và vì sao không bao giờ ghép chuỗi vào câu SQL.
pattern: lọc rồi gom rồi xếp, truyền tham số
needs: [file-json, dict-set]
mainTask: top-nguoi-dung
lab:
  id: sql
  title: Câu SELECT chạy thế nào
  text: Từng dòng đi qua WHERE, GROUP BY, HAVING, ORDER BY theo đúng thứ tự thật.
videos:
  - "HXV3zeQKqGY | SQL Tutorial - Full Database Course for Beginners | freeCodeCamp.org | Chỉ xem phần Tables & Keys và SQL Basics | Giải thích khóa chính bằng bảng nhân viên, dễ hiểu. | Khóa chính khác một cột bình thường ở điểm nào?"
sources:
  - "SQLite, SELECT | https://www.sqlite.org/lang_select.html | Thứ tự xử lý của một câu SELECT"
  - "Python sqlite3 | https://docs.python.org/3/library/sqlite3.html | Dấu ? để truyền tham số, tránh SQL injection"
---

# 1. Dữ liệu nằm trong file JSON
> 5 triệu đơn hàng trong một file `don.jsonl`. Tìm các đơn của khách số 42.

:::hoi doan-1 tay
Dùng cách đã học ở bài File và JSON thì phải làm gì?
- [x] Đọc cả 5 triệu dòng, dòng nào của khách 42 thì giữ :: Mỗi câu hỏi là một lần đọc hết file. Và nếu hai chương trình cùng ghi vào file thì sao? Database sinh ra để lo những việc này.
- [ ] Nhảy thẳng tới dòng 42 :: Số khách không phải số dòng.
- [ ] Binary Search trong file :: File xếp theo thời gian, không xếp theo khách.
:::

:::hoi nhac-1
Nhắc bài dict. In ra gì?
```
don = [("an", 5), ("binh", 2), ("an", 1)]
tong = {}
for ten, tien in don:
    tong[ten] = tong.get(ten, 0) + tien
print(tong)
```
- [x] {'an': 6, 'binh': 2} :: Đi một lượt, gom theo tên. SQL viết việc này trong một dòng: `GROUP BY ten`.
- [ ] {'an': 1, 'binh': 2} :: Lần sau cộng dồn chứ không ghi đè.
- [ ] {'an': 5, 'binh': 2} :: Đơn thứ ba cũng của an.
:::

# 2. Gọi món thay vì vào bếp
> Bạn nói "một phở bò không hành". Bạn không chỉ cho đầu bếp cách cầm dao.

Trong Python bạn viết **cách làm**: vòng lặp, biến tạm, if. Trong SQL bạn viết **thứ mình muốn**, còn database tự chọn cách làm. Nhờ vậy nó có thể đổi sang cách nhanh hơn mà bạn không phải sửa câu hỏi.

Dữ liệu nằm trong các **bảng**. Mỗi hàng là một thứ, mỗi cột là một thuộc tính có kiểu rõ ràng. Một cột làm **khóa chính** (primary key): không trùng, không trống, dùng để chỉ đúng một hàng.

```
don(id INTEGER PRIMARY KEY, khach TEXT, mon TEXT, tien INTEGER)
```

# 3. Database lo giúp những gì
> Bốn chữ cái ACID, nói bằng lời thường.

- **Tất cả hoặc không gì cả** (atomic): chuyển tiền gồm trừ và cộng. Mất điện ở giữa thì như chưa hề xảy ra.
- **Luôn đúng luật** (consistent): cột khai báo không được trống thì không bao giờ trống.
- **Không giẫm chân nhau** (isolated): hai người cùng sửa thì kết quả như thể lần lượt từng người. Nhớ bài race condition.
- **Đã báo xong là còn mãi** (durable): ghi vào ổ đĩa rồi mới trả lời.

Nhóm lệnh đi cùng nhau gọi là một **transaction**. File JSON không cho bạn điều nào trong bốn điều trên.

:::hoi vi-sao tay
Khi nào thì file JSON vẫn đủ tốt?
- [x] Dữ liệu nhỏ, một chương trình dùng, đọc hết một lần :: File cấu hình, kết quả một lần chạy. Đừng dựng database chỉ để cho có.
- [ ] Khi có nhiều người cùng ghi vào một lúc, vì JSON không cần khóa :: Đó là lúc file hỏng nhanh nhất.
- [ ] Không bao giờ :: Công cụ nào cũng có chỗ của nó.
:::

## Bảng, hàng, cột, và kiểu

:::chay bang_dau_tien.py
import sqlite3
db = sqlite3.connect(":memory:")  #: Mở một database nằm trong bộ nhớ, tắt chương trình là mất. Thay bằng tên file thì nó được giữ lại.
db.execute("CREATE TABLE sach (id INTEGER PRIMARY KEY, ten TEXT NOT NULL, gia INTEGER CHECK (gia >= 0))")  #: Khai báo khuôn: tên cột, kiểu, và **luật**. `NOT NULL` là không được bỏ trống. `CHECK` là điều kiện phải đúng.
db.execute("INSERT INTO sach (ten, gia) VALUES (?, ?)", ("Số đỏ", 90))  #: Thêm một hàng. Dấu `?` là chỗ trống, giá trị đưa riêng ở phía sau. Không ghi `id` thì database tự đánh số.
db.execute("INSERT INTO sach (ten, gia) VALUES (?, ?)", ("Chí Phèo", 60))
print(db.execute("SELECT * FROM sach").fetchall())  #: `*` là mọi cột. `fetchall` lấy hết kết quả thành list các tuple.
db.execute("UPDATE sach SET gia = gia + 10 WHERE ten = ?", ("Chí Phèo",))  #: Sửa những hàng thỏa điều kiện. **Quên `WHERE` là sửa cả bảng.**
print(db.execute("SELECT ten, gia FROM sach WHERE gia < 80").fetchall())
try:
    db.execute("INSERT INTO sach (ten, gia) VALUES (?, ?)", ("Sai", -5))
except sqlite3.IntegrityError as e:  #: Vi phạm luật thì database từ chối, dù code của ai gọi tới.
    print("bị từ chối:", e)
:::

## Vì sao phải dùng dấu `?`

Ghép chữ của người dùng thẳng vào câu SQL là lỗ hổng bảo mật nổi tiếng nhất, tên là **SQL injection**. Người ta nhập tên là `x'; DROP TABLE sach; --` thì câu lệnh của bạn thành hai câu, câu sau xóa cả bảng. Với `?`, database nhận câu lệnh và dữ liệu **riêng nhau**, nên dữ liệu không bao giờ biến thành lệnh.

# 4. Một câu SELECT chạy theo thứ tự nào
> Viết `SELECT` đầu tiên, nhưng nó chạy gần cuối cùng.

```
SELECT khach, SUM(tien) AS tong
FROM don
WHERE tien >= 20
GROUP BY khach
HAVING tong >= 50
ORDER BY tong DESC
LIMIT 2
```

:::thuat
## Từng bước của câu trên
goi: chay(don, 20, 50)
nhap: don = [["an", 30], ["binh", 10], ["chi", 25], ["an", 40], ["chi", 15], ["dung", 90], ["chi", 35]] :: Các đơn [khách, tiền]
mau: Ai cũng mua ít | don=[["an", 5], ["binh", 25]]
kiem: 1 <= len(don) <= 9 :: Tối đa 9 đơn.
ve: bang don | cot=["khach", "tien"] | o=(i, 0) if i >= 0 else None | ten=Bảng don
ve: tu nhom | sang=k | ten=Sau GROUP BY
ve: bang kq | cot=["khach", "tong"] | ten=Kết quả
---
def chay(don, tien_it_nhat, tong_it_nhat):
    kq, nhom, i, k = [], {}, -1, None
    for i, (k, tien) in enumerate(don):
        if tien >= tien_it_nhat:  #: WHERE: đơn của {k}, {tien}. || Đủ từ {tien_it_nhat} trở lên. || Bị loại ngay, không vào nhóm nào.
            nhom.setdefault(k, []).append(tien)  #: GROUP BY: xếp vào nhóm của {k}.
    i = -1
    for k, ds in nhom.items():
        if sum(ds) >= tong_it_nhat:  #: SUM và HAVING: nhóm {k} có tổng {sum(ds)}. || Giữ lại. || Dưới {tong_it_nhat}, loại cả nhóm.
            kq.append([k, sum(ds)])
    kq = sorted(kq, key=lambda r: -r[1])  #: ORDER BY: xếp theo tổng giảm dần.
    kq = kq[:2]  #: LIMIT: lấy tối đa 2 hàng.
    return kq
:::

**WHERE** lọc từng hàng, trước khi gom. **HAVING** lọc từng nhóm, sau khi gom. Vì vậy không viết `WHERE SUM(tien) > 50` được: lúc đó chưa có tổng nào.

Giờ chạy SQL thật. SQLite nằm sẵn trong Python, và chạy được ngay ở đây:

:::chay select.py
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE don (id INTEGER PRIMARY KEY, khach TEXT, tien INTEGER)")  #: Tạo bảng đơn hàng.
db.executemany("INSERT INTO don (khach, tien) VALUES (?, ?)",  #: Chạy một câu lệnh cho nhiều bộ dữ liệu.
               [("an", 30), ("binh", 10), ("chi", 25), ("an", 40), ("chi", 15), ("dung", 90), ("chi", 35)])

cau = """  #: Ba dấu nháy để viết chuỗi nhiều dòng.
SELECT khach, SUM(tien) AS tong, COUNT(*) AS so_don  #: Chạy gần cuối: chọn cột nào để hiện. `AS` đặt tên cho cột tính ra.
FROM don WHERE tien >= ?  #: Chạy đầu tiên: lấy bảng, lọc từng hàng.
GROUP BY khach HAVING tong >= ?  #: Gom các hàng cùng khách, rồi `HAVING` lọc theo nhóm.
ORDER BY tong DESC LIMIT 2  #: Xếp rồi cắt lấy 2 dòng đầu. `DESC` là giảm dần.
"""
for hang in db.execute(cau, (20, 50)):  #: Hai số trong tuple lần lượt điền vào hai dấu `?`.
    print(hang)
:::

Sửa câu trên rồi chạy lại: bỏ `WHERE`, đổi `DESC` thành `ASC`, thêm `AVG(tien)`.

# 5. Tự code: ai tiêu nhiều nhất
> Hàm nhận kết nối `db`, trả về các hàng.

:::code top-nguoi-dung
:::

# 6. Trong AI: LLM viết SQL cho bạn
> Người dùng hỏi bằng tiếng Việt, LLM viết câu SELECT, chương trình chạy. Tiện và nguy hiểm.

:::chay text_to_sql.py
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("CREATE TABLE don (khach TEXT, tien INT); INSERT INTO don VALUES ('an', 30), ('chi', 25);")  #: Chạy nhiều câu lệnh một lúc, để dựng dữ liệu mẫu.

CHO_PHEP = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION}  #: Danh sách **được phép**: chọn, đọc cột, gọi hàm. Mọi thứ khác bị cấm.
db.set_authorizer(lambda viec, *_: sqlite3.SQLITE_OK if viec in CHO_PHEP else sqlite3.SQLITE_DENY)  #: Trước mỗi hành động, SQLite gọi hàm này để hỏi "cho không?". `*_` là nhận mọi tham số còn lại mà không dùng.

for cau in ["SELECT SUM(tien) FROM don", "DROP TABLE don"]:  #: Một câu hiền, một câu phá.
    try:
        print(cau, "→", db.execute(cau).fetchall())  #: Câu đầu qua, câu sau bị database chặn ngay từ lúc phân tích.
    except sqlite3.DatabaseError as e:
        print(cau, "→ bị chặn:", e)
:::

Đừng tìm chữ `DROP` trong câu rồi chặn, vì có muôn cách lách. Hãy để **database** chỉ cho quyền đọc. Đây là nguyên tắc sẽ gặp lại khi làm agent: giới hạn quyền của công cụ, đừng trông chờ vào sự ngoan ngoãn của model.

# 7. Lỗi hay gặp
> Lỗi đầu tiên đã làm lộ dữ liệu của hàng triệu người.

:::hoi loi-1
In ra gì?
```
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("CREATE TABLE nguoi (ten, luong); INSERT INTO nguoi VALUES ('an', 10), ('binh', 20);")
ten = "x' OR '1'='1"
print(len(db.execute(f"SELECT * FROM nguoi WHERE ten = '{ten}'").fetchall()))
```
- [ ] 0 :: Không có ai tên như vậy, nhưng dấu nháy trong tên đã thoát ra khỏi chuỗi.
- [x] 2 :: Câu SQL thành `ten = 'x' OR '1'='1'`, luôn đúng, nên lộ cả bảng. Đây là **SQL injection**. Luôn dùng `?`: `db.execute("... WHERE ten = ?", (ten,))`.
- [ ] Báo lỗi cú pháp :: Câu đó hoàn toàn hợp lệ.
:::

:::hoi loi-2
Trong SQL, `NULL` nghĩa là không biết. In ra gì?
```
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("CREATE TABLE t (x INT); INSERT INTO t VALUES (1), (NULL), (3);")
print(db.execute("SELECT COUNT(*) FROM t WHERE x != 1").fetchone()[0])
```
- [ ] 2 :: `NULL != 1` không phải là đúng, cũng không phải là sai. Nó là NULL, nên hàng đó bị loại.
- [x] 1 :: Chỉ có 3. Muốn giữ cả hàng trống thì viết `x != 1 OR x IS NULL`.
- [ ] 3 :: Hàng có số 1 bị loại.
:::

# 8. Bài tập
> Thử câu SQL trong ô chạy thử ở bước 4 trước khi nộp.

:::baitap tim-an-toan thong-ke-ngay chuyen-khoan-transaction
:::

# 9. Kiểm tra
> Giải thích thứ tự, đừng chỉ thuộc cú pháp.

:::giaithich giai-thich
`WHERE` và `HAVING` khác nhau thế nào? Cho một ví dụ mỗi loại.
- WHERE lọc từng hàng trước khi gom nhóm, ví dụ chỉ tính đơn từ 20 nghìn trở lên.
- HAVING lọc từng nhóm sau khi đã tính tổng, ví dụ chỉ giữ khách có tổng từ 50 nghìn.
- Điều kiện về SUM, COUNT phải nằm ở HAVING vì lúc chạy WHERE chưa có các con số đó.
:::

:::hoi kt-1 tay
Vì sao phải dùng `?` thay vì f-string khi đưa dữ liệu vào câu SQL?
- [ ] Cho code ngắn hơn :: Ngắn hay dài không quan trọng ở đây.
- [x] Để database luôn coi nó là dữ liệu, không bao giờ là một phần của câu lệnh :: Dù người dùng gõ gì, nó cũng chỉ là một chuỗi.
- [ ] Vì f-string không chạy được với SQL, database sẽ báo lỗi cú pháp ngay khi nhận câu lệnh :: Vẫn chạy, và đó là vấn đề.
:::
