---
title: Nén ảnh bằng đại số tuyến tính
phase: 4
hours: khoảng 6 đến 8 giờ
summary: Một bức ảnh là một ma trận. Tự viết SVD, giữ lại vài phần quan trọng nhất, và nhìn tận mắt "hạng thấp" nghĩa là gì.
needs: [tri-rieng, giam-chieu, bien-doi, numpy-co-ban]
sources:
  - title: We Recommend a Singular Value Decomposition, AMS
    url: https://www.ams.org/publicoutreach/feature-column/fcarc-svd
    note: Giải thích SVD bằng hình, có phần nén ảnh
    checked: "2026-12-23"
  - title: PGM Format Specification
    url: https://netpbm.sourceforge.net/doc/pgm.html
    note: Định dạng ảnh dùng trong project
    checked: "2026-12-23"
---

SVD có mặt ở khắp nơi trong AI: PCA, hệ gợi ý, và LoRA cũng là chuyện "một ma trận to gần bằng tích của hai ma trận gầy". Ở đây bạn thấy nó bằng mắt.

Trang này không có lời giải. Được dùng NumPy để nhân ma trận, nhưng **không được dùng** `np.linalg`. Bộ test có kiểm.

## Bài toán

Ảnh xám 1000x800 cần 800 000 con số. Nhưng các hàng cạnh nhau rất giống nhau, nên cả ảnh gần bằng tổng của vài chục "ảnh sọc" đơn giản:

$$
A \approx \sum_{i=1}^{k} \sigma_i \, u_i v_i^\top
$$

Giữ `k` bộ thì chỉ cần khoảng `k · (1000 + 800)` con số. Định lý Eckart-Young nói không cách nào khác với cùng `k` cho sai số nhỏ hơn.

## Kiến trúc

```
nen-anh/
  src/nen_anh/
    anh.py     đọc ghi PGM
    svd.py     trực giao hóa, lặp lũy thừa
    nen.py     đóng gói thành file, giải nén, đo PSNR
    main.py    dòng lệnh
  tests/
```

:::file pyproject.toml

## Chặng 1: SVD

- `truc_giao(A)`: Gram-Schmidt trên các cột. Trừ hai lần, vì trừ một lần thì sai số làm tròn còn lại khá nhiều. Cột phụ thuộc thì để thành 0.
- `svd(A, k, vong=60, hat=0)`: trả về `(U, S, Vt)`, `S` giảm dần.

Cách làm: lấy một khối cột ngẫu nhiên `V`, lặp `U = truc_giao(A V)`, `V = truc_giao(Aᵀ U)`. Đây là lặp lũy thừa của bài Trị riêng, chỉ khác là làm nhiều vector cùng lúc. Mang dư vài cột thì hội tụ nhanh hơn nhiều.

Chỗ khó: khi hai số kỳ dị gần bằng nhau, phép lặp trộn hai cột vào nhau. Tìm cách quay chúng lại cho vuông góc.

:::file tests/test_svd.py

- [ ] Làm bằng tay một ví dụ 2x2 trước
- [ ] Mọi test trong `test_svd.py` qua
- [ ] Vẽ sai số theo số vòng lặp. Vì sao nó giảm theo đường thẳng trên thang log?
- [ ] Commit chặng 1

## Chặng 2: nén

- `chon_k(S, giu)`: số bộ ít nhất để giữ phần `giu` của tổng bình phương.
- `nen(a, k)` ra bytes, `giai(b)` ra lại ảnh `uint8`. Trừ trung bình trước khi SVD. Mỗi cột của U và V lưu bằng 8 bit kèm một hệ số, giống bài Lượng tử hóa.
- `psnr(a, b)`: trên 30 dB là mắt thường khó thấy khác.
- File hỏng hoặc bị cắt thì ném `ValueError`.

:::file tests/test_nen.py

- [ ] Mọi test trong `test_nen.py` qua
- [ ] Commit chặng 2

## Chặng 3: thử với ảnh của bạn

Đổi ảnh sang PGM bằng GIMP hoặc `magick anh.jpg -colorspace Gray anh.pgm`.

- [ ] Nén một ảnh chụp người, một ảnh bàn cờ, một ảnh chụp màn hình chữ. Cái nào nén tốt nhất, và vì sao?
- [ ] Vẽ `S` của ba ảnh đó trên thang log
- [ ] So kích thước với JPEG ở cùng PSNR. JPEG thắng xa, và README nói được vì sao
- [ ] README có ảnh trước, sau với ba mức `k`, bảng số đo, và giới hạn
- [ ] Đẩy lên GitHub

## Tự đánh giá

- [ ] Xoay ảnh bàn cờ 45 độ thì nén kém hẳn. Vì sao?
- [ ] Cùng một phép tính này, ở PCA thì `u`, `v`, `σ` mang nghĩa gì?
- [ ] LoRA hạng 8 trên ma trận 4096x4096 tiết kiệm bao nhiêu lần?

## Làm thêm

Cắt ảnh thành ô 8x8 rồi SVD trên tập các ô thay vì cả ảnh. Bạn sẽ tới rất gần ý tưởng của JPEG, và của cả PCA trên dữ liệu.
