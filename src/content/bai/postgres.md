---
title: PostgreSQL khi có nhiều người dùng
phase: 12
order: 3
summary: Câu SQL đúng chưa đủ. Kết nối thì có hạn, hai người sửa cùng lúc, và bảng thì phải đổi trong khi hệ thống vẫn chạy.
pattern: mượn kết nối ngắn nhất có thể, để database lo chuyện tranh nhau
needs: [docker, sql-join-index, dong-thoi]
mainTask: pool
lab:
  id: postgres
  title: Hồ kết nối
  text: Tám request, ba kết nối. Ai cầm lâu thì cả hàng phải chờ.
videos:
  - "5ZjhNTM8XU8 | \"Transactions: myths, surprises and opportunities\" by Martin Kleppmann | Strange Loop Conference | Cả video | Tác giả DDIA gỡ rối các mức cô lập, từng ví dụ một. | Write skew là gì, và mức nào chặn được nó?"
sources:
  - "PostgreSQL, Transaction Isolation | https://www.postgresql.org/docs/current/transaction-iso.html | Các mức cô lập và lỗi mỗi mức cho phép"
  - "pgvector | https://github.com/pgvector/pgvector | Tìm vector ngay trong PostgreSQL"
---

# 1. Ba cái cân ở bưu điện
> Bưu điện có ba cái cân. Khách thứ tư phải chờ. Có người đặt hộp lên cân rồi đứng nghe điện thoại.

:::hoi doan-1 tay
API gọi database rồi gọi LLM 10 giây, xong mới trả lại kết nối. Hồ có 10 kết nối. Phục vụ được bao nhiêu khách mỗi giây?
- [x] 1 :: Mỗi kết nối bị giữ 10 giây: 10 kết nối chia 10 giây. Trong khi database rảnh rỗi hoàn toàn.
- [ ] 10 :: Nếu mỗi khách chỉ giữ 1 giây.
- [ ] Không giới hạn, vì async :: Async không sinh thêm kết nối.
:::

:::hoi nhac-1 tay
Nhắc bài Đồng thời. Hai người cùng đọc số dư 100, cùng trừ 30, cùng ghi 70. Lỗi này tên gì?
- [x] Mất cập nhật (*lost update*) :: Đáng lẽ còn 40. Database cho nhiều cách chặn, bài này dùng ba cách.
- [ ] Khóa chết (*deadlock*), hai bên chờ nhau :: Khóa chết thì không ai ghi được.
- [ ] Tràn số :: Số nhỏ thế này không tràn.
:::

# 2. Thư viện không cho mang sách về
> Muốn sửa danh mục, thư viện không đóng cửa một tuần. Họ thêm cột mới, chép dần, rồi mới bỏ cột cũ.

SQLite trên máy bạn có một người dùng. PostgreSQL ở production có vài trăm tiến trình nối vào cùng lúc, chạy 24 giờ. Ba vấn đề mới xuất hiện: **kết nối có hạn**, **người ta sửa cùng một dòng**, và **không được tắt máy để đổi bảng**.

# 3. Bốn thói quen
> Mỗi thói quen chặn một sự cố có thật.

## Hai người cùng sửa một dòng

Ví có 100 đồng. Hai request cùng rút 80:

| Thời điểm | Request A | Request B |
|---|---|---|
| 1 | đọc số dư: 100 | |
| 2 | | đọc số dư: 100 |
| 3 | 100 ≥ 80, ghi 20 | |
| 4 | | 100 ≥ 80, ghi 20 |

Rút được 160 đồng từ ví 100 đồng. Code của mỗi bên đều đúng khi đứng một mình. Lỗi nằm ở **khoảng trống** giữa lúc đọc và lúc ghi.

**Giao dịch** (*transaction*) gói nhiều câu lệnh thành một khối: hoặc tất cả xảy ra, hoặc không gì xảy ra. Nhưng chỉ gói lại thôi chưa đủ chữa lỗi trên, phải thêm khóa hoặc để database tự tính trong **một** câu lệnh:

:::chay hai_nguoi_rut.py
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE vi(id INTEGER, du INTEGER)")
db.execute("INSERT INTO vi VALUES (1, 100)")
def du():
    return db.execute("SELECT du FROM vi WHERE id = 1").fetchone()[0]
a, b = du(), du()  #: Cả hai cùng đọc trước khi ai kịp ghi.
for thay in (a, b):
    if thay >= 80:
        db.execute("UPDATE vi SET du = ? WHERE id = 1", (thay - 80,))  #: Ghi đè bằng con số tính từ lúc nãy, giờ đã cũ.
        print("rút được 80")
print("cách sai, còn lại:", du())
db.execute("UPDATE vi SET du = 100")
for _ in range(2):
    c = db.execute("UPDATE vi SET du = du - 80 WHERE id = 1 AND du >= 80")  #: Kiểm và trừ trong **một** câu, không ai chen vào giữa được.
    print("rút được 80" if c.rowcount else "từ chối, không đủ tiền")  #: `rowcount` là số dòng thật sự bị sửa.
print("cách đúng, còn lại:", du())
:::


**1. Hồ kết nối (*connection pool*).** Mở một kết nối PostgreSQL mất vài chục mili giây và vài MB RAM, mỗi kết nối là một tiến trình. Mở sẵn vài cái, mượn rồi trả. Hồ to hơn **không** nhanh hơn: vượt quá số việc mà CPU và ổ đĩa làm nổi thì chỉ thêm tranh giành. Bắt đầu từ khoảng gấp đôi số nhân CPU của máy database. **Đừng gọi LLM khi đang cầm kết nối.**

**2. Giao dịch và khóa.** Trừ tiền an toàn, ba cách:

```
UPDATE vi SET du = du - 30 WHERE id = 1 AND du >= 30;      -- một câu, để database tự tính
SELECT du FROM vi WHERE id = 1 FOR UPDATE;                 -- giữ dòng này tới hết giao dịch
UPDATE vi SET du = 70, ban = 6 WHERE id = 1 AND ban = 5;   -- lạc quan: ai đổi trước thì mình sửa 0 dòng
```

PostgreSQL dùng **MVCC**: sửa một dòng là ghi một **bản mới**, người đang đọc vẫn thấy bản cũ. Người đọc không chặn người ghi.

**3. Đổi bảng từng bước (*migration*).** Mỗi thay đổi là một file có số thứ tự, nằm trong git, chạy một lần. Đổi tên cột khi hệ thống đang chạy: thêm cột mới, ghi cả hai, chép dữ liệu cũ, chuyển sang đọc cột mới, rồi **lần phát hành sau** mới xóa cột cũ.

**4. Tránh N+1.** Lấy 100 đơn, rồi trong vòng lặp lấy khách của từng đơn: 101 câu SQL. Một câu `JOIN` hoặc `WHERE id = ANY(...)` là đủ.

**pgvector.** Vector chỉ là một kiểu cột nữa. Lợi thế lớn nhất: lọc quyền và tìm vector trong **cùng một câu**, cùng một giao dịch.

```
SELECT chu FROM doan WHERE lop = 'CNTT' ORDER BY v <=> $1 LIMIT 5;
```

:::hoi vi-sao tay
Hai máy chủ web, mỗi máy hồ 50 kết nối. PostgreSQL cho tối đa 100. Khi phát hành bản mới, hệ thống bật máy mới trước rồi mới tắt máy cũ. Chuyện gì xảy ra?
- [ ] Không sao, 2 nhân 50 vừa đúng 100 nên vẫn còn đủ chỗ :: Trong lúc phát hành có tới 3 hoặc 4 máy.
- [x] Máy mới không nối được: "too many connections" :: Tổng của mọi hồ, tính cả lúc phát hành và worker, phải nhỏ hơn giới hạn. Nhiều máy quá thì đặt PgBouncer ở giữa.
- [ ] PostgreSQL tự tăng giới hạn :: Không, phải khởi động lại mới đổi được.
:::

# 4. Hồ có ba kết nối
> Mỗi việc cần giữ kết nối một số nhịp. Xem ai phải chờ.

:::thuat
## Mượn và trả
goi: chay(viec, co)
nhap: viec = [2, 2, 6, 2, 1, 1, 2, 1] :: Số nhịp mỗi request giữ kết nối
nhap: co = 3 :: Cỡ hồ
mau: Có hai người vừa cầm vừa gọi LLM | viec=[9, 9, 1, 1, 1, 1, 1, 1]
mau: Hồ chỉ có một | co=1 | viec=[2, 2, 2, 2]
kiem: 1 <= len(viec) <= 10 and all(1 <= v <= 12 for v in viec) and 1 <= co <= 6 :: Tới 10 request, mỗi cái 1 tới 12 nhịp, hồ từ 1 tới 6.
ve: bang ho | hang=[f"kết nối {j + 1}" for j in range(co)] | tu=[(o, x) for x in range(tu_luc, tu_luc + viec[i])] if i is not None else [] | ten=Ai đang cầm kết nối nào, theo thời gian
ve: tu {"tới lượt request": i, "phải chờ": cho} | ten=Trạng thái
---
def chay(viec, co):
    ho = [[""] * min(24, sum(viec)) for _ in range(co)]
    ranh, cho, tong, i, o, tu_luc = [0] * co, 0, 0, None, 0, 0
    for i in range(len(viec)):  #= Request tiếp theo hỏi mượn kết nối
        o = ranh.index(min(ranh))
        tu_luc = ranh[o]
        cho = tu_luc
        tong += cho  #= Tìm kết nối rảnh sớm nhất  #: Mọi request cùng tới ở nhịp 0. Request {i} lấy kết nối {o + 1}, {'được ngay' if cho == 0 else 'chờ ' + str(cho) + ' nhịp'}.
        for x in range(tu_luc, min(24, tu_luc + viec[i])):
            ho[o][x] = str(i)
        ranh[o] += viec[i]  #= Cầm kết nối rồi trả  #: Giữ {viec[i]} nhịp, trả lại ở nhịp {ranh[o]}.
    i = None
    return tong  #: Tổng thời gian chờ {tong} nhịp, trung bình {tong / len(viec):.1f} nhịp mỗi request.{' Phần lớn là chờ những người cầm lâu mà không dùng.' if max(viec) >= 9 else ''}
:::

# 5. Tự code: hồ kết nối
> Mượn, trả, chờ có hạn, và thay kết nối đã chết.

:::code pool
:::

# 6. Trong AI: hồ to bao nhiêu là vừa
> Database 8 nhân. 400 truy vấn đổ vào cùng lúc. Thử nhiều cỡ hồ.

:::chay co_ho.py
def mo_phong(co, viec=400, nhan=8, ms=10.0):  #: 400 truy vấn đổ vào cùng lúc, mỗi cái cần 10 ms CPU, database có 8 nhân. `co` là cỡ hồ.
    dang, xep, t, xong = [], viec, 0.0, []
    while dang or xep:
        while xep and len(dang) < co:  #: Còn chỗ trong hồ thì cho truy vấn tiếp theo vào.
            dang.append([ms, t])
            xep -= 1
        n = len(dang)
        toc = min(1, nhan / n)  #: Quá 8 truy vấn thì phải chia nhau 8 nhân.
        toc /= 1 + 0.012 * max(0, n - nhan)  #: Và còn mất thêm công chuyển qua chuyển lại, tranh khóa.
        buoc = min(x[0] for x in dang) / toc  #: Nhảy thẳng tới lúc có truy vấn đầu tiên xong.
        t += buoc
        con = []
        for x in dang:  #: Trừ phần việc vừa làm được. Ai xong thì ghi lại đã chờ bao lâu.
            x[0] -= buoc * toc
            if x[0] > 1e-9:
                con.append(x)
            else:
                xong.append(t - x[1])
        dang = con
    return t, sorted(xong)
print(f"{'cỡ hồ':>6}{'xong 400 việc':>15}{'mỗi truy vấn':>14}{'RAM cho kết nối':>17}")
for co in (2, 8, 16, 50, 100, 400):
    t, l = mo_phong(co)
    print(f"{co:6}{t:12.0f} ms{l[len(l) // 2]:11.0f} ms{co * 10:14} MB")
:::

Từ 2 lên 8 thì nhanh hẳn. Từ 16 lên 400 thì **chậm đi**, vì 400 người chen nhau dùng 8 nhân. Hàng chờ nằm ở ứng dụng rẻ hơn hàng chờ nằm trong database.

# 7. Lỗi hay gặp
> Rò kết nối: chạy tốt một ngày rồi chết đứng.

:::hoi loi-1 tay
`c = ho.muon(); lam(c); ho.tra(c)`. Thỉnh thoảng `lam` ném lỗi. Sau vài giờ thì sao?
- [x] Mỗi lần lỗi mất một kết nối. Hết hồ thì mọi request treo :: Dùng `with` hoặc `try/finally`. Đây là lỗi điển hình của kiểu "khởi động lại là hết".
- [ ] Không sao, Python tự dọn biến `c` nên kết nối cũng tự về hồ :: Đối tượng còn trong sổ của hồ thì không ai dọn.
- [ ] Hồ tự mở thêm :: Hồ có giới hạn, đó là mục đích của nó.
:::

:::hoi loi-2
Khóa lạc quan. In ra gì?
```
dong = {"du": 100, "ban": 5}
def ghi(du, ban):
    if dong["ban"] != ban: return 0
    dong.update(du=du, ban=ban + 1); return 1
print(ghi(70, 5), ghi(70, 5), dong["du"])
```
- [x] 1 0 70 :: Người thứ hai sửa 0 dòng nên biết mình đến muộn: đọc lại rồi tính lại. Bỏ qua con số 0 đó là mất cập nhật.
- [ ] 1 1 70 :: Bản đã thành 6.
- [ ] 1 0 40 :: Người thứ hai chưa trừ được gì.
:::

# 8. Bài tập
> Bài cuối tự viết MVCC: người đọc không chặn người ghi.

:::baitap n-cong-1 migration mvcc
:::

# 9. Kiểm tra
> Nhớ người đứng nghe điện thoại bên cái cân.

:::giaithich giai-thich
Đưa một ứng dụng từ SQLite trên máy mình lên PostgreSQL có nhiều người dùng thì phải lo thêm những gì?
- Hồ kết nối vừa đủ, mượn ngắn, trả bằng with, không gọi LLM khi đang cầm.
- Hai người sửa một dòng: để database tính trong một câu, khóa dòng, hoặc khóa lạc quan có số phiên bản.
- Đổi bảng bằng migration có thứ tự, từng bước tương thích để không phải tắt máy.
- Tránh N+1, và dùng pgvector để lọc quyền và tìm vector trong cùng một câu.
:::

:::hoi kt-1 tay
Cần đổi tên cột `ten` thành `ho_ten` khi hệ thống đang chạy, có nhiều máy web. Cách nào?
- [ ] Chạy `ALTER TABLE ... RENAME` trước, rồi phát hành code mới lần lượt lên từng máy web, máy nào chưa kịp đổi thì chờ thêm vài phút :: Vài phút ở giữa, máy web cũ tìm cột `ten` và báo lỗi hết.
- [x] Thêm `ho_ten`, phát hành code ghi cả hai, chép dữ liệu cũ, phát hành code đọc `ho_ten`, sau cùng mới bỏ `ten` :: Dài hơn nhưng ở mọi thời điểm cả code cũ lẫn mới đều chạy được.
- [ ] Tắt hệ thống lúc nửa đêm :: Có khách ở múi giờ khác, và bạn cũng cần ngủ.
:::
