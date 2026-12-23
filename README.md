# Tầng Dưới

Web tự học AI Engineering bằng tiếng Việt. Mỗi bài đi theo 10 bước: đoán, hiểu, nhìn cơ chế chạy, tự code, tự giải thích.

**Đã có trên web:** Phase 1 Python (25 bài), Phase 2 CS fundamentals (14), Phase 3 DSA (26), Phase 4 Toán cho AI (17), Phase 5 Machine Learning (19), Phase 6 Deep Learning (13), Phase 7 NLP và LLM (17, có mini GPT chạy trong trang), Phase 8 Ứng dụng LLM (13), Phase 9 AI Agents (11), Phase 10 RAG (10), Phase 11 Đánh giá (9), Phase 12 Production (12). Tổng cộng 186 bài, 12 project cuối phase (mỗi phase một, có bộ test), 6 notebook PyTorch, 5 notebook chạy LLM thật, trang Thí nghiệm, Ôn tập, Tiến độ, Kho sách, Từ điển, Tin mới tự cập nhật mỗi sáng, đồng bộ giữa các máy.

Hai đường học: đầy đủ (186 bài) hoặc đường ngắn cho người cần đi thực tập sớm (96 bài). Biết rồi thì làm bài thử để bỏ qua một bài. Hết mỗi phase có bài kiểm tra trộn. Muốn luyện PyTorch thật thì có thư mục [`bai-tap-pytorch`](bai-tap-pytorch) làm trên máy.

## Chạy trên máy

Cần [Node.js](https://nodejs.org) 22.12 trở lên.

```bash
npm install
npm run dev
```

Mở http://localhost:4321.

## Đưa lên GitHub Pages

1. Tạo repo public tên `tang-duoi` trên GitHub, để trống, không thêm README.
2. Trong repo: Settings, Pages, mục Source chọn **GitHub Actions**.
3. Trong thư mục này:

```bash
git init -b main
git add .
git commit -m "Mốc 2: hết Phase 1, ôn tập, tiến độ, đồng bộ"
git remote add origin https://github.com/TEN-CUA-BAN/tang-duoi.git
git push -u origin main
```

Mỗi lần push lên `main`, GitHub chạy hết test rồi mới deploy. Test hỏng thì bản cũ vẫn giữ nguyên.

## Phím tắt

| Ở đâu | Phím | Làm gì |
|---|---|---|
| Mọi trang | `Ctrl K` hoặc `/` | Mở ô tìm |
| Trong bài | `←` `→` | Về bước trước, sang bước sau |
| Ô code | `Ctrl Enter` | Nộp bài hoặc chạy |
| Ôn tập | `1` tới `4`, `Enter` | Chọn đáp án, chọn mức nhớ, sang thẻ sau |

## Kiến trúc

```
src/content/bai/      Mỗi bài một file .md, đủ 10 bước. Trong khối :::chay, chữ sau "#: " cuối dòng là lời giảng cho dòng đó
src/tasks/            Đề bài, test case, gợi ý
src/solutions/        Lời giải mẫu, chỉ tải về khi đã mở khóa
src/lib/lessonFile.ts Đọc file bài học: câu hỏi, minh họa, bài tập
src/lib/kiemTra.ts    Ra đề kiểm tra cuối phase và bài thử để bỏ qua một bài
src/lib/tuDien.ts     Nhận ra thuật ngữ trong bài để mở hộp nghĩa. Danh sách từ ở src/data/tu-dien.ts
src/lib/de.ts         Tách đề dài thành việc cần làm và các luật
src/lib/giang.ts      Tách lời giảng ("#: " cuối dòng) ra khỏi code
src/data/duong-ngan.ts Các bài của đường ngắn, và lý do bỏ những bài còn lại
bai-tap-pytorch/      6 bài PyTorch làm trên máy, có test
src/lib/algos/        Thuật toán. Chỉ sinh ra danh sách bước, không biết gì về giao diện
src/lib/py/           Máy ảo, theo dõi bộ nhớ, bộ chấm code, luồng chạy Python (Pyodide)
src/lib/progress.ts   Cửa duy nhất để đọc và ghi tiến độ, tính mức của từng bài
src/lib/srs.ts        Lịch ôn thẻ theo FSRS
src/lib/sync.ts       Đồng bộ qua gist
src/lib/search.ts     Tìm kiếm toàn web: bỏ dấu, tên Việt và Anh của cùng một thứ, xếp hạng
src/pages/tim.json.ts Dựng danh mục tìm kiếm lúc build, trình duyệt chỉ tải khi mở ô tìm
src/lib/hoaVan.ts     Hoa văn của 12 tầng, sinh ra từ dữ liệu thật lúc build (lệnh Python, bit, gradient descent...)
src/components/MatCat.tsx  Khối 12 tấm ở trang chủ, cuộn thì tách ra. Hình dáng ở src/styles/trang-chu.css
src/scripts/          Thanh đầu trang: ô tìm, menu, số thẻ tới hạn. Không dùng React
src/components/       Player là bộ điều khiển chung, các Lab chỉ lo phần vẽ
```

Những quyết định đáng nhớ:

- **Thuật toán tách khỏi phần vẽ.** Vì mỗi bước là một ảnh chụp trạng thái nên lùi bước, tua và viết test đều dễ.
- **Minh họa bộ nhớ chạy code thật.** `mem_trace.py` dùng `sys.settrace`, nên giá trị và thứ tự luôn đúng như Python. Đáp án của câu đoán cũng lấy từ kết quả chạy.
- **Python chạy trong Web Worker.** Người học viết vòng lặp vô hạn thì sau 5 giây luồng đó bị tắt, trang không treo.
- **Gộp thay vì ghi đè.** Hai máy học khác nhau rồi đồng bộ thì việc đã làm ở cả hai đều được giữ.
- **Trang nào chỉ tải đồ của trang đó.** Đề bài và thẻ ôn được chia theo bài. Có test chặn việc vô tình kéo cả kho về trình duyệt.
- **Trang trí lấy từ chính nội dung.** Hoa văn mỗi tầng vẽ đúng thứ tầng đó dạy, và phần sáng lên là phần đã học. Dãy số ở chân trang là byte UTF-8 thật của tên trang. Có unit test đọc ngược hoa văn ra dữ liệu gốc.
- **Mỗi màn hình một việc.** Trang chủ mở ra chỉ có tiêu đề, một nút chính và khối 12 tầng. Chi tiết hiện dần khi cuộn. Khối vẽ bằng ma trận 2D trong CSS, không dùng WebGL, nên nhẹ và nét ở mọi cỡ màn hình.
- **Chuyển động chỉ để trả lời thao tác.** Ngoại lệ duy nhất: lần đầu mở trang chủ, 12 tầng được đặt xuống từ dưới lên, hết khoảng 1 giây. Sang bước sau thì trang tới từ bên phải, về bước trước thì từ bên trái, dưới 0,2 giây. Máy bật giảm chuyển động thì tắt hết.

## Thêm một bài

1. Tạo `src/content/bai/<id>.md`, theo mẫu bài có sẵn. Các khối `:::` được mô tả ở đầu `src/lib/lessonFile.ts`.
2. Tạo `src/tasks/<id>.ts` với một bài chính và ba bài tập, lời giải ở `src/solutions/<id bài tập>.py`. Mỗi lời giải phải có vài dòng giảng `#: `. Đề cấm dùng thứ gì thì khai báo để máy bắt được.
   Đáp án đúng của câu trắc nghiệm không được luôn là câu dài nhất: có test chặn.
3. Có khối `:::lab` hoặc `:::thuat` thì chạy `npm run gen:traces`.
4. Bài cần PyTorch: viết `notebooks/<tên>.py` (ô ngăn bằng `# %%`), chạy `python scripts/notebooks.py <tên>` để có `.ipynb` kèm kết quả, rồi đặt `:::notebook <tên>` vào bài.
5. Chạy `npm test`. Test sẽ chạy mọi code mẫu, mọi lời giải, và so đáp án đúng của các câu "In ra gì" với Python thật.

Đổi `vm_trace.py`, `mem_trace.py`, `programs.json` hoặc nâng phiên bản Pyodide thì cũng chạy `npm run gen:traces`.

## Test

```bash
npm run check                    # kiểu dữ liệu
npm test                         # thuật toán, tiến độ, đồng bộ, code mẫu, lời giải
npx playwright install chromium  # chỉ cần một lần
npm run test:e2e                 # luồng học thật trên trình duyệt, khoảng 5 phút
```

## Đồng bộ hai máy

Trang Tiến độ có hướng dẫn. Người học tự tạo token GitHub chỉ có quyền Gists. Token nằm trong `localStorage` của trình duyệt đó, chỉ gửi tới `api.github.com`, không nằm trong file xuất ra. Tiến độ nằm trong một gist ẩn: không hiện trong hồ sơ, nhưng ai có link thì mở được.

## Giới hạn đã biết

- Lời giải khóa ở mức giao diện. Repo public nên ai cũng đọc được trên GitHub. Khóa này để giúp người học, không phải để bảo mật.
- Lần đầu chạy code phải tải Python về trình duyệt, tổng khoảng 13 MB trước khi nén.
- Python trong trang không gọi mạng được. Bài HTTP dùng phản hồi có sẵn, phần gọi thật làm trên máy.
- Minh họa bộ nhớ nhận tối đa 45 dòng và 220 bước.
- Đồng bộ mới thử với GitHub giả lập trong test, chưa thử với tài khoản thật.
- Chưa thử trên iPhone thật, mới thử ở kích thước màn hình tương đương.
