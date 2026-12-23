---
title: Kho dữ liệu không sợ mất điện
phase: 2
hours: khoảng 8 đến 10 giờ
summary: Một Redis thu nhỏ ghi thẳng xuống đĩa. Rút phích lúc đang ghi, mở lại vẫn đủ mọi thứ đã báo là xong.
needs: [mang-http, dong-thoi, nosql, bo-nho]
sources:
  - title: Bitcask, a log-structured hash table
    url: https://riak.com/assets/bitcask-intro.pdf
    note: Bài gốc 6 trang của cách lưu này, đọc trước khi làm
    checked: "2026-12-23"
  - title: Tài liệu asyncio streams
    url: https://docs.python.org/3/library/asyncio-stream.html
    note: Cách dùng start_server, readline và readexactly
    checked: "2026-12-23"
---

Database trông như phép màu cho tới khi bạn tự viết một cái. Project này gom gần hết Phase 2: byte và mã hóa, đĩa và RAM, hash table, đồng thời, giao thức mạng.

Trang này không có lời giải. Bộ test ở đây khắc nghiệt hơn mức bạn quen: nó cắt file ở **từng byte một** và giết tiến trình giữa chừng.

## Bài toán

`json.dump` ra file là cách lưu ai cũng dùng, và nó mất sạch dữ liệu nếu máy tắt đúng lúc đang ghi. Bạn cần một kho:

1. `dat`, `lay`, `xoa` theo khóa. Trả về từ `dat` nghĩa là đã nằm trên đĩa.
2. Tắt máy ở bất kỳ thời điểm nào, mở lại không bao giờ thấy thứ chưa từng tồn tại.
3. Dữ liệu to hơn RAM vẫn được: RAM chỉ giữ khóa và vị trí.
4. Nhiều chương trình dùng chung qua mạng.

## Kiến trúc

```
kho-ben/
  src/kho_ben/
    nhat_ky.py    đóng gói một bản ghi thành byte, và đọc ngược lại
    kho.py        file trên đĩa, chỉ mục trong RAM, dọn rác
    may_chu.py    giao thức mạng
  tests/
```

Ý chính: **không bao giờ sửa, chỉ ghi nối đuôi**. Ghi đè lên dữ liệu cũ mà mất điện giữa chừng thì mất cả cũ lẫn mới. Ghi nối đuôi mà mất điện thì chỉ hỏng khúc đuôi, cắt đi là xong.

:::file pyproject.toml

## Chặng 1: một bản ghi

Mỗi bản ghi tự mang mã kiểm tra: `CRC32 (4 byte) | dài khóa (4) | dài giá trị (4) | khóa | giá trị`, số nguyên kiểu big-endian. CRC tính trên mọi thứ đứng sau nó. Dài giá trị bằng `0xFFFFFFFF` nghĩa là "khóa này đã bị xóa".

| Hàm | Việc |
|---|---|
| `goi(khoa, gia_tri)` | bytes ra bytes, `None` là xóa |
| `doc_het(du_lieu)` | Trả về `(list (khóa, giá trị, vị trí của giá trị), độ dài phần còn lành)`, dừng ở bản ghi hỏng đầu tiên |

:::file tests/test_nhat_ky.py

- [ ] Vẽ ra giấy từng byte của `goi(b"ab", b"xyz")` trước khi viết code
- [ ] Mọi test trong `test_nhat_ky.py` qua
- [ ] Giải thích được vì sao phải có CRC khi đã có độ dài
- [ ] Commit chặng 1

## Chặng 2: kho

`Kho(thu_muc, dong_bo=True)` lưu ở `du_lieu.log`. Khóa là chuỗi, giá trị là bytes. Có `dat`, `lay`, `xoa` (trả về có xóa được không), `khoa()` (list đã sắp), `don()`, `dong()`, và `so_lieu()` trả về dict `khoa`, `byte_song`, `byte_file`.

- Mở kho: đọc lại nhật ký để dựng chỉ mục, cắt bỏ đuôi hỏng.
- `flush()` mới đưa dữ liệu tới hệ điều hành. Muốn xuống tới đĩa thì phải `os.fsync`.
- `don()`: chép phần còn sống sang `du_lieu.tam` rồi `os.replace`. Chết giữa lúc dọn thì file chính vẫn nguyên.

:::file tests/test_kho.py

- [ ] Mọi test trong `test_kho.py` qua
- [ ] Bỏ dòng `fsync` đi, chạy lại: test nào vẫn qua, và vì sao nó không bắt được lỗi này?
- [ ] Commit chặng 2

## Chặng 3: máy chủ

Hàm `async phuc_vu(kho, doc, ghi)` dùng được với `asyncio.start_server`. Mỗi lệnh một dòng:

| Gửi | Nhận |
|---|---|
| `DAT khóa độ_dài`, xuống dòng, giá trị, xuống dòng | `OK`, hoặc `LOI do dai` rồi đóng kết nối khi độ dài sai hay quá một triệu |
| `LAY khóa` | `CO độ_dài`, xuống dòng, giá trị; hoặc `KHONG` |
| `XOA khóa` | `OK` hoặc `KHONG` |
| `KHOA` | Như `LAY`, giá trị là các khóa, mỗi khóa một dòng |
| `THOAT` | Đóng kết nối. Lệnh lạ thì `LOI lenh` |

:::file tests/test_may_chu.py

- [ ] Mọi test trong `test_may_chu.py` qua
- [ ] Chạy thật, rồi nói chuyện với nó bằng `nc 127.0.0.1 7000`
- [ ] Commit chặng 3

## Chặng 4: đo và viết README

- [ ] Đo số lần ghi mỗi giây khi có và không có `fsync`. Chênh bao nhiêu lần trên máy bạn?
- [ ] Đo thời gian mở kho khi có 1 000, 100 000 và một triệu bản ghi
- [ ] README có: định dạng file, bảng số đo, cách chạy, và giới hạn của kho này
- [ ] Đẩy lên GitHub

## Tự đánh giá

Chỉ đánh dấu khi trả lời được mà không mở code ra xem.

- [ ] Mất điện sau khi `dat` trả về, trước khi khách nhận được `OK`. Khách nên làm gì?
- [ ] Vì sao `asyncio` ở đây không cần khóa, và khi nào thì sẽ cần?
- [ ] File dài mãi thì khi nào nên gọi `don()`? Đề xuất một quy tắc bằng `so_lieu()`
- [ ] Kho này kém PostgreSQL ở ba điểm nào?

## Làm thêm

Gom nhiều lần ghi vào một lần `fsync` (*group commit*): 50 khách cùng ghi thì chỉ chờ đĩa một lần. Đo xem nhanh lên bao nhiêu.
