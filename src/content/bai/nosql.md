---
title: SQL hay NoSQL
phase: 2
order: 11
summary: Key-value, document, cột rộng, đồ thị, vector. Mỗi loại đánh đổi gì, và vì sao cứ bắt đầu bằng PostgreSQL.
pattern: chọn theo câu hỏi phải trả lời
needs: [sql-join-index, he-phan-tan]
mainTask: kho-ghi-noi
lab:
  id: lsm
  title: Kho chỉ ghi nối vào cuối
  text: Mỗi lần ghi chỉ thêm một dòng. Xem lúc đọc và lúc dọn dẹp ra sao.
books:
  - "Designing Data-Intensive Applications | Martin Kleppmann, Chris Riccomini | Chương 3 và 4, mô hình dữ liệu và cách lưu trữ | So sánh các loại database mà không thiên vị cái nào. | https://dataintensive.net/"
videos:
  - "qI_g07C_Q5I | Introduction to NoSQL • Martin Fowler • GOTO 2012 | GOTO Conferences | Cả video | Cũ nhưng còn đúng: kể NoSQL sinh ra từ nhu cầu nào. | \"Không có schema\" nghĩa là schema nằm ở đâu?"
sources:
  - "Redis, Data types | https://redis.io/docs/latest/develop/data-types/ | Các kiểu dữ liệu của Redis và khi nào dùng"
  - "PostgreSQL, JSON Types | https://www.postgresql.org/docs/current/datatype-json.html | PostgreSQL cất và đánh index cho JSON được"
---

# 1. Mỗi người dùng một kiểu dữ liệu
> Người này có 3 số điện thoại, người kia không có, người nọ có thêm trường "sở thích".

:::hoi doan-1 tay
Bảng SQL có cột cố định. Cách nào giữ dữ liệu này tự nhiên nhất?
- [ ] Thêm cột sdt1, sdt2, sdt3 :: Người có 4 số thì sao?
- [x] Cất cả object JSON của mỗi người :: Đó là ý của **document database** như MongoDB. Cũng có thể tách ra bảng số điện thoại, đó là cách của SQL. Mỗi cách tiện cho một loại câu hỏi.
- [ ] Bắt mọi người có đúng một số :: Đừng bắt đời thật chiều theo database.
:::

:::hoi nhac-1 tay
Nhắc bài Hệ phân tán. Mạng giữa hai máy đứt, hệ thống vẫn trả lời bằng dữ liệu có thể đã cũ. Nó đang chọn gì?
- [ ] Đúng :: Chọn đúng thì phải từ chối trả lời.
- [x] Luôn trả lời :: Nhiều NoSQL chọn hướng này để chạy trên rất nhiều máy.
- [ ] Cả hai :: Khi mạng đứt thì không thể có cả hai.
:::

# 2. Năm loại tủ đồ
> Không có tủ nào tốt nhất. Có tủ hợp với thứ bạn cất.

| Loại | Như là | Ví dụ | Giỏi việc gì |
|---|---|---|---|
| Quan hệ | Bảng tính có luật | PostgreSQL, SQLite | Hầu hết mọi thứ, nhất là khi cần JOIN và transaction |
| Key-value | Tủ khóa có số | Redis | Cache, phiên đăng nhập, đếm. Cực nhanh |
| Document | Hồ sơ giấy, mỗi người một kiểu | MongoDB | Mỗi thứ được đọc trọn vẹn một lần |
| Cột rộng | Nhật ký khổng lồ | Cassandra | Ghi rất nhiều, chạy trên nhiều máy |
| Đồ thị | Sơ đồ quan hệ | Neo4j | Bạn của bạn của bạn |

Thêm một loại mới nổi là **vector database**: tìm thứ gần giống nhất. Phase 8 và 10 nói kỹ.

# 3. Thật ra đang đánh đổi cái gì
> SQL quyết định lúc ghi. NoSQL hoãn lại tới lúc đọc.

## Cùng một dữ liệu, hai cách cất

:::chay hai_cach_cat.py
import json
khach = [(1, "An", "Hà Nội")]  #: **Kiểu quan hệ**: mỗi loại một bảng, nối nhau bằng mã.
don = [(10, 1, "phở", 50), (11, 1, "trà", 10)]
print(sum(d[3] for d in don if d[1] == 1))  #: Hỏi gì cũng được, kể cả câu lúc thiết kế chưa nghĩ tới. Đổi lại phải ghép bảng.
ho_so = {"id": 1, "ten": "An", "noi": "Hà Nội", "don": [{"mon": "phở", "gia": 50}, {"mon": "trà", "gia": 10}]}  #: **Kiểu document**: mọi thứ về An nằm trọn trong một hồ sơ. Đọc một phát là có hết.
print(json.dumps(ho_so, ensure_ascii=False))
ho_so_2 = {"id": 2, "ten": "Bình", "sdt": "09..."}  #: Hồ sơ này không có `don`, lại có thêm `sdt`. Database không kêu gì.
for h in (ho_so, ho_so_2):
    print(h["ten"], sum(d["gia"] for d in h.get("don", [])))  #: Nhưng code đọc phải tự phòng trường hợp thiếu. Quên `.get` là lỗi, và lỗi chỉ lộ ra với một số khách.
:::

Muốn biết "món nào bán chạy nhất"? Kiểu quan hệ chỉ cần một câu `GROUP BY`. Kiểu document phải mở **mọi** hồ sơ khách ra đếm. Vì vậy câu hỏi quan trọng nhất khi chọn là: *ứng dụng sẽ hỏi dữ liệu theo những cách nào?*


**Khuôn dữ liệu.** SQL kiểm tra kiểu và ràng buộc ngay lúc ghi. Document thì nhận hết, và mọi đoạn code đọc nó phải tự lo trường nào có thể thiếu. Khuôn không biến mất, nó chuyển từ database sang code của bạn.

**Lặp lại dữ liệu.** SQL tách bảng rồi JOIN. NoSQL thường chép luôn tên khách vào từng đơn cho đọc nhanh, đổi lại phải sửa nhiều chỗ.

**Mở rộng.** Dữ liệu không cần JOIN thì chia ra nhiều máy rất dễ. Đó là lý do chính các công ty lớn dùng NoSQL.

Lời khuyên cho 95% dự án: **bắt đầu bằng PostgreSQL**. Nó có cột JSON khi cần linh hoạt, có pgvector khi cần tìm vector. Chỉ thêm thứ khác khi đo được là nó không đủ.

:::hoi vi-sao tay
App mới có 200 người dùng. Bạn chọn Cassandra "để sau này dễ mở rộng". Vấn đề là gì?
- [ ] Cassandra chưa đủ nhanh cho 200 người, nên app sẽ chậm ngay từ những ngày đầu tiên :: Nó rất nhanh, ở việc của nó.
- [x] Trả giá phức tạp ngay hôm nay cho một vấn đề có thể không bao giờ tới :: Mất JOIN, mất transaction thoải mái, thêm việc vận hành. Một máy PostgreSQL phục vụ tốt hàng triệu người dùng.
- [ ] Không có vấn đề gì :: Đây là một lỗi thiết kế rất phổ biến.
:::

# 4. Cách nhiều NoSQL ghi nhanh
> Không sửa tại chỗ. Chỉ viết thêm vào cuối.

:::thuat khoa=kho-ghi-noi
## Kho ghi nối
goi: chay(lenh)
nhap: lenh = ["a=1", "b=2", "a=3", "xóa b", "c=4", "đọc a", "dọn", "đọc b"] :: Các lệnh
mau: Ghi đè nhiều lần | lenh=["a=1", "a=2", "a=3", "a=4", "dọn", "đọc a"]
mau: Đọc thứ chưa có | lenh=["đọc x"]
kiem: 1 <= len(lenh) <= 14 :: Tối đa 14 lệnh.
ve: day [f"{k}={v}" for k, v in log] | sang=[len(log) - 1] if log else [] | ten=File log, chỉ thêm vào cuối
ve: tu muc_luc | sang=k | ten=Mục lục trong RAM: key nằm ở dòng nào
ve: chu ra | ten=Kết quả lần đọc gần nhất
---
XOA = "đã xóa"

def chay(lenh):
    log, muc_luc, ra, k = [], {}, "", None  #= File log rỗng, mục lục rỗng  #: File log rỗng.
    for x in lenh:
        if "=" in x or x.startswith("xóa "):
            k, v = x.split("=") if "=" in x else (x[4:], XOA)
            log.append((k, v))  #= Ghi hay xóa: thêm một dòng vào cuối log  #+ dòng ghi
            muc_luc[k] = len(log) - 1  #= Mục lục trỏ tới dòng mới nhất của key  #: {"Xóa cũng là ghi: thêm dấu đã xóa cho " + k if v == XOA else f"Ghi {k}={v}"} vào cuối. Dòng cũ của {k} thành rác.
        elif x.startswith("đọc "):
            k = x[4:]
            v = log[muc_luc[k]][1] if k in muc_luc else XOA  #= Đọc: tra mục lục rồi nhảy tới đúng dòng đó
            ra = f"{k} → {'không có' if v == XOA else v}"  #: Tra mục lục rồi nhảy thẳng tới dòng đó: {ra}.
        else:
            cu = len(log)
            log = [log[i] for i in sorted(muc_luc.values()) if log[i][1] != XOA]  #= Dọn: chép các dòng còn sống sang file mới
            muc_luc = {k: i for i, (k, _) in enumerate(log)}  #: Dọn dẹp: chép các dòng còn dùng sang file mới. {cu} dòng còn {len(log)}.
    return ra
:::

Ghi nối vào cuối là kiểu ghi nhanh nhất của ổ đĩa, nhớ lại bài Bộ nhớ. Cái giá là phải dọn rác định kỳ. Cassandra, RocksDB và nhiều hệ khác phát triển từ ý này, tên là LSM-tree.

# 5. Tự code: kho ghi nối
> Phải mở lại được từ file sau khi chương trình tắt.

:::code kho-ghi-noi
:::

# 6. Trong AI: chọn chỗ cất cho từng thứ
> Một chatbot thật dùng vài loại cùng lúc.

:::chay chon_kho.py
import json, sqlite3

# Một bảng SQL có cột JSON: phần cố định thì thành cột, phần thay đổi thì để trong JSON
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE tin (id INTEGER PRIMARY KEY, phien TEXT, vai TEXT, du_lieu TEXT)")  #: Cột `phien`, `vai` thì mọi tin nhắn đều có. Cột `du_lieu` cất JSON, mỗi loại tin một kiểu.
tin = [  #: Ba tin nhắn có hình dạng khác nhau.
    ("p1", "user", {"chu": "Hà Nội mấy độ?"}),
    ("p1", "assistant", {"goi_cong_cu": {"ten": "thoi_tiet", "tham_so": {"noi": "Hà Nội"}}}),
    ("p1", "tool", {"ket_qua": 19}),
]
db.executemany("INSERT INTO tin (phien, vai, du_lieu) VALUES (?, ?, ?)", [(p, v, json.dumps(d, ensure_ascii=False)) for p, v, d in tin])  #: Đổi phần thay đổi thành chuỗi JSON lúc ghi.

cau = "SELECT id, json_extract(du_lieu, '$.goi_cong_cu.ten') FROM tin WHERE json_extract(du_lieu, '$.goi_cong_cu') IS NOT NULL"  #: `json_extract` mở JSON ngay trong câu SQL. `$` là gốc, dấu chấm là đi vào trong.
print("Các lần gọi công cụ:", db.execute(cau).fetchall())  #: Lọc ra những tin có gọi công cụ, dù chúng nằm lẫn với tin khác.
:::

Lịch sử chat vào PostgreSQL. Phiên đang mở và giới hạn số lần gọi vào Redis. File gốc vào kho file như S3. Vector có thể nằm ngay trong PostgreSQL cho tới khi có vài triệu đoạn.

# 7. Lỗi hay gặp
> Tự do lúc ghi, trả giá lúc đọc.

:::hoi loi-1
Kho không kiểm tra khuôn dữ liệu. In ra gì?
```
kho = [{"ten": "An", "tuoi": 20}, {"ten": "Chi", "tuoi": "21"}]
print(sum(n["tuoi"] for n in kho))
```
- [ ] 41 :: Tuổi của Chi là chữ, không phải số.
- [x] Báo TypeError :: Ai đó ghi nhầm kiểu, kho nhận hết, và lỗi nổ ra ở một chỗ khác, vài tháng sau. Dùng Pydantic để kiểm tra trước khi ghi.
- [ ] 20 :: Python không tự bỏ qua chữ.
:::

:::hoi loi-2 tay
Dùng Redis làm nơi **duy nhất** giữ đơn hàng. Rủi ro là gì?
- [ ] Đọc chậm dần khi có nhiều đơn, vì Redis phải quét lại toàn bộ dữ liệu ở mỗi lần tìm một đơn hàng :: Redis rất nhanh.
- [x] Dữ liệu chính nằm trong RAM, mất điện có thể mất vài giây cuối hoặc nhiều hơn, tùy cấu hình :: Redis có ghi ra đĩa, nhưng hãy coi nó là cache: mất thì dựng lại được từ database chính.
- [ ] Không lưu được chuỗi :: Lưu được.
:::

# 8. Bài tập
> Tự làm những việc mà Redis và MongoDB làm giúp.

:::baitap truy-van-long kho-co-han chia-manh
:::

# 9. Kiểm tra
> Trả lời như đang tư vấn cho một nhóm bạn.

:::giaithich giai-thich
Một nhóm sinh viên làm app đặt đồ ăn hỏi nên dùng database nào. Bạn khuyên gì và vì sao?
- Bắt đầu bằng PostgreSQL vì có đơn hàng, khách, quán liên quan tới nhau, cần JOIN.
- Đơn hàng và tiền cần transaction.
- Phần linh hoạt như tùy chọn món có thể để trong cột JSON.
- Thêm Redis làm cache khi đo được là chậm, không phải từ đầu.
:::

:::hoi kt-1 tay
Cần trả lời "bạn của bạn của An thích món gì" trên 50 triệu người. Loại nào hợp?
- [ ] Key-value, vì chỉ cần tra tên An là ra ngay danh sách bạn của mọi người bạn :: Không đi theo quan hệ được.
- [x] Đồ thị, hoặc SQL với vài lần tự JOIN nếu chỉ đi 2 bước :: Càng đi nhiều bước, database đồ thị càng có lợi.
- [ ] Cột rộng :: Giỏi ghi nhiều, không giỏi đi theo quan hệ.
:::
