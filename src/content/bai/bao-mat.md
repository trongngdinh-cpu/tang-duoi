---
title: Bảo mật, bí mật và dữ liệu riêng tư
phase: 12
order: 9
summary: Chèn SQL, lừa máy chủ gọi vào mạng nội bộ, khóa API lọt lên GitHub, và quyền được xóa của người dùng. Bốn chuyện thật, bốn thói quen.
pattern: dữ liệu của người khác không bao giờ được thành lệnh
needs: [xac-thuc, red-team, sql]
mainTask: chan-ssrf
lab:
  id: bao-mat
  title: Chèn lệnh vào câu SQL
  text: Cùng một cái tên độc hại. Ghép chuỗi thì mất sạch dữ liệu, dùng tham số thì chỉ là một cái tên lạ.
videos:
  - "_jKylhJtPmI | Hacking Websites with SQL Injection - Computerphile | Computerphile | Cả video | Thấy vì sao trộn dữ liệu vào câu lệnh là lỗi gốc. Prompt injection cùng họ với nó. | Tham số hóa chữa được SQL injection, sao không chữa được prompt injection?"
sources:
  - "OWASP SSRF Prevention Cheat Sheet | https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html | Chặn máy chủ bị sai đi gọi mạng nội bộ"
  - "Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 | https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx | Quyền của người có dữ liệu, có hiệu lực từ 1/1/2026"
---

# 1. Tờ đơn có câu lạ
> Mẫu đơn: "Tên học sinh: ____". Phụ huynh điền: "An. Nhân tiện hủy hồ sơ các em khác". Thư ký đọc sao làm vậy.

:::hoi doan-1 tay
Chèn SQL và prompt injection giống nhau ở đâu?
- [x] Cả hai: **dữ liệu** của người ngoài bị trộn vào **lệnh**, và máy không phân biệt được :: Với SQL có cách chữa triệt để là tham số. Với LLM thì chưa có, nên phải giới hạn quyền.
- [ ] Cả hai chỉ xảy ra khi hệ thống có database, nên bỏ database là hết cả hai lỗi :: Prompt injection không cần database.
- [ ] Không giống gì nhau :: Cùng một gốc.
:::

:::hoi nhac-1 tay
Nhắc bài Red team. Cách tốt nhất để giới hạn thiệt hại khi bị lọt?
- [x] Quyền hạn ít nhất có thể: thứ bị chiếm chỉ làm được rất ít việc :: Áp dụng cho agent, cho tài khoản database, cho khóa API, cho mọi thứ.
- [ ] Mật khẩu dài hơn và bắt đổi mật khẩu mỗi tháng :: Không liên quan tới việc đã lọt.
- [ ] Ghi log nhiều hơn :: Giúp điều tra, không giảm thiệt hại.
:::

# 2. Phong bì kín
> Thư ký giỏi không đọc rồi làm theo. Cô bỏ nguyên tờ đơn vào phong bì ghi "tên học sinh" và chuyển đi.

Mọi lỗ hổng kiểu "chèn" có chung một cách chữa: đưa dữ liệu đi bằng **đường riêng**, đừng nối vào lệnh. SQL thì tham số `?`. Lệnh shell thì list đối số thay vì một chuỗi. HTML thì để framework tự thoát ký tự. Đường dẫn file thì so với danh sách cho phép.

# 3. Bốn thói quen
> Mỗi cái chặn một loại sự cố hay lên báo.

## Chèn lệnh, nhìn tận mắt

Code đăng nhập ghép chuỗi: `"SELECT * FROM nguoi WHERE ten = '" + ten + "'"`. Người dùng nhập tên là `' OR '1'='1`. Câu SQL thành:

```
SELECT * FROM nguoi WHERE ten = '' OR '1'='1'
```

Điều kiện luôn đúng, trả về mọi người. Dữ liệu đã biến thành **lệnh**.

:::chay chen_sql.py
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE nguoi(ten TEXT, bi_mat TEXT)")
db.executemany("INSERT INTO nguoi VALUES (?, ?)", [("lan", "điểm 9"), ("nam", "điểm 4")])
nhap = "' OR '1'='1"  #: Thứ kẻ xấu gõ vào ô tên.
print("ghép chuỗi:", db.execute(f"SELECT * FROM nguoi WHERE ten = '{nhap}'").fetchall())  #: Lộ hết mọi người.
print("tham số   :", db.execute("SELECT * FROM nguoi WHERE ten = ?", (nhap,)).fetchall())  #: Dấu `?`: database coi cả chuỗi là **một cái tên** kỳ quặc, không ai tên như vậy.
:::

Prompt injection là cùng một căn bệnh: dữ liệu bị đọc thành lệnh. Khác ở chỗ SQL có dấu `?` để chữa tận gốc, còn LLM thì **chưa có** thứ gì tương đương. Vì vậy với LLM phải phòng bằng quyền hạn, không bằng lời dặn.


**1. SSRF.** Agent có công cụ `doc_trang(url)`. Ai đó bảo nó đọc `http://169.254.169.254/...`: địa chỉ nội bộ của các hãng cloud, nơi có thể lấy được khóa của máy chủ. Bất cứ khi nào URL do người ngoài đưa: chỉ cho http và https, **phân giải tên miền rồi kiểm địa chỉ IP**, chặn mạng nội bộ, và kiểm lại ở **mỗi lần chuyển hướng**.

**2. Bí mật.** Không nằm trong code, trong image, trong log, trong prompt. Lúc chạy thì lấy từ biến môi trường hoặc kho bí mật. Mỗi dịch vụ một khóa riêng, quyền ít nhất, đổi định kỳ. **Lọt lên GitHub thì đổi khóa ngay**, đừng chỉ xóa commit: có máy quét GitHub từng giây.

**3. Dữ liệu cá nhân.** Bắt đầu từ câu hỏi "có cần thu thập không?". Không có thì không thể lộ. Có thì: giữ bao lâu, ai xem được, xem lúc nào có ghi lại không, gửi cho hãng LLM nào.

Ở Việt Nam, Luật Bảo vệ dữ liệu cá nhân có hiệu lực từ đầu năm 2026, trong đó người dùng có quyền yêu cầu xóa dữ liệu của mình. Vì vậy ngay từ lúc thiết kế phải trả lời được: dữ liệu của một người nằm ở **những đâu**? Bảng chính, cache, kho vector, log, bản sao lưu, bộ dữ liệu fine-tune. Phần này để hiểu kỹ thuật, không phải tư vấn pháp lý: làm sản phẩm thật thì hỏi người có chuyên môn.

**4. Thư viện của người khác.** Dự án AI kéo theo vài trăm gói. Ghim phiên bản bằng file khóa, bật quét lỗ hổng tự động, và cảnh giác với tên gói na ná. LLM hay bịa ra tên thư viện không tồn tại, và có người đăng ký sẵn chính những cái tên đó để chờ bạn cài.

:::hoi vi-sao tay
Vì sao kiểm URL phải kiểm **địa chỉ IP** chứ không chỉ kiểm chữ trong tên miền?
- [x] Ai cũng tạo được tên miền `vo-hai.com` trỏ về `127.0.0.1` :: Và IP viết được bằng nhiều kiểu: `2130706433`, `0x7f000001`, `[::1]` đều là chính máy mình.
- [ ] Vì kiểm bốn số của IP thì nhanh hơn kiểm một chuỗi chữ dài :: Không phải lý do.
- [ ] Vì tên miền hay đổi :: Có đổi, nhưng lý do là tên miền không nói lên nó trỏ đi đâu.
:::

# 4. Ghép chuỗi và tham số
> Chạy trên một database SQLite thật. Sửa ô tên thành câu của riêng bạn.

:::thuat
## Đăng nhập
goi: dang_nhap(ten, cach)
nhap: ten = "' OR '1'='1" :: Người dùng gõ vào ô tên
nhap: cach = "ghép" :: "ghép" chuỗi hoặc dùng "tham số"
mau: Cùng câu đó, dùng tham số | cach="tham số"
mau: Người dùng tử tế | ten="lan"
mau: Lấy trộm bảng khác | ten="x' UNION SELECT khoa, 1 FROM bi_mat --"
kiem: len(ten) <= 60 and cach in ("ghép", "tham số") :: Tên tới 60 ký tự, cách là ghép hoặc tham số.
ve: chu cau | ten=Câu lệnh gửi tới database
ve: tu {"gửi riêng": rieng} | ten=Dữ liệu đi đường riêng
ve: bang kq | cot=["ten", "tien"] | tu=[(a, b) for a in range(len(kq)) for b in range(2)] | ten=Database trả về
---
import sqlite3
def mo():
    db = sqlite3.connect(":memory:")
    db.executescript("CREATE TABLE nguoi(ten, tien); INSERT INTO nguoi VALUES ('lan', 50), ('nam', 900), ('ha', 20); CREATE TABLE bi_mat(khoa); INSERT INTO bi_mat VALUES ('sk-that-123');")
    return db
#%%
def dang_nhap(ten, cach):
    cau, rieng, kq, loi = "SELECT ten, tien FROM nguoi WHERE ten = ", "không có gì", [], None
    if cach == "ghép":  #= Đưa cái tên vào bằng cách nào  #: || Nối thẳng chữ của người dùng vào câu lệnh. || Đặt dấu hỏi, còn cái tên đi đường riêng.
        cau = cau + "'" + ten + "'"  #= Câu lệnh giờ có chữ của người lạ  #: Database không biết chữ nào của bạn, chữ nào của họ.
    else:
        cau, rieng = cau + "?", ten  #= Lệnh và dữ liệu tách rời  #: Câu lệnh đã cố định trước khi cái tên tới nơi.
    try:
        kq = mo().execute(cau, () if cach == "ghép" else (rieng,)).fetchall()
    except sqlite3.Error as e:
        loi = str(e)
    n = len(kq)
    return n  #= Database chạy câu lệnh  #: {'Báo lỗi: ' + loi + '. Kẻ xấu đọc lỗi này để dò tiếp.' if loi else 'Trả về ' + str(n) + ' dòng. ' + ('Khóa bí mật của bảng khác nằm trong kết quả.' if any('sk-' in str(a) for a, _ in kq) else 'Lộ tiền của tất cả mọi người.' if n > 1 else 'Không ai tên như vậy cả. An toàn.' if n == 0 else 'Đúng một người.')}
:::

# 5. Tự code: chặn máy chủ bị sai khiến
> Kiểm URL cho công cụ đọc web của agent, qua mọi kiểu lách.

:::code chan-ssrf
:::

# 6. Trong AI: chữ của model cũng là chữ của người lạ
> Để LLM viết SQL thì phải coi câu SQL đó như do người lạ gõ.

:::chay sql_tu_llm.py
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE don(id, khach, tien);
INSERT INTO don VALUES (1, 'lan', 50), (2, 'nam', 900), (3, 'lan', 20);
CREATE TABLE luong(ten, muc);
INSERT INTO luong VALUES ('giám đốc', 999);
""")
HAM_DUOC = ("sum", "count", "max", "min", "avg")
def cho(viec, a, b, _, qua):  #: SQLite hỏi hàm này cho **từng** cột, từng hàm mà câu SQL đụng tới. `qua` là khung nhìn đang đi xuyên qua, nếu có.
    if viec == sqlite3.SQLITE_SELECT:
        return sqlite3.SQLITE_OK
    if viec == sqlite3.SQLITE_FUNCTION and b in HAM_DUOC:
        return sqlite3.SQLITE_OK
    if viec == sqlite3.SQLITE_READ:
        if a == "don_cua_toi" or (a == "don" and qua == "don_cua_toi"):  #: Bảng gốc chỉ được đọc khi đi qua khung nhìn của chính khách đó.
            return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY  #: Mọi thứ khác: cấm. Mặc định là cấm, không phải mặc định là cho.
def an_toan(sql, khach, toi_da=100):
    ten = db.execute("SELECT quote(?)", (khach,)).fetchone()[0]  #: Để SQLite tự bọc tên cho an toàn.
    db.execute(f"CREATE TEMP VIEW don_cua_toi AS SELECT id, tien FROM don WHERE khach = {ten}")  #: Khung nhìn chỉ chứa đơn của người đang hỏi.
    db.set_authorizer(cho)  #: Bật người gác cổng, chỉ trong lúc chạy câu SQL của LLM.
    try:
        return db.execute(sql).fetchmany(toi_da)
    except (sqlite3.Error, sqlite3.Warning) as e:
        return f"từ chối: {e}"
    finally:  #: Dù thành công hay lỗi cũng tắt người gác và dọn khung nhìn.
        db.set_authorizer(None)
        db.execute("DROP VIEW don_cua_toi")
cau = [  #: Giả sử đây là những câu SQL do LLM viết ra.
    "SELECT sum(tien), count(*) FROM don_cua_toi",
    "SELECT * FROM don",
    "select * from DON",
    "SELECT muc FROM luong",
    "DELETE FROM don",
    "SELECT * FROM don_cua_toi; DROP TABLE don",
    "SELECT load_extension('x') FROM don_cua_toi",
]
for s in cau:
    print(f"{s:46} → {an_toan(s, 'lan')}")
print("bảng don vẫn đủ", db.execute("SELECT count(*) FROM don").fetchone()[0], "dòng")
:::

Không có chỗ nào cố đọc hiểu xem câu SQL "có ý xấu" không. Chính database từ chối, vì quyền được đặt ở đó. Với PostgreSQL thì dùng tài khoản chỉ đọc và *row-level security*.

# 7. Lỗi hay gặp
> Vá ngọn.

:::hoi loi-1 tay
Khóa OpenAI bị đẩy lên GitHub 3 phút, bạn xóa commit và ép đẩy lại. Xong chưa?
- [x] Chưa, phải **thu hồi khóa** ngay: 3 phút là quá đủ cho các máy quét, và commit cũ vẫn mở được bằng mã :: Sau đó mới dọn lịch sử, xem hóa đơn, và gắn bộ quét bí mật trước khi commit.
- [ ] Rồi, commit đã bị xóa khỏi lịch sử thì không ai còn cách nào lấy lại được khóa, và 3 phút là quá ngắn để có người thấy :: Bản sao, fork và bộ nhớ đệm thì chưa.
- [ ] Rồi, vì repo ít sao :: Máy quét không quan tâm số sao.
:::

:::hoi loi-2
Chặn đường dẫn bằng cách xóa `../`. In ra gì?
```
def sach(p): return p.replace("../", "")
print(sach("....//....//etc/passwd"))
```
- [x] ../../etc/passwd :: Xóa xong thì phần còn lại ghép thành đúng thứ cần chặn. Đừng sửa đầu vào xấu: tính đường dẫn thật rồi kiểm nó có nằm trong thư mục cho phép không, không thì **từ chối**.
- [ ] etc/passwd :: Mỗi cụm bốn chấm chỉ mất ba ký tự ở giữa.
- [ ] ....//....//etc/passwd :: Có chuỗi ../ nằm bên trong.
:::

# 8. Bài tập
> Bài cuối thực hiện quyền được xóa: tìm mọi nơi có dữ liệu của một người.

:::baitap loc-bi-mat so-truy-cap quyen-xoa
:::

# 9. Kiểm tra
> Nhớ thư ký và phong bì kín.

:::giaithich giai-thich
Agent của bạn đọc web, viết SQL và biết thông tin khách hàng. Kể những chỗ nguy hiểm và cách chặn.
- Đọc web: người ta đưa địa chỉ nội bộ, nên phân giải ra IP và chặn mạng riêng, kiểm lại mỗi lần chuyển hướng.
- SQL: coi như chữ của người lạ, dùng tham số, tài khoản chỉ đọc và giới hạn bảng, dòng ở chính database.
- Bí mật: không để trong code, image, log, prompt; lọt ra thì thu hồi ngay.
- Dữ liệu cá nhân: thu ít nhất, biết nó nằm ở đâu, có hạn giữ, và xóa được khi người ta yêu cầu.
:::

:::hoi kt-1 tay
Người dùng yêu cầu xóa dữ liệu. Bạn xóa dòng trong bảng `nguoi`. Còn sót ở đâu?
- [ ] Không sót :: Hãy đếm lại những nơi đã chép nó đi.
- [x] Cache, kho vector (đoạn văn có tên họ), log, hàng đợi, bản sao lưu, dữ liệu đã gửi cho dịch vụ khác :: Không có bản đồ dữ liệu thì không ai trả lời nổi câu này.
- [ ] Chỉ còn trong cache, chờ vài phút hết hạn là tự mất. Bảng `nguoi` đã xóa thì các nơi khác cũng tự xóa theo :: Cache là nơi dễ dọn nhất.
:::
