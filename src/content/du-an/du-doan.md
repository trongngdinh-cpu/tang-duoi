---
title: Dự đoán có kèm bằng chứng
phase: 5
hours: khoảng 8 đến 10 giờ
summary: Đưa vào một file CSV bất kỳ, ra một mô hình và một tờ khai nói thẳng nó có hơn đoán bừa hay không.
needs: [chia-tap, cross-validation, gradient-boosting, thuc-nghiem, feature-engineering]
sources:
  - title: Common pitfalls and recommended practices, scikit-learn
    url: https://scikit-learn.org/stable/common_pitfalls.html
    note: Rò rỉ dữ liệu trong tiền xử lý, và cách pipeline chặn nó
    checked: "2026-12-23"
  - title: Model Cards for Model Reporting
    url: https://arxiv.org/abs/1810.03993
    note: Ý tưởng tờ khai cho mỗi mô hình
    checked: "2026-12-23"
---

Gọi `fit` rồi `predict` là việc của năm dòng. Project này làm phần còn lại, phần mà người ta trả lương cho: **chứng minh** con số bạn đưa ra là thật.

Trang này không có lời giải. Có một bài test cho dữ liệu hoàn toàn ngẫu nhiên vào, và chương trình của bạn phải dám nói "không đoán được".

## Bài toán

Chương trình nhận một file CSV và tên cột cần đoán, rồi:

1. Tự nhận ra là phân lớp hai nhãn hay hồi quy.
2. Bỏ cột mã số, báo cột nghi rò rỉ.
3. So ít nhất ba mô hình, trong đó có một **mốc** đoán bừa.
4. Chọn mô hình **đơn giản nhất** mà không ai hơn nó một cách chắc chắn.
5. Ghi ra mô hình đã train và một tờ khai đọc được.

## Kiến trúc

```
du-doan/
  src/du_doan/
    du_lieu.py     đọc, nhận loại bài toán, tìm cột lạ
    mo_hinh.py     pipeline tiền xử lý và các mô hình
    danh_gia.py    cross-validation, bootstrap, chọn
    main.py        ghép lại, viết tờ khai
  tests/
```

:::file pyproject.toml

## Chặng 1: nhìn dữ liệu bằng con mắt nghi ngờ

| Hàm | Việc |
|---|---|
| `doc(file, dich)` | Trả về `(X, y)`, bỏ dòng thiếu nhãn, đánh số lại. Không có cột đó, hoặc còn dưới 50 dòng thì `ValueError` |
| `loai(y)` | `"phan-lop"` khi đúng hai giá trị, `"hoi-quy"` khi là số có trên 10 giá trị, khác nữa thì `ValueError` |
| `cot_ma(X)` | Cột không phải số thực mà trên 95% giá trị khác nhau |
| `nghi_ro_ri(X, y, nguong=0.98)` | Cột nào **một mình** đã đoán được với AUC hoặc R² từ ngưỡng trở lên, đo bằng cross-validation một cây nhỏ |

:::file tests/test_du_lieu.py

- [ ] Tìm một bảng thật để làm: giá phòng trọ bạn tự thu, hoặc một bảng trên Kaggle hay UCI
- [ ] Mọi test trong `test_du_lieu.py` qua
- [ ] Kể được một ví dụ cột rò rỉ trong chính bảng của bạn, hoặc giải thích vì sao không có
- [ ] Commit chặng 1

## Chặng 2: không tự lừa mình

- `tao(X, loai)`: dict tên → mô hình, từ đơn giản tới phức tạp: `"mốc"`, `"tuyến tính"`, `"gradient boosting"`. Điền ô trống, chuẩn hóa, one-hot đều nằm **trong** pipeline.
- `du_doan_cheo(mh, X, y, loai, k=5, hat=0)`: dict tên → dự đoán từng dòng, mỗi dòng do mô hình chưa thấy nó đoán. Mọi mô hình dùng chung cách chia.
- `bang(y, du_doan, loai)`: DataFrame cột `mô hình`, `sai số`, `giảm`, `từ`, `tới`, `hơn mốc`. Sai số là log loss hoặc sai số tuyệt đối. `từ`, `tới` là khoảng 95% của mức giảm, bằng **paired bootstrap** 2 000 lần.
- `chon(b, y, du_doan, loai)`: đi từ đơn giản tới phức tạp, chỉ đổi khi mô hình sau hơn **chắc chắn** (cận dưới lớn hơn 0).

:::file tests/test_danh_gia.py

- [ ] Mọi test trong `test_danh_gia.py` qua
- [ ] Thử cố ý chuẩn hóa **trước** khi chia fold. Điểm đẹp lên bao nhiêu trên bảng của bạn?
- [ ] Commit chặng 2

## Chặng 3: tờ khai

`chay(file, dich, ra)` ghi `mo_hinh.joblib` và `the.md`, trả về dict `bang`, `chon`, `bo`, `nghi`. Khi mốc thắng, tờ khai phải có câu "Đừng đem dùng".

:::file tests/test_main.py

- [ ] Mọi test trong `test_main.py` qua
- [ ] Đưa tờ khai cho một người không học AI đọc. Họ hiểu được gì?
- [ ] Commit chặng 3

## Chặng 4: đào sâu vào lỗi

- [ ] Lấy 20 dòng sai nhiều nhất, đọc từng dòng, ghi ra ba kiểu lỗi
- [ ] Sửa một kiểu bằng một cột mới, đo lại bằng đúng bảng cũ. Khoảng tin cậy có nằm hẳn trên 0 không?
- [ ] Bảng bỏ thử: tắt từng cột tự tạo, đo lại
- [ ] README có câu hỏi cần trả lời, dữ liệu từ đâu, bảng kết quả, ba kiểu lỗi, giới hạn
- [ ] Đẩy lên GitHub

## Tự đánh giá

- [ ] Vì sao so theo cặp trên cùng dòng thì khoảng tin cậy hẹp hơn hẳn?
- [ ] Đổi `hat` mà mô hình được chọn cũng đổi. Bạn kết luận gì?
- [ ] Dữ liệu theo thời gian thì `du_doan_cheo` sai ở đâu, phải chia thế nào?
- [ ] Mô hình 95% chính xác trên bảng có 95% nhãn "không". Mốc của bạn bắt được chuyện này bằng cách nào?
