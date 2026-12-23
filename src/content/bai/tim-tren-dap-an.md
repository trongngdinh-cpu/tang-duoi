---
title: Binary Search trên đáp án
phase: 3
order: 6
summary: Không có dãy nào để tìm, nhưng câu trả lời vẫn nằm trên một dãy Sai Sai Sai Đúng Đúng Đúng.
pattern: tìm điểm đổi từ Sai sang Đúng
needs: [binary-search]
mainTask: an-chuoi
lab:
  id: tim-tren-dap-an
  title: Binary Search trên đáp án
  text: Tìm tốc độ nhỏ nhất mà vẫn kịp giờ, chỉ bằng vài lần thử.
videos:
  - "U2SozAs9RzA | Koko Eating Bananas - Binary Search - Leetcode 875 - Python | NeetCode | Xem sau khi nộp bài chính | Đúng bài chính, phần đầu so cách thử lần lượt với cách chia đôi. | Vì sao cận trên là nải nhiều chuối nhất?"
sources:
  - "bisect, tham số key | https://docs.python.org/3/library/bisect.html | bisect_left nhận hàm key nên tìm được điểm đổi của một điều kiện"
---

# 1. Dãy nằm ở đâu
> Bạn cần chọn tốc độ gõ ít mệt nhất mà vẫn kịp nộp bài.

:::hoi doan-1 tay
Tốc độ 40 từ mỗi phút thì kịp. Vậy tốc độ 50 thì sao?
- [x] Chắc chắn kịp :: Nhanh hơn thì không thể trễ hơn. Từ một lần thử, bạn biết kết quả của mọi tốc độ lớn hơn.
- [ ] Phải thử mới biết :: Không cần. Đây là điều cho phép bỏ cả một nửa.
- [ ] Chắc chắn trễ :: Ngược lại.
:::

:::hoi nhac-1 tay
Nhắc bài Binary Search. Bài Vị trí chèn trả về ô nào?
- [ ] Ô chứa đúng số cần tìm :: Số đó có thể không có trong dãy.
- [x] Ô đầu tiên có giá trị không nhỏ hơn x :: Tức là ô đầu tiên thỏa một điều kiện. Bài này bỏ luôn dãy số, chỉ giữ điều kiện.
- [ ] Ô cuối cùng nhỏ hơn x :: Đó là ô ngay trước nó.
:::

# 2. Vặn nước vòi sen
> Bạn vặn dần cho tới lúc vừa đủ ấm.

Đặt núm ở giữa: lạnh quá. Vậy mọi mức thấp hơn cũng lạnh, khỏi thử. Đặt giữa nửa còn lại: ấm rồi. Vậy mức ấm **đầu tiên** nằm ở đây hoặc thấp hơn.

Bạn đang tìm trên dãy *Lạnh, Lạnh, Lạnh, Ấm, Ấm, Ấm* mà không hề viết dãy đó ra. Mỗi lần vặn núm chính là một lần đọc một ô.

# 3. Khi nào dùng được
> Có đúng hai điều cần kiểm tra.

1. **Kiểm tra một đáp án thì dễ.** "Tốc độ v có kịp không" chỉ cần cộng lại. Còn "tốc độ nhỏ nhất là bao nhiêu" thì khó trả lời thẳng.
2. **Kết quả kiểm tra chỉ đổi đúng một lần.** Sai hết rồi Đúng hết, không xen kẽ.

Dấu hiệu trong đề: *nhỏ nhất sao cho vẫn*, *lớn nhất mà không vượt quá*, *chia sao cho phần lớn nhất là nhỏ nhất*.

Chi phí là O(chi phí kiểm tra × log của khoảng đáp án). Khoảng rộng một tỷ cũng chỉ thử 30 lần.

:::hoi vi-sao tay
Câu hỏi nào **không** dùng được cách này?
- [ ] Sức chở nhỏ nhất của tàu để giao hết hàng trong 5 ngày :: Chở được nhiều hơn thì không thể mất nhiều ngày hơn. Đổi đúng một lần.
- [x] Learning rate nào cho accuracy cao nhất :: Accuracy tăng rồi giảm, không có dạng Sai hết rồi Đúng hết. Phải thử nhiều điểm.
- [ ] Batch size lớn nhất vừa bộ nhớ GPU :: Bạn đã làm ở bài Binary Search.
:::

## Từ "tìm trong dãy" sang "tìm trong câu trả lời"

Binary Search không thật sự cần một dãy số. Nó chỉ cần một câu hỏi **đúng hay sai** có tính chất: đã đổi từ Sai sang Đúng thì không đổi lại. Người ta gọi là **đơn điệu** (*monotonic*).

Viết đề bài thành câu hỏi đó trước, rồi mới viết code:

| Đề bài | Câu hỏi có hay không |
|---|---|
| Tốc độ nhỏ nhất để kịp giờ | "Tốc độ v có kịp không?" |
| Xe tải nhỏ nhất chở hết trong 5 ngày | "Xe chở được c tấn có đủ không?" |
| Batch lớn nhất vừa GPU | "Batch b có bị tràn không?" |
| Phiên bản đầu tiên bị lỗi | "Phiên bản v có lỗi không?" |

Kiểm tính đơn điệu bằng một câu: *nếu v được thì v lớn hơn có chắc chắn được không?* Tốc độ cao hơn thì kịp hơn, đúng. Nhưng "learning rate v có tốt không" thì không: cao quá lại hỏng. Bài đó không dùng cách này được.

**Khoảng ban đầu** phải chắc chắn chứa đáp án. Đầu thấp là giá trị nhỏ nhất có nghĩa, đầu cao là giá trị chắc chắn thỏa.

# 4. Chia đôi khoảng đáp án
> Dãy phía trên là các đáp án có thể, không phải dữ liệu vào.

:::thuat khoa=an-chuoi
## Tốc độ nhỏ nhất mà vẫn kịp
goi: toc_do(nai, gio)
nhap: nai = [3, 6, 7, 11] :: Số quả của mỗi nải
nhap: gio = 8 :: Số giờ có
mau: Vừa đủ giờ | gio=4
mau: Dư giờ | gio=30
mau: Một nải | nai=[9] | gio=4
kiem: 1 <= len(nai) <= gio and 1 <= min(nai) and max(nai) <= 16 :: Số giờ không được ít hơn số nải, mỗi nải từ 1 tới 16 quả.
ve: day list(range(1, max(nai) + 1)) | tro=trai,phai | vung=lo-1,hi-1 | sang=v-1 | ten=Các tốc độ có thể
ve: tu can | ten=Số giờ ăn hết từng nải ở tốc độ đang thử
bien: lo, hi, v, tong
---
def toc_do(nai, gio):
    lo, hi = 1, max(nai)  #= Đáp án nằm từ 1 tới nải lớn nhất  #: Chậm nhất là 1 quả mỗi giờ. Nhanh hơn {hi} thì vô ích, vì mỗi giờ chỉ ăn một nải.
    while lo < hi:  #= Còn hơn một đáp án thì lặp
        v = (lo + hi) // 2  #= Thử tốc độ ở giữa  #: Thử tốc độ {v}.
        can = {f"nải {i}: {x} quả": (x + v - 1) // v for i, x in enumerate(nai)}
        tong = sum(can.values())  #= Cộng số giờ cần  #+ lần thử  #: Tốc độ {v} cần {tong} giờ, có {gio} giờ.
        if tong <= gio:  #?? Cần {tong} giờ, có {gio} giờ. Đáp án nằm ở đâu? | Từ {lo} tới {v} | Từ {v + 1} tới {hi}
            hi = v  #= Kịp: đáp án là v hoặc nhỏ hơn  #: Kịp. Giữ lại {v} vì có thể chính nó là đáp án.
        else:
            lo = v + 1  #= Không kịp: phải nhanh hơn v  #: Không kịp. Mọi tốc độ tới {v} đều không kịp, bỏ hết.
    return lo  #= Chỉ còn một đáp án  #: Chỉ còn {lo}. Đó là tốc độ nhỏ nhất mà vẫn kịp.
:::

Để ý khác biệt với Binary Search thường: khi kịp thì `hi = v`, **không** trừ 1, vì v có thể chính là đáp án. Và vòng lặp dừng khi `lo == hi`, nên điều kiện là `lo < hi`.

# 5. Tự code
> Viết hàm kiểm tra trước, rồi mới viết phần chia đôi.

:::code an-chuoi
:::

# 6. Trong AI: mức nén nặng nhất mà vẫn đạt chất lượng
> Mỗi lần thử là chạy lại cả bộ đánh giá, nên càng ít lần càng tốt.

:::chay chon_nguong.py
# Điểm của từng đoạn tài liệu, và người chấm có thấy nó liên quan không
diem = [(0.91, True), (0.84, True), (0.77, False), (0.71, True), (0.55, False), (0.42, False), (0.30, True), (0.12, False)]  #: Mỗi cặp là điểm của máy và đánh giá của người.

def tim_thay(nguong):  #: Đặt ngưỡng cao thì giữ được ít hơn. Tỉ lệ này chỉ giảm khi ngưỡng tăng, nên đơn điệu.
    """Tỷ lệ tài liệu liên quan còn giữ được khi chỉ lấy điểm >= ngưỡng."""
    giu = sum(dung for d, dung in diem if d >= nguong)  #: `dung` là `True` hoặc `False`, cộng lại thành số lượng.
    return giu / sum(dung for _, dung in diem)  #: Chia cho tổng số tài liệu liên quan. Phase 5 gọi con số này là *recall*.

lo, hi, lan = 0, 100, 0  #: Tính theo phần trăm nguyên để khỏi dính sai số của số thực.
while lo < hi:
    giua = (lo + hi + 1) // 2  #: Cộng 1 trước khi chia để làm tròn **lên**. Khi `lo` và `hi` sát nhau mà làm tròn xuống thì `giua` bằng `lo`, và `lo = giua` không đổi gì cả: lặp mãi.
    lan += 1
    if tim_thay(giua / 100) >= 0.75:
        lo = giua  #: Mức này đạt, nên nó có thể là đáp án, phải giữ lại.
    else:
        hi = giua - 1  #: Mức này không đạt, bỏ hẳn.
print(f"Ngưỡng cao nhất vẫn giữ 75% tài liệu liên quan: {lo / 100}, sau {lan} lần thử")
:::

Đoạn này tìm giá trị **lớn nhất** nên có hai chỗ khác: lấy giữa phải cộng 1, và khi đạt thì `lo = giua`. Bước 7 cho thấy quên cộng 1 thì chuyện gì xảy ra.

# 7. Lỗi hay gặp
> Hầu hết là vòng lặp không bao giờ dừng.

:::hoi loi-1 tay
Tìm giá trị lớn nhất thỏa điều kiện, viết như dưới. Với `lo = 3`, `hi = 4` và `dat(3)` là True thì sao?
```
while lo < hi:
    giua = (lo + hi) // 2
    if dat(giua):
        lo = giua
    else:
        hi = giua - 1
```
- [ ] Trả về 4 :: `giua` luôn là 3 nên số 4 không bao giờ được thử.
- [x] Lặp mãi :: `(3 + 4) // 2` là 3, rồi `lo = 3`. Không có gì thay đổi. Khi có nhánh `lo = giua` thì phải lấy giữa nghiêng về bên phải: `(lo + hi + 1) // 2`.
- [ ] Trả về 3 :: Muốn dừng thì `lo` phải bằng `hi`, mà điều đó không xảy ra.
:::

:::hoi loi-2 tay
Vì sao cận dưới của tốc độ là 1 chứ không phải 0?
- [ ] Vì list trong Python bắt đầu từ 0 nên tốc độ phải lệch đi một ô :: Đây là tốc độ, không phải chỉ số.
- [x] Vì tốc độ 0 làm phép chia bị lỗi, và cũng không thể là đáp án :: Luôn hỏi: hai đầu của khoảng có phải là đáp án hợp lệ không.
- [ ] Vì 1 nhanh hơn 0 :: Đúng nhưng không phải lý do.
:::

# 8. Bài tập
> Với mỗi bài, nói ra điều kiện nào đổi từ Sai sang Đúng.

:::baitap can-nguyen suc-cho-tau chia-tong-nho-nhat
:::

# 9. Kiểm tra
> Đừng học thuộc hai kiểu vòng lặp. Hãy tự suy ra.

:::giaithich giai-thich
Làm sao nhận ra một bài dùng được Binary Search trên đáp án?
- Đề hỏi giá trị nhỏ nhất hoặc lớn nhất thỏa một điều kiện.
- Cho trước một giá trị thì kiểm tra thỏa hay không khá dễ.
- Kết quả kiểm tra chỉ đổi một lần khi giá trị tăng dần.
- Biết được cận dưới và cận trên của đáp án.
:::

:::hoi kt-1 tay
Khoảng đáp án từ 1 tới 1 000 000 000, mỗi lần kiểm tra tốn O(n). Tổng là bao nhiêu?
- [ ] O(n) :: Phải kiểm tra nhiều lần.
- [x] Khoảng 30 × n :: log₂ của một tỷ là 30, mỗi lần tốn n.
- [ ] O(n²) :: Số lần thử không phụ thuộc n.
:::
