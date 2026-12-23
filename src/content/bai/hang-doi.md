---
title: Hàng đợi và việc chạy nền
phase: 12
order: 5
summary: Đọc PDF 200 trang mất hai phút, người dùng không chờ được. Nhận việc, trả mã ngay, để worker làm sau. Và làm sao để không việc nào bị mất hay bị làm hai lần.
pattern: nhận nhanh, làm sau, giao lại nếu không thấy báo xong
needs: [redis-cache, queue, loi-thu-lai]
mainTask: hang-ben
lab:
  id: hang-doi
  title: Worker chết giữa chừng
  text: Việc được giao đi nhưng không thấy báo xong. Hết giờ thì giao lại cho người khác.
sources:
  - "Amazon SQS, Visibility timeout | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | Việc bị ẩn trong lúc có người làm"
  - "PostgreSQL, SELECT, The Locking Clause | https://www.postgresql.org/docs/current/sql-select.html#SQL-FOR-UPDATE-SHARE | FOR UPDATE SKIP LOCKED, dựng hàng đợi trên PostgreSQL"
---

# 1. Tiệm phở có số
> Gọi món, nhận số 27, ra bàn ngồi. Không ai đứng chắn ở quầy chờ tô phở của mình.

:::hoi doan-1 tay
Người dùng tải lên file PDF cần 2 phút xử lý. API nên trả lời gì sau 100 mili giây?
- [ ] Chưa trả lời gì, giữ kết nối đủ 2 phút rồi trả kết quả :: Trình duyệt, proxy, điện thoại đều có thể cắt giữa chừng. Người dùng bấm lại, và giờ có hai việc.
- [x] Mã 202 kèm mã việc, và một đường để hỏi "xong chưa" :: 202 nghĩa là "đã nhận, chưa làm xong".
- [ ] Mã 200 :: 200 là đã xong.
:::

:::hoi nhac-1 tay
Nhắc bài Lỗi và thử lại. Vì sao việc có thể bị làm hai lần, và chặn bằng gì?
- [x] Làm xong nhưng báo xong bị thất lạc nên bị giao lại. Chặn bằng khóa chống trùng :: Hàng đợi nào cũng hứa "**ít nhất** một lần". Đúng một lần là việc của **bạn**.
- [ ] Do code gọi hàm hai lần. Sửa lại chỗ gọi cho đúng là hết, không cần chặn gì thêm :: Mạng rớt đúng lúc báo xong thì code nào cũng dính.
- [ ] Không bao giờ có chuyện đó :: Chắc chắn sẽ có, vào ngày đông khách nhất.
:::

# 2. Bưu tá và chữ ký
> Bưu tá giao thư, chờ chữ ký. Không có chữ ký thì mai giao lại. Thà giao hai lần còn hơn làm mất.

Dùng list của Redis: `pop` một việc ra rồi làm. Worker chết lúc đang làm thì việc **biến mất**, không còn ở đâu cả. Cần một cách giao mà việc chỉ thật sự bị xóa khi có người **ký nhận là đã xong**.

# 3. Một hàng đợi đáng tin
> Năm khái niệm. Dịch vụ nào cũng có đủ, chỉ khác tên gọi.

## Vấn đề

Người dùng tải lên file PDF 200 trang. Đọc, cắt, nhúng mất 90 giây. Làm ngay trong request thì trình duyệt chờ 90 giây rồi báo quá giờ, và nếu máy chủ khởi động lại thì mất trắng.

Cách đúng: ghi một dòng "cần xử lý file X" vào **hàng đợi**, trả lời ngay "đã nhận, đang xử lý". Một chương trình khác, gọi là **worker**, lấy việc từ hàng ra làm.

```
trình duyệt ──▶ web ──ghi việc──▶ [ hàng đợi ] ──▶ worker ──▶ database
                 └──▶ "đã nhận, mã việc 81"
```

Được ba điều: web trả lời trong vài mili giây, khách đông thì việc xếp hàng chứ không làm sập, và muốn nhanh hơn thì bật thêm worker.

**Giao ít nhất một lần** (*at-least-once*): gần như mọi hàng đợi đều hứa như vậy. Nghĩa là một việc **có thể bị giao hai lần**, khi worker làm xong mà chưa kịp báo thì chết. Vì vậy việc phải viết sao cho làm hai lần cũng như làm một lần.


**1. Thuê có hạn (*visibility timeout*).** Worker nhận việc thì việc bị **ẩn** trong, ví dụ, 60 giây. Xong thì xóa. Quá hạn mà chưa xóa thì việc hiện lại cho người khác. Việc lâu thì worker phải **gia hạn** đều đặn, như nhịp tim.

**2. Báo hỏng.** Biết chắc là hỏng thì trả việc lại ngay với thời gian chờ tăng dần, khỏi đợi hết hạn.

**3. Hàng chết (*dead letter queue*).** Hỏng 5 lần thì chuyển sang hàng riêng, kèm lỗi cuối cùng, để người xem. Không có nó thì một file PDF hỏng sẽ chạy đi chạy lại mãi mãi và chặn mọi việc khác.

**4. Chống trùng.** Việc có khóa. Cùng khóa gửi hai lần thì chỉ có một việc. Worker kiểm khóa trước khi gây hậu quả.

**5. Đẩy ngược (*backpressure*).** Hàng dài vô tận chỉ là che giấu việc quá tải. Đặt giới hạn: đầy thì từ chối ngay với mã 429, người dùng biết mà thử lại sau.

**Dùng cái gì?** Đã có PostgreSQL thì **một bảng** là đủ cho rất nhiều sản phẩm:

```
UPDATE viec SET nguoi = $1, han = now() + interval '60 s'
WHERE id = (SELECT id FROM viec WHERE han < now() ORDER BY id LIMIT 1 FOR UPDATE SKIP LOCKED)
RETURNING *;
```

`SKIP LOCKED` nghĩa là: dòng nào người khác đang cầm thì bỏ qua, đừng đứng chờ. Lợi lớn: việc và dữ liệu nằm **cùng một giao dịch**, không bao giờ có đơn hàng mà thiếu việc gửi email.

:::hoi vi-sao tay
Hạn ẩn đặt 60 giây, mà việc đọc PDF thường mất 90 giây. Chuyện gì xảy ra?
- [x] Giây thứ 60 việc được giao cho người thứ hai, trong khi người đầu vẫn đang làm. Rồi người thứ ba... :: Mọi việc bị làm hai lần, tải tăng gấp đôi, càng chậm càng trễ hạn. Gia hạn đều đặn hoặc chia nhỏ việc.
- [ ] Ở giây thứ 60 việc bị hủy hẳn, người dùng nhận thông báo lỗi và phải tải lại file từ đầu :: Không ai hủy nó.
- [ ] Hàng đợi tự biết mà chờ :: Nó chỉ biết đồng hồ.
:::

# 4. Hai worker, một người sắp chết
> Mỗi việc cần 2 nhịp, hạn ẩn 4 nhịp.

:::thuat
## Giao, ẩn, giao lại
goi: chay(so_viec, chet_luc)
nhap: so_viec = 5 :: Số việc
nhap: chet_luc = 3 :: Worker B chết ở nhịp mấy (0 là không chết)
mau: Không ai chết | chet_luc=0
mau: Chết rất sớm | chet_luc=1
kiem: 1 <= so_viec <= 7 and 0 <= chet_luc <= 12 :: Tới 7 việc, nhịp chết từ 0 tới 12.
ve: bang [[f"việc {v}", tt[v], lan[v]] for v in range(so_viec)] | cot=["việc", "trạng thái", "giao mấy lần"] | tu=[(vua, 1)] if vua is not None else [] | ten=Hàng đợi
ve: tu {"nhịp": t, "A": lam["A"], "B": lam["B"]} | ten=Hai worker
---
CAN, HAN = 2, 4
#%%
def chay(so_viec, chet_luc):
    tt, lan, het, lam, t, vua = ["chờ"] * so_viec, [0] * so_viec, [0] * so_viec, {"A": "rảnh", "B": "rảnh"}, 0, None
    xong_luc = {"A": 0, "B": 0}
    while any(s != "xong" for s in tt):
        t += 1
        if t == chet_luc:
            vua = lam["B"] if lam["B"] != "rảnh" else None
            lam["B"] = "đã chết"  #= Worker B chết  #: Nhịp {t}: B mất điện{'. Việc ' + str(vua) + ' đang làm dở, vẫn ẩn, không ai biết.' if vua is not None else '.'}
        for w in ("A", "B"):
            if isinstance(lam[w], int) and t >= xong_luc[w]:
                vua = lam[w]
                tt[vua] = "xong"
                lam[w] = "rảnh"  #= Báo xong thì việc mới bị xóa  #: Nhịp {t}: {w} ký nhận xong việc {vua}.
        for v in range(so_viec):
            if tt[v].startswith("ẩn") and t >= het[v]:
                vua = v
                tt[v] = "chờ"  #= Hết hạn ẩn mà không ai ký  #: Nhịp {t}: việc {v} hiện lại. Không cần biết B chết hay chậm, chỉ cần biết đã quá giờ.
        for w in ("A", "B"):
            if lam[w] == "rảnh" and "chờ" in tt:
                vua = tt.index("chờ")
                tt[vua] = "ẩn, " + w + " đang làm"
                lan[vua] += 1
                het[vua], xong_luc[w] = t + HAN, t + CAN
                lam[w] = vua  #= Giao việc và ẩn nó đi  #: Nhịp {t}: {w} nhận việc {vua}, lần giao thứ {lan[vua]}. Ẩn tới nhịp {het[vua]}.
    vua = None
    return t  #: Xong cả {so_viec} việc ở nhịp {t}. {'Việc của B được giao lại, không mất gì.' if max(lan) > 1 else 'Mỗi việc giao đúng một lần.'}
:::

# 5. Tự code: hàng đợi không làm mất việc
> Thuê có hạn, gia hạn, báo hỏng, hàng chết. Lưu bằng SQLite nên tắt máy vẫn còn.

:::code hang-ben
:::

# 6. Trong AI: nạp tài liệu bằng hàng đợi
> 60 file PDF, 4 worker, LLM giới hạn 5 lượt cùng lúc, có file hỏng, có worker chết.

:::chay nap_tai_lieu.py
import asyncio
import random
import sqlite3
r = random.Random(3)
db = sqlite3.connect(":memory:", isolation_level=None)
db.execute("CREATE TABLE viec(id INTEGER PRIMARY KEY, ten TEXT UNIQUE, han REAL DEFAULT 0, lan INT DEFAULT 0, tt TEXT DEFAULT 'chờ', loi TEXT)")  #: Bảng việc. `han` là tới lúc nào thì việc hiện ra cho người khác nhận.
db.execute("CREATE TABLE doan(ten TEXT, so INT, PRIMARY KEY(ten, so))")
ds = [(f"tl{i}.pdf",) for i in range(60)] + [("tl7.pdf",)]  #: 60 file, và `tl7` bị gửi hai lần.
db.executemany("INSERT OR IGNORE INTO viec(ten) VALUES (?)", ds)  #: Tên là duy nhất, nên lần gửi trùng bị bỏ qua.
HAN = 0.05
llm = asyncio.Semaphore(5)  #: Chỉ được gọi LLM 5 lượt cùng lúc.
def gio():
    return asyncio.get_running_loop().time()
def nhan():  #: Nhận một việc: đánh dấu là của mình trong `HAN` giây, và tăng số lần thử. Tất cả trong **một** câu SQL.
    return db.execute(
        "UPDATE viec SET han = ?, lan = lan + 1 WHERE id = "
        "(SELECT id FROM viec WHERE tt = 'chờ' AND han <= ? ORDER BY id LIMIT 1) RETURNING id, ten, lan",
        (gio() + HAN, gio()),
    ).fetchone()
def con_viec():  #: Còn bao nhiêu việc đang chờ.
    return db.execute("SELECT count(*) FROM viec WHERE tt = 'chờ'").fetchone()[0]
async def worker(w, chet):
    while con_viec():
        v = nhan()
        if v is None:  #: Còn việc nhưng đang có người giữ hết: nghỉ một chút rồi hỏi lại.
            await asyncio.sleep(0.005)
            continue
        i, ten, lan = v
        if w == 0 and i > 20 and not chet:
            chet.append(ten)
            return  #: Worker 0 mất điện giữa chừng, không kịp báo gì. Việc sẽ tự hiện lại khi hết hạn.
        try:
            async with llm:
                await asyncio.sleep(0.004)  #: Giả vờ đang gọi LLM.
            if ten == "tl13.pdf":
                raise ValueError("file hỏng")
            db.execute("BEGIN")  #: Ghi kết quả **và** đánh dấu xong trong cùng một giao dịch.
            db.executemany("INSERT OR IGNORE INTO doan VALUES (?, ?)", [(ten, k) for k in range(3)])
            db.execute("UPDATE viec SET tt = 'xong' WHERE id = ?", (i,))
            db.execute("COMMIT")
        except ValueError as e:
            tt = "chết" if lan >= 3 else "chờ"  #: Hỏng 3 lần thì cho vào hàng chết để người xem.
            db.execute("UPDATE viec SET tt = ?, loi = ?, han = ? WHERE id = ?", (tt, str(e), gio() + 0.003 * 2 ** lan, i))  #: Chưa thì hẹn lần sau, chờ gấp đôi.
async def main():
    chet = []
    await asyncio.gather(*(worker(w, chet) for w in range(4)))  #: Bốn worker chạy cùng lúc.
    return chet
chet = asyncio.run(main())
print("trạng thái:", dict(db.execute("SELECT tt, count(*) FROM viec GROUP BY tt")))
print(f"worker 0 chết khi đang làm {chet[0]}, việc đó:", db.execute("SELECT tt, lan FROM viec WHERE ten = ?", chet).fetchone())
print("hàng chết:", db.execute("SELECT ten, lan, loi FROM viec WHERE tt = 'chết'").fetchall())
print("số đoạn đã lưu:", db.execute("SELECT count(*) FROM doan").fetchone()[0], "= 59 file × 3, không thừa không thiếu")
:::

Một file hỏng không chặn 59 file kia. Một worker chết không làm mất việc nào. Và "ghi đoạn" cùng "đánh dấu xong" nằm trong một giao dịch nên làm lại cũng không bị nhân đôi.

# 7. Lỗi hay gặp
> Hàng đợi giấu vấn đề rất giỏi.

:::hoi loi-1 tay
Tạo đơn hàng trong database, rồi gửi việc "gửi email" vào Redis. Tiến trình chết đúng giữa hai bước. Hậu quả?
- [x] Có đơn mà không bao giờ có email, và không có lỗi nào được ghi :: Ghi việc vào **bảng trong cùng giao dịch** với đơn hàng, rồi một tiến trình khác chuyển nó ra hàng đợi. Mẫu này tên là *transactional outbox*.
- [ ] Đơn hàng bị hủy theo, vì hai bước nằm trong cùng một hàm Python :: Database không biết gì về Redis.
- [ ] Email gửi hai lần :: Đó là khi chết ở chỗ khác.
:::

:::hoi loi-2
Hàng dài ra khi việc tới nhanh hơn việc xong. In ra gì?
```
hang = 0
for giay in range(3600):
    hang += 11 - 10
print(hang, hang / 10 / 60)
```
- [x] 3600 6.0 :: Chỉ quá tải 10%, sau một giờ người mới tới phải chờ 6 phút, và cứ thế tăng. Theo dõi **tuổi của việc cũ nhất**, không chỉ độ dài hàng.
- [ ] 1 0.0 :: Phần dư cộng dồn mỗi giây.
- [ ] 0 0.0 :: 11 lớn hơn 10.
:::

# 8. Bài tập
> Bài cuối chia công bằng: một khách gửi 10 000 việc không được bắt khách khác chờ.

:::baitap chia-me hop-thu-di cong-bang
:::

# 9. Kiểm tra
> Nhớ bưu tá chờ chữ ký.

:::giaithich giai-thich
Vì sao việc lâu nên đưa vào hàng đợi? Hàng đợi làm gì để không mất việc khi worker chết?
- API trả mã việc ngay, người dùng không phải giữ kết nối, máy web không bị chiếm.
- Việc được giao thì chỉ bị ẩn có hạn, xong mới xóa, quá hạn thì giao lại cho người khác.
- Vì vậy việc có thể bị làm hơn một lần, nên cần khóa chống trùng hoặc ghi kết quả cùng giao dịch.
- Hỏng nhiều lần thì vào hàng chết, đầy thì từ chối, và theo dõi tuổi của việc cũ nhất.
:::

:::hoi kt-1 tay
Hàng đợi dài 50 000 việc và đang tăng. Thêm worker từ 10 lên 100. Hàng vẫn tăng, database thì đỏ. Vì sao?
- [ ] 100 vẫn còn ít so với 50 000 việc. Cứ tăng tiếp lên 1 000 worker thì hàng đợi sẽ ngắn lại :: Thêm nữa sẽ tệ hơn.
- [x] Chỗ nghẽn không phải worker mà là thứ worker cùng dùng: database, hay hạn mức của LLM :: Tìm chỗ nghẽn trước khi thêm máy. Bài Mở rộng nói kỹ.
- [ ] Hàng đợi bị hỏng :: Nó đang làm đúng việc của nó.
:::
