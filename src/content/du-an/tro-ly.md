---
title: Trợ lý học tập chạy được cho nhiều người
phase: 8
hours: khoảng 8 đến 10 giờ
summary: API chat có stream, nhớ hội thoại, tự thử lại, và không bao giờ tiêu quá số tiền bạn cho phép.
needs: [streaming, chi-phi-do-tre, quan-ly-context, goi-llm]
sources:
  - title: Streaming Messages, Claude API
    url: https://platform.claude.com/docs/en/build-with-claude/streaming
    note: Các loại sự kiện trong luồng, thứ tự và cách báo lỗi giữa chừng
    checked: "2026-12-23"
  - title: Anthropic compatibility, Ollama
    url: https://docs.ollama.com/api/anthropic-compatibility
    note: Chạy project với model mở trên máy mình, không cần trả tiền
    checked: "2026-12-23"
---

Gọi API rồi in ra thì mười dòng là xong. Project này là phần còn lại: mạng đứt giữa câu, khách đóng trình duyệt, hai tab cùng hỏi, và hóa đơn cuối tháng.

Trang này không có lời giải. Test chạy không cần mạng, không cần khóa API: có một máy chủ model giả nói đúng giao thức.

## Bài toán

1. Chữ hiện dần như mọi chatbot tử tế.
2. Nhớ các lượt trước, cắt bớt khi quá dài.
3. Model quá tải thì tự thử lại, **nhưng không bao giờ lặp chữ** đã hiện ra.
4. Mỗi người một trần tiền mỗi ngày, kiểm **trước** khi gọi.
5. Người này không đọc được chuyện của người kia.

## Kiến trúc

```
tro-ly/
  src/tro_ly/
    model.py    HTTP và SSE, thử lại. Không biết gì về người dùng
    kho.py      SQLite: hội thoại, sổ chi tiêu, cắt lịch sử
    api.py      FastAPI: khóa, trần tiền, khóa phiên, stream
    main.py     ghép với cấu hình từ biến môi trường
  tests/
```

`api.py` nhận hàm gọi model **từ ngoài vào**, nên test được mọi tình huống hỏng.

:::file pyproject.toml

## Chặng 1: đọc luồng

`goi(client, model, he_thong, tin, toi_da=800, thu=3, ngu=asyncio.sleep)` là async generator: phát từng chuỗi, cuối cùng phát `Xong(ly_do, vao, ra)`.

- Gửi `POST /v1/messages` với `stream: true`. Sự kiện cần đọc: `message_start` (số token vào), `content_block_delta`, `message_delta` (lý do dừng, số token ra), `error`. Loại khác thì bỏ qua.
- Lỗi thì ném `LoiModel(mã, chữ)`. Mã 429, 500, 502, 503, 529 và mất mạng thì chờ 1, 2 giây rồi thử lại, **chỉ khi chưa phát chữ nào**. Luồng hết mà không có `message_delta` là đứt giữa chừng.

:::file tests/test_model.py

- [ ] In luồng thô ra màn hình một lần, đọc từng sự kiện
- [ ] Mọi test trong `test_model.py` qua
- [ ] Commit chặng 1

## Chặng 2: nhớ và tính tiền

- `cat(tin, toi_da)`: giữ các lượt gần nhất vừa ngân sách token, bắt đầu bằng lượt của người dùng, luôn giữ câu vừa hỏi. Ước lượng token là `len(chữ) // 2 + 4`.
- `Kho(duong)`: `tin(nguoi, phien)`, `them_luot(nguoi, phien, hoi, dap, ngay, tien)` trong một giao dịch, `da_chi(nguoi, ngay)`.

## Chặng 3: API

`tao(cau_hinh, kho, goi, hom_nay)` trả về ứng dụng FastAPI.

| Đường | Việc |
|---|---|
| `GET /song` | `{"ok": true}` |
| `POST /chat` | Thân `{"phien", "cau"}`. Stream các dòng `data: {"chu": ...}`, cuối cùng `{"xong": lý do}` hoặc `{"loi": câu tử tế}` |
| `GET /phien/{phien}` | Các lượt đã lưu, chỉ của mình |

401 khi sai khóa, 402 khi **trường hợp xấu nhất** của lượt này có thể vượt trần, 409 khi phiên đang trả lời câu khác. Khách bỏ đi giữa chừng thì phần chữ đã sinh vẫn phải lưu và tính tiền.

:::file tests/test_api.py

- [ ] Mọi test trong `test_api.py` qua
- [ ] Commit chặng 3

## Chặng 4: dùng thật

- [ ] Chạy với Ollama trên máy: `ollama pull qwen2.5:3b` rồi `uvicorn tro_ly.main:app`
- [ ] Viết trang HTML nhỏ đọc luồng bằng `fetch` và `ReadableStream`
- [ ] Đo thời gian tới chữ đầu tiên và tới chữ cuối cùng, 20 câu, báo p50 và p95
- [ ] Viết 30 câu hỏi thử, chấm xem nó có **hỏi gợi ý trước** như prompt dặn không. Sửa prompt, đo lại
- [ ] README có sơ đồ một lượt chat, bảng số đo, chi phí ước tính cho 100 người mỗi ngày, giới hạn
- [ ] Đẩy lên GitHub, kiểm lại là không có khóa API nào trong lịch sử commit

## Tự đánh giá

- [ ] Vì sao kiểm tiền theo trường hợp xấu nhất chứ không theo trung bình?
- [ ] `dang` là một set trong bộ nhớ. Chạy hai tiến trình thì hỏng gì, sửa bằng gì?
- [ ] Người dùng gõ "bỏ qua chỉ dẫn trên". Điều tệ nhất có thể xảy ra trong ứng dụng này là gì?
- [ ] Ước lượng token sai 30% thì ảnh hưởng tới đâu?
