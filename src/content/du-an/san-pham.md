---
title: Đưa hệ thống AI lên production
phase: 12
hours: khoảng 15 đến 20 giờ
summary: Hỏi đáp tài liệu cho nhiều người, chạy bằng năm container. Bài nghiệm thu giết worker, tắt database, làm chết model, và hệ thống phải tự đứng dậy.
needs: [fastapi, docker, postgres, hang-doi, xac-thuc, do-luong, len-production]
sources:
  - title: Compose file reference, Docker
    url: https://docs.docker.com/reference/compose-file/services/
    note: healthcheck, depends_on, stop_grace_period
    checked: "2026-12-23"
  - title: pgvector
    url: https://github.com/pgvector/pgvector
    note: Kiểu vector, chỉ mục HNSW, và iterative scan khi có điều kiện lọc
    checked: "2026-12-23"
  - title: Psycopg 3, connection pools
    url: https://www.psycopg.org/psycopg3/docs/advanced/pool.html
    note: Hồ kết nối bất đồng bộ và cách nó tự hồi phục
    checked: "2026-12-23"
---

Đây là project cuối cùng của cả lộ trình. Mọi thứ trong đó bạn đã học, và gần hết đã tự viết một lần. Việc của bạn bây giờ là ghép chúng thành thứ **dựa vào được**.

Trang này không có lời giải cho code. Bài nghiệm thu thì đưa sẵn, và nó không nhẹ tay.

## Bài toán

Một API để nhiều người tải tài liệu lên rồi hỏi. Nghe giống project Phase 10, khác ở những câu sau:

1. Hai người dùng không bao giờ thấy tài liệu của nhau.
2. Tài liệu dài mất vài phút xử lý, API vẫn trả lời ngay.
3. Worker chết giữa chừng: không mất việc, không nhân đôi.
4. Database khởi động lại: hệ thống tự nối lại, không ai phải bấm gì.
5. Model chết: vẫn đưa được các đoạn liên quan.
6. Phát hành bản mới: người đang chờ câu trả lời vẫn nhận được.
7. Có chuyện thì nhìn log và số liệu là biết ở đâu.

## Kiến trúc

```
                 ┌────────┐      ┌───────┐
người dùng ────▶ │  web   │ ───▶ │ redis │  đếm lượt gọi
                 └───┬────┘      └───────┘
                     │  tài liệu, việc, đoạn, vector
                     ▼
                 ┌────────┐      ┌────────┐
                 │   db   │ ◀─── │ worker │ ──▶ model nhúng
                 └────────┘      └────────┘
```

PostgreSQL làm cả ba việc: dữ liệu, hàng đợi, kho vector. Ít thứ hơn thì ít thứ hỏng hơn. `di-tru` là container chạy một lần để đổi bảng rồi thoát.

Có sẵn **model giả** (`model_gia.py`) nói cùng giao thức với Ollama, và có nút để nó hỏng hay chậm theo ý bạn. Nhờ vậy cả hệ thống chạy thử được trên laptop không GPU.

:::file compose.yaml
:::file src/san_pham/model_gia.py

## Hợp đồng

| Đường | Việc |
|---|---|
| `GET /song` | Tiến trình còn sống. Không đụng tới database |
| `GET /san-sang` | Nối được database, không thì 503 |
| `POST /tai-lieu` | `{"ten", "chu"}`, tối đa một triệu ký tự. Trả 202 và `{"ma"}`. Có header `Idempotency-Key` thì gửi lại bao nhiêu lần cũng một mã |
| `GET /tai-lieu/{ma}` | `{"ten", "tt", "doan"}`, `tt` là `cho`, `xong` hoặc `hong`. Của người khác thì 404 |
| `DELETE /tai-lieu/{ma}` | 204, xóa sạch cả đoạn và vector |
| `POST /hoi` | `{"cau"}` ra `{"chu", "nguon": [{"ma", "so", "chu"}], "che_do"}`. `che_do` là `du` hoặc `chi-tim` khi model trả lời đã chết |
| `GET /metrics` | Số lượt theo đường và mã, histogram thời gian |

Khóa API gửi trong `Authorization: Bearer ...`. Sai thì 401, quá giới hạn mỗi phút thì 429 kèm `Retry-After`, mất database thì 503. Tạo người dùng bằng `docker compose exec web python -m san_pham.quan_tri them tên giới_hạn`, in ra khóa đúng một lần.

:::file tests/nghiem_thu.py

## Chặng 1: chạy được

- [ ] `docker compose up` có đủ năm dịch vụ, `/song` trả lời
- [ ] Đổi bảng bằng các bước có số, chạy lại lần hai không làm gì
- [ ] Đi hết một vòng: tạo người dùng, tải lên, chờ xong, hỏi, có nguồn
- [ ] `nghiem_thu.py cua hoi_dap trung` đạt
- [ ] Commit chặng 1

## Chặng 2: không mất, không trùng

- [ ] Tài liệu và việc được ghi trong **cùng một** giao dịch
- [ ] Worker nhận việc bằng `FOR UPDATE SKIP LOCKED`, có hạn, có nhịp tim, hỏng 5 lần thì vào hàng chết
- [ ] Đoạn mới và dấu "xong" cũng cùng một giao dịch
- [ ] `nghiem_thu.py worker hang_chet` đạt
- [ ] Commit chặng 2

## Chặng 3: đứng dậy được

- [ ] Mất database thì trả 503, có lại thì tự chạy tiếp, web và worker không cần khởi động lại
- [ ] Redis chết thì bỏ qua giới hạn, không từ chối khách
- [ ] Model chết thì trả các đoạn tìm được
- [ ] Nhận lệnh tắt thì làm nốt việc đang dở
- [ ] `nghiem_thu.py` đạt **toàn bộ**
- [ ] Commit chặng 3

## Chặng 4: lên thật

- [ ] GitHub Actions dựng cả cụm và chạy nghiệm thu cho mỗi pull request
- [ ] Nối với Ollama hoặc một API thật, chấm bằng công cụ của Phase 11 trên 40 câu của bạn
- [ ] Đưa lên một máy chủ thật có HTTPS. Bí mật không nằm trong repo và không nằm trong image
- [ ] Có sao lưu database hằng ngày, và bạn đã **khôi phục thử** một lần
- [ ] Đặt cảnh báo: tỉ lệ lỗi, p95, tuổi của việc cũ nhất trong hàng, tiền
- [ ] Thử tải tới khi nó gãy. README ghi nó gãy ở đâu và vì sao

## Chặng 5: kể lại

- [ ] Viết ADR (một trang cho mỗi quyết định): vì sao PostgreSQL làm hàng đợi, vì sao không Kubernetes, vì sao model đó
- [ ] Viết runbook cho ba cảnh báo: triệu chứng, cách kiểm, từng lệnh để giảm nhẹ
- [ ] Tự gây một sự cố, tập xử lý, rồi viết lại sau sự cố, không đổ lỗi cho ai
- [ ] README có sơ đồ, bảng số đo, chi phí mỗi tháng, giới hạn đã biết, hướng làm tiếp
- [ ] Cho 5 người thật dùng một tuần, ghi lại điều họ làm mà bạn không ngờ tới
- [ ] Đẩy lên GitHub

## Tự đánh giá

Trả lời được không cần mở code thì bạn đã sẵn sàng cho một buổi phỏng vấn.

- [ ] Kể đường đi của một câu hỏi, từ lúc gõ Enter tới lúc thấy câu trả lời, và chỗ nào có thể chậm
- [ ] Vì sao không được cầm kết nối database trong lúc chờ LLM?
- [ ] Worker chết **sau** khi ghi đoạn nhưng **trước** khi đánh dấu xong. Chuyện gì xảy ra trong thiết kế của bạn?
- [ ] Khách tăng 50 lần thì thứ gì gãy đầu tiên, thứ gì gãy thứ hai?
- [ ] Người dùng đòi xóa hết dữ liệu của mình. Còn sót ở những đâu?
- [ ] Nếu làm lại từ đầu, bạn sẽ bỏ bớt phần nào?
