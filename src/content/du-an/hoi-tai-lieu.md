---
title: Hỏi đáp trên ghi chú của bạn
phase: 10
hours: khoảng 9 đến 12 giờ
summary: RAG tự viết trên thư mục Markdown của chính bạn. Sửa một file thì chỉ nhúng lại đúng đoạn đó, và mọi lựa chọn đều có số đo.
needs: [chunking, hybrid, chi-muc-song, danh-gia-rag, rag-dau-tien]
sources:
  - title: Introducing Contextual Retrieval, Anthropic
    url: https://www.anthropic.com/engineering/contextual-retrieval
    note: Số liệu khi tắt bật từng thành phần của khâu tìm, để đối chiếu với bảng của bạn
    checked: "2026-12-23"
  - title: Embeddings, Ollama
    url: https://docs.ollama.com/capabilities/embeddings
    note: Cách gọi model nhúng chạy trên máy mình
    checked: "2026-12-23"
---

Kho tài liệu tốt nhất để làm RAG là thứ bạn hiểu rõ: ghi chú môn học, tài liệu câu lạc bộ, nội quy trường. Bạn biết ngay khi nào nó trả lời sai.

Trang này không có lời giải. Test dùng embedding giả biết vài từ đồng nghĩa, nên chạy trong một giây, không cần mạng.

## Bài toán

1. Nạp một thư mục Markdown. Sửa một file thì lần sau chỉ nhúng lại phần đổi.
2. Tìm được cả khi hỏi bằng từ khác, cả khi hỏi đúng một mã phòng.
3. Trả lời có số đoạn, có link tới đúng file và dòng, hoặc nói không có.
4. Bảng số liệu: tìm bằng chữ, bằng nghĩa, bằng cả hai, cái nào hơn và hơn có chắc không.

## Kiến trúc

```
hoi-tai-lieu/
  src/hoi_tai_lieu/
    cat.py        Markdown ra các đoạn, có đề mục và số dòng
    chi_muc.py    SQLite, cập nhật từng phần
    tim.py        BM25, vector, ghép bằng thứ hạng
    tra_loi.py    prompt, trích dẫn, từ chối
    do.py         recall, MRR, bootstrap
    main.py       nap | hoi | do
  tests/
```

:::file pyproject.toml

## Chặng 1: cắt

`cat(file, chu, toi_da=180)` trả về list `Doan(file, muc, dong, chu)`. `muc` là đường dẫn đề mục `"Quy chế > Học phí"`, `dong` là dòng bắt đầu.

- Không vắt qua hai đề mục, không cắt giữa khối code, dấu `#` trong khối code không phải đề mục.
- `ma`: 16 ký tự đầu của sha256 trên file, đề mục và chữ. **Không** có số dòng trong đó, và bạn nên biết vì sao.

:::file tests/test_cat.py

- [ ] Mọi test trong `test_cat.py` qua
- [ ] Cắt thư mục của bạn, đọc 20 đoạn ngẫu nhiên. Đoạn nào đứng một mình thì không hiểu được?
- [ ] Commit chặng 1

## Chặng 2: chỉ mục và tìm

- `ChiMuc(duong, nhung, ten_nhung)`: `cap_nhat(thu_muc)` trả về `{"them", "bo", "giu"}`, `doc()` trả về các đoạn và ma trận vector đã chuẩn hóa. Nhúng xong hết rồi mới mở giao dịch, hỏng thì chỉ mục cũ còn nguyên. Đổi `ten_nhung` thì xóa làm lại.
- `Tim(doan, v, nhung)`: `tim(cau, k, cach, loc)` với `cach` là `"chu"`, `"nghia"` hoặc `"ca hai"` (RRF, hằng số 60).

## Chặng 3: trả lời

`tra_loi(cau, tim, model, k)` trả về `{"chu", "nguon", "loi"}`. Không tìm được gì thì không gọi model. `loi` báo khi model trích số đoạn không có, hoặc có câu dài mà không trích.

Tài liệu có thể chứa `</tai_lieu>`. Đừng để nó thoát ra ngoài.

:::file tests/test_tim.py

- [ ] Mọi test trong `test_tim.py` qua
- [ ] Commit chặng 3

## Chặng 4: bộ câu hỏi của bạn

- [ ] Viết 40 câu vào `bo.jsonl`: 15 câu dùng từ khác với tài liệu, 15 câu có tên riêng hay mã, 10 câu không có đáp án
- [ ] Chạy `do`. Ghi bảng ba cách tìm và khoảng tin cậy vào README
- [ ] Đọc từng câu trượt. Hỏng ở cắt, ở nhúng, hay câu hỏi mơ hồ?
- [ ] Sửa một thứ, đo lại. Khoảng tin cậy nói gì?
- [ ] Tự chấm 40 câu trả lời: đúng, sai, bịa. Đếm số lần từ chối đúng
- [ ] README có kiến trúc, bảng số đo, năm ca hỏng tiêu biểu, giới hạn
- [ ] Đẩy lên GitHub, và kiểm lại là không đẩy nhầm ghi chú riêng tư

## Tự đánh giá

- [ ] Sửa một chữ ở đầu file 100 đoạn thì phải nhúng lại mấy đoạn?
- [ ] Vì sao lọc quyền phải ở **trong** bước tìm, không phải sau khi đã lấy 5 đoạn?
- [ ] Recall@5 là 95% mà câu trả lời đúng chỉ 70%. Đi sửa ở đâu?
- [ ] Kho lên 10 triệu đoạn thì hai dòng code nào hỏng đầu tiên?
