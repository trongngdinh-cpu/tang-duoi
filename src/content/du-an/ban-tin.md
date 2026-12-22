---
title: Bản tin công nghệ mỗi ngày
phase: 1
hours: khoảng 6 đến 8 giờ
summary: Chương trình chạy trên máy bạn, lấy vài trăm bài từ Hacker News cùng lúc, lọc theo chủ đề và ghi ra một bản tin.
needs: [file-json, asyncio, http-api, git, cau-truc-project]
sources:
  - title: Tài liệu API của Hacker News
    url: https://github.com/HackerNews/API
    note: Các đường dẫn topstories và item, ý nghĩa từng trường
    checked: "2026-12-23"
  - title: Tài liệu HTTPX
    url: https://www.python-httpx.org/async/
    note: Cách dùng AsyncClient
    checked: "2026-12-23"
---

Đây là project đầu tiên để đưa vào GitHub của bạn. Nó dùng lại gần hết 24 bài, và quan trọng hơn: bạn làm trên máy mình, từ thư mục trống tới lúc chạy được.

Trang này không có lời giải. Bạn có sẵn bộ test để biết mình đúng hay sai.

## Bài toán

Mỗi ngày Hacker News có hàng trăm bài. Bạn chỉ quan tâm vài chủ đề. Chương trình cần:

1. Lấy 200 bài đang nổi, mỗi bài là một lần gọi mạng riêng.
2. Lọc theo chủ đề và số điểm.
3. Xếp bài nóng lên trước, bài cũ dần chìm xuống.
4. Ghi ra file `2026-12-23.md`, và nhớ các bài đã lấy.

Gọi 200 lần lần lượt thì mất khoảng một phút. Gọi cùng lúc thì vài giây. Đó là lý do cần asyncio.

## Kiến trúc

```
ban-tin/
  pyproject.toml
  README.md
  src/ban_tin/
    __init__.py
    loi.py      tính toán, không mạng, không file
    kho.py      đọc ghi file JSONL
    mang.py     gọi API, thử lại, giới hạn số việc cùng lúc
    main.py     nhận tham số, ghép ba phần kia
  tests/
```

`main.py` biết cả ba file kia. `kho.py` và `mang.py` chỉ biết `loi.py`. `loi.py` không biết ai cả. Vẽ mũi tên ra giấy, nếu thấy vòng tròn là chia sai.

:::file pyproject.toml

## Chặng 1: dựng khung

- [ ] Tạo thư mục, `git init`, và một repo trên GitHub
- [ ] Tạo `.venv`, bật lên, thêm `.venv` và `ban_tin_ra` vào `.gitignore`
- [ ] Chép `pyproject.toml` ở trên, chạy `python -m pip install -e ".[dev]"`
- [ ] Chép ba file test vào thư mục `tests`, chạy `pytest` và thấy nó báo lỗi thiếu module
- [ ] Commit đầu tiên

`-e` nghĩa là cài project của bạn theo kiểu sửa code là có hiệu lực ngay, không phải cài lại.

## Chặng 2: phần lõi

Không cần mạng. Làm lần lượt từng hàm, mỗi hàm chạy test của nó: `pytest -k tu_json`.

| Hàm | Việc |
|---|---|
| `Bai` | dataclass không sửa được: `id`, `tieu_de`, `link`, `diem`, `luc` (giây) |
| `tu_json(d)` | Từ dict của API ra `Bai`, hoặc `None` nếu không phải bài viết |
| `loc(ds, tu_khoa, diem_toi_thieu=0)` | Giữ bài có từ khóa trong tiêu đề |
| `diem_nong(b, bay_gio)` | Điểm giảm dần theo tuổi của bài |
| `xep_hang(ds, bay_gio)` | Nóng trước, bằng nhau thì theo id |
| `gop(cu, moi)` | Bỏ bài trùng, giữ điểm cao hơn |
| `ra_markdown(ds, ngay)` | Nội dung bản tin |

Công thức điểm nóng hay dùng là `điểm / (số giờ + 2) ^ 1.8`. Thử đổi hai con số đó rồi xem thứ tự thay đổi thế nào.

:::file tests/test_loi.py

- [ ] Mọi test trong `test_loi.py` qua
- [ ] Giải thích được vì sao tìm "ai" không được khớp với chữ "said"
- [ ] Commit, mỗi hàm một commit

## Chặng 3: lưu trữ

`doc(file)` và `ghi(file, ds)`. Test cuối là chỗ khó: đang ghi dở mà hỏng thì file cũ phải còn nguyên. Gợi ý: đừng ghi thẳng lên file cũ.

:::file tests/test_kho.py

- [ ] Mọi test trong `test_kho.py` qua
- [ ] Commit phần lưu trữ

## Chặng 4: gọi mạng

Địa chỉ gốc là `https://hacker-news.firebaseio.com/v0/`. Hai đường dẫn cần dùng: `topstories.json` cho list các id, `item/<id>.json` cho một bài. Không cần API key.

Hàm gọi mạng thật được **đưa vào từ ngoài**, nên test chạy không cần mạng. `lay(duong)` là hàm async trả về JSON. Lỗi tạm thời (429, 5xx, mất mạng) thì nó báo `LoiTam`.

- `thu_lai(viec, lan=3, ngu=asyncio.sleep)`: gặp `LoiTam` thì chờ 1, 2, 4 giây rồi gọi lại
- `lay_top(lay, n, cung_luc=10, ngu=asyncio.sleep)`: n bài đầu, nhiều nhất `cung_luc` việc một lúc

:::file tests/test_mang.py

- [ ] Mọi test trong `test_mang.py` qua khi máy đang tắt mạng
- [ ] Viết `tao_lay(client)` dùng `httpx.AsyncClient`, thử gọi thật và in ra 5 tiêu đề
- [ ] Commit phần mạng

## Chặng 5: ghép lại

- [ ] `python -m ban_tin.main --chu-de AI LLM --so-bai 200 --diem 20` ghi ra file bản tin
- [ ] Chạy hai lần liên tiếp, file `tin.jsonl` không có bài trùng
- [ ] Tắt mạng rồi chạy: báo một câu dễ hiểu thay vì cả trang traceback

## Chặng 6: đo và viết README

Đừng đoán, hãy đo. Chạy với `cung_luc` bằng 1, 10 và 50, mỗi kiểu 3 lần, ghi lại thời gian.

- [ ] Có bảng kết quả đo trong README, và một câu giải thích vì sao 50 không nhanh gấp 5 lần 10
- [ ] README có: chương trình làm gì, cách cài, cách chạy, một đoạn kết quả mẫu
- [ ] README ghi rõ giới hạn, ví dụ lọc theo từ khóa sẽ bỏ sót bài nào
- [ ] Đẩy lên GitHub, nhờ một người khác làm theo README và chạy được

## Tự đánh giá

Chỉ đánh dấu khi trả lời được mà không mở code ra xem.

- [ ] Vì sao `loi.py` không được import `httpx`?
- [ ] Một bài bị lỗi 503 thì 199 bài kia ra sao, và nhờ dòng code nào?
- [ ] Muốn thêm nguồn tin thứ hai thì phải sửa những file nào?
- [ ] Có gì sẽ hỏng nếu chạy chương trình này mỗi phút một lần trong một năm?

## Làm thêm

Sau Phase 8, quay lại đây và cho LLM tóm tắt mỗi bài bằng một câu tiếng Việt. Vì phần mạng đã tách riêng, bạn chỉ thêm một file mới.
