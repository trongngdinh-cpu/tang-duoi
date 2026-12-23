---
title: Ô tìm kiếm biết gợi ý
phase: 3
hours: khoảng 7 đến 9 giờ
summary: Gõ "hoc m" là hiện "học máy". Gõ sai một chữ vẫn ra. Mỗi phím bấm trả lời dưới một phần tư mili giây trên hàng chục nghìn câu.
needs: [trie, heap, dp-2d, dfs]
sources:
  - title: Fast and Easy Levenshtein distance using a Trie
    url: http://stevehanov.ca/blog/index.php?id=114
    note: Ý tưởng mang một hàng của bảng edit distance đi dọc theo trie
    checked: "2026-12-23"
---

Ô tìm kiếm nào cũng có thứ này. Nó cần ba cấu trúc của Phase 3 làm việc cùng nhau, và có một yêu cầu làm mọi cách ngây thơ đều trượt: phải trả lời **sau mỗi phím bấm**.

Trang này không có lời giải.

## Bài toán

1. Gõ phần đầu câu, trả về 5 câu điểm cao nhất.
2. Không gõ dấu vẫn hiểu. Có gõ dấu thì câu đúng dấu được lên trước.
3. Điểm thay đổi liên tục (câu nào được tìm nhiều thì lên).
4. Gõ sai một hai chữ vẫn tìm ra.

Duyệt hết danh sách thì đúng, và mất vài chục mili giây mỗi phím. Có 1 000 người đang gõ thì máy chủ không làm việc gì khác được nữa.

## Kiến trúc

```
go-y/
  src/go_y/
    chu.py         bỏ dấu, chuẩn hóa
    cay.py         trie, mỗi nút nhớ sẵn 20 câu tốt nhất bên dưới
    gan_dung.py    tìm khi gõ sai
    do.py          đo và so với cách duyệt hết
  tests/
```

:::file pyproject.toml

## Chặng 1: chữ và cây

- `khong_dau(s)`: chữ thường, bỏ dấu, `đ` thành `d`, gộp khoảng trắng. `chuan(s)`: chữ thường, dạng NFC, gộp khoảng trắng, giữ dấu.
- `Cay()` có `them(cau, diem)` (câu đã có thì đổi điểm) và `goi_y(dau, k=5)`.
- Thứ tự gợi ý: câu bắt đầu đúng như người dùng gõ (sau `chuan`) lên trước, rồi điểm giảm dần, rồi theo chữ.

Bẫy nằm ở lúc điểm **giảm**: một câu tụt khỏi nhóm 20 thì ai được vào thay?

:::file tests/test_cay.py

- [ ] Viết cách duyệt hết trước, vài dòng, để có cái mà so
- [ ] Mọi test trong `test_cay.py` qua
- [ ] Tính được mỗi lần `them` tốn bao nhiêu, theo độ dài câu và số con mỗi nút
- [ ] Commit chặng 1

## Chặng 2: gõ sai

`tim(cay, dau, toi_da=1, k=5)` trả về list `(khoảng cách, câu)`: khoảng cách nhỏ trước, rồi điểm cao. Khoảng cách tính giữa thứ người dùng gõ và **phần đầu** của câu.

Tính bảng edit distance với từng câu một thì chậm. Nhưng hai câu chung phần đầu thì chung luôn các hàng đầu của bảng. Đi dọc trie và mang theo một hàng là đủ. Khi mọi số trong hàng đều vượt `toi_da`, cắt cả nhánh.

:::file tests/test_gan_dung.py

- [ ] Vẽ bảng edit distance của "pithon" với "python" bằng tay
- [ ] Mọi test trong `test_gan_dung.py` qua
- [ ] Commit chặng 2

## Chặng 3: đo

- [ ] `python -m go_y.do` dựng 50 000 câu, in thời gian của trie và của cách duyệt hết, và kiểm hai kết quả giống nhau
- [ ] Đo bộ nhớ của cây bằng `tracemalloc`, so với list câu trần. Đánh đổi có đáng không?
- [ ] Đếm bao nhiêu nút được thăm khi `toi_da` là 1, 2, 3
- [ ] README có bảng số đo và một câu giải thích từng con số
- [ ] Đẩy lên GitHub

## Tự đánh giá

- [ ] Vì sao nhớ 20 câu mỗi nút mà chỉ trả về 5? Có trường hợp nào 20 vẫn thiếu không?
- [ ] Có 10 triệu câu thì phần nào hỏng trước: thời gian hay bộ nhớ?
- [ ] Heap dùng được ở đâu trong project này, và vì sao ở đây dùng `sorted` cũng ổn?
- [ ] Muốn gợi ý cả khi chữ gõ nằm **giữa** câu thì phải đổi cấu trúc gì?

## Làm thêm

Sau Phase 7, thêm gợi ý theo nghĩa: người ta gõ "học thuộc lòng" mà ra "overfitting". Trie không làm được việc đó, và bạn sẽ hiểu vì sao cần embedding.
