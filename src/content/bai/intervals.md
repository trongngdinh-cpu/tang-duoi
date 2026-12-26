---
title: Intervals
phase: 3
order: 26
summary: Các khoảng thời gian chồng lên nhau. Xếp theo điểm đầu rồi quét một lượt là giải được gần hết.
pattern: xếp theo điểm đầu, quét đường
needs: [greedy, heap]
mainTask: gop-khoang
lab:
  id: intervals
  title: Intervals
  text: Gộp các khoảng chồng nhau, nhìn trên trục thời gian.
videos:
  - "44H3cEC2fFM | Merge Intervals - Sorting - Leetcode 56 | NeetCode | Xem sau khi nộp bài chính | Đúng bài chính, vẽ trên trục số. | Vì sao khi gộp phải lấy max của hai điểm cuối?"
sources:
  - "Merge Intervals | https://leetcode.com/problems/merge-intervals/ | Bài gốc của bài tự code"
---

# 1. Hai cuộc họp có đụng nhau không
> Cuộc A từ 9 tới 11. Cuộc B từ 10 tới 12.

:::hoi doan-1 tay
Điều kiện nào cho biết hai khoảng `[a, b]` và `[c, d]` **không** đụng nhau?
- [x] `b < c` hoặc `d < a` :: Một cuộc kết thúc trước khi cuộc kia bắt đầu. Đụng nhau là điều ngược lại, nghĩ theo hướng này dễ hơn nhiều.
- [ ] `a < c` và `b < d` :: Khoảng 9–11 và 10–12 thỏa điều kiện này mà vẫn đụng.
- [ ] `a != c` :: Bắt đầu khác giờ vẫn có thể đụng.
:::

:::hoi nhac-1 tay
Nhắc bài Greedy. Một phòng họp, muốn nhận nhiều cuộc nhất thì chọn theo tiêu chí nào?
- [ ] Bắt đầu sớm nhất :: Cuộc bắt đầu sớm nhất có thể kéo dài cả ngày.
- [x] Kết thúc sớm nhất :: Để lại nhiều thời gian nhất cho phần sau. Đã chứng minh bằng cách đổi chỗ.
- [ ] Ngắn nhất :: Có phản ví dụ với ba cuộc.
:::

# 2. Trải lịch ra một đường thẳng
> Đặt các thanh gỗ lên bàn theo thứ tự điểm đầu.

Khi các khoảng lộn xộn, mỗi khoảng phải so với mọi khoảng khác. Nhưng xếp theo **điểm đầu** rồi thì khoảng tiếp theo chỉ có thể đụng với phần đang mở ở ngay bên trái nó.

Tay trái giữ khoảng đang gộp. Tay phải lấy khoảng tiếp theo. Chạm nhau thì nối vào, không chạm thì đặt khoảng cũ xuống và cầm khoảng mới lên.

# 3. Hai công cụ
> Hầu hết bài về khoảng dùng một trong hai.

**Xếp theo điểm đầu rồi quét:** gộp khoảng, chèn khoảng, tìm chỗ trống. O(n log n).

**Tách thành sự kiện:** mỗi khoảng thành hai sự kiện, "có người vào" cộng 1 và "có người ra" trừ 1. Xếp mọi sự kiện theo thời gian rồi cộng dồn. Con số lớn nhất là số khoảng chồng nhau nhiều nhất. Dùng khi hỏi "cần bao nhiêu phòng", "lúc nào đông nhất".

:::hoi vi-sao tay
Vì sao xếp theo điểm đầu thì chỉ cần nhìn khoảng đang gộp, không cần nhìn các khoảng đã đặt xuống?
- [x] Khoảng đã đặt xuống kết thúc trước khi khoảng hiện tại bắt đầu, nên cũng trước mọi khoảng sau nữa :: Các khoảng sau có điểm đầu không nhỏ hơn. Không ai quay lại chạm được vào phần đã đóng.
- [ ] Vì các khoảng đã đặt xuống luôn ngắn hơn khoảng đang gộp, nên không thể chạm tới các khoảng còn lại :: Độ dài không liên quan.
- [ ] Vì đã xóa chúng rồi :: Chúng nằm trong kết quả.
:::

# 4. Quét từ trái sang phải
> Thanh cam là khoảng đang xét.

## Khi nào hai khoảng chạm nhau

Hai khoảng [a, b] và [c, d]. Nghĩ ngược cho dễ: chúng **không** chạm khi một cái kết thúc trước lúc cái kia bắt đầu, tức `b < c` hoặc `d < a`. Vậy chúng chạm khi `a <= d` và `c <= b`.

Xếp theo điểm đầu rồi thì khoảng sau luôn có `c >= a`, nên chỉ còn **một** điều phải hỏi: `c <= b`?

Đi bộ với `[1,3] [2,6] [8,9] [4,5]`. Xếp lại: `[1,3] [2,6] [4,5] [8,9]`.

| Xét | So với khoảng đang mở | Làm gì | Đang có |
|---|---|---|---|
| [1,3] | chưa có | mở mới | `[1,3]` |
| [2,6] | 2 ≤ 3, chạm | nới tới max(3, 6) | `[1,6]` |
| [4,5] | 4 ≤ 6, chạm | nới tới max(6, **5**) = 6 | `[1,6]` |
| [8,9] | 8 > 6 | mở mới | `[1,6] [8,9]` |

Dòng ba là lý do phải dùng `max`: khoảng sau có thể nằm **trọn bên trong**. Gán thẳng điểm cuối mới thì khoảng bị co lại.


:::thuat khoa=gop-khoang
## Gộp khoảng
goi: gop(sorted(ds))
nhap: ds = [[1, 4], [3, 6], [8, 10], [9, 9], [12, 14]] :: Các khoảng
mau: Lồng nhau | ds=[[1, 10], [2, 3], [4, 6]]
mau: Chạm đúng mép | ds=[[1, 4], [4, 7]]
mau: Không đụng nhau | ds=[[1, 2], [4, 5], [7, 8]]
kiem: 1 <= len(ds) <= 8 and all(a <= b for a, b in ds) :: Tối đa 8 khoảng, điểm đầu không lớn hơn điểm cuối.
ve: dai ds | sang=i | xong=range(i) | kq=ra | ten=Các khoảng, đã xếp theo điểm đầu
bien: dau, cuoi
---
def gop(ds):
    ra, i = [], 0  #= Xếp các khoảng theo điểm đầu  #: Đã xếp theo điểm đầu.
    for i, (dau, cuoi) in enumerate(ds):  #= Lấy từng khoảng
        if ra and dau <= ra[-1][1]:  #= Nó bắt đầu trước khi khoảng đang gộp kết thúc?  #?? Khoảng {dau}–{cuoi}, khoảng đang gộp kết thúc ở {ra[-1][1] if ra else "chưa có"}. Có chạm không? | Chạm, gộp vào | Không chạm, mở khoảng mới  #: Khoảng {dau}–{cuoi} so với {f"{ra[-1][0]}–{ra[-1][1]}" if ra else "chưa có gì"}. || Chạm nhau. || Không chạm.
            ra[-1][1] = max(ra[-1][1], cuoi)  #= Có: kéo điểm cuối tới chỗ xa hơn  #: Gộp vào, điểm cuối là {ra[-1][1]}.
        else:
            ra.append([dau, cuoi])  #= Không: mở một khoảng mới  #: Mở khoảng mới {dau}–{cuoi}.
    return ra  #: Còn {len(ra)} khoảng.
## Đông nhất bao nhiêu
goi: dong_nhat(sorted(ds))
nhap: ds = [[1, 4], [3, 6], [5, 9], [8, 10]] :: Các cuộc họp
mau: Nối tiếp nhau | ds=[[1, 3], [3, 5], [5, 7]]
mau: Tất cả cùng lúc | ds=[[1, 9], [2, 8], [3, 7]]
kiem: 1 <= len(ds) <= 8 and all(a < b for a, b in ds) :: Tối đa 8 cuộc, giờ đầu nhỏ hơn giờ cuối.
ve: dai ds | sang=[k for k, (a, b) in enumerate(ds) if a <= luc < b] | ten=Các cuộc họp, cam là đang diễn ra
ve: day [f"{'+' if d > 0 else '−'}{t}" for t, d in sk] | sang=j | ten=Các sự kiện theo giờ, + là vào, − là ra
bien: luc, dang, tot
---
def dong_nhat(ds):
    sk = sorted([(a, 1) for a, _ in ds] + [(b, -1) for _, b in ds])
    j, luc, dang, tot = 0, sk[0][0], 0, 0  #: Mỗi cuộc họp thành hai sự kiện: vào và ra.
    for j, (luc, d) in enumerate(sk):
        dang += d  #: Lúc {luc} có một cuộc {"bắt đầu" if d > 0 else "kết thúc"}. Đang có {dang} cuộc.
        tot = max(tot, dang)
    return tot  #: Cần {tot} phòng.
:::

Khi hai sự kiện cùng giờ, tuple `(3, -1)` đứng trước `(3, 1)`, nên người ra được tính trước người vào. Họp 1–3 rồi 3–5 dùng chung một phòng được.

# 5. Tự code: gộp khoảng
> Nhớ trường hợp khoảng nhỏ nằm trọn trong khoảng lớn.

:::code gop-khoang
:::

# 6. Trong AI: ghép các đoạn tài liệu liền nhau
> RAG tìm được 4 đoạn, 3 đoạn trong đó chồng lên nhau.

:::chay ghep_doan.py
van_ban = "Attention cho mỗi token nhìn mọi token khác. Chi phí tăng theo bình phương độ dài. KV cache giúp khỏi tính lại phần cũ."  #: Tài liệu gốc.
tim_duoc = [(46, 83), (0, 47), (80, 120), (0, 10)]  #: Bốn đoạn tìm được, ghi bằng vị trí ký tự đầu và cuối. Có đoạn chồng nhau, có đoạn nằm trọn trong đoạn khác.

ra = []
for a, b in sorted(tim_duoc):  #: `sorted` trên tuple so phần tử đầu trước, nên tự xếp theo điểm đầu.
    if ra and a <= ra[-1][1]:  #: Hỏi `ra` trước để không đọc `ra[-1]` của list rỗng.
        ra[-1][1] = max(ra[-1][1], b)  #: Nới điểm cuối. Vì phải sửa nên mỗi khoảng là list, không phải tuple.
    else:
        ra.append([a, b])

truoc = sum(b - a for a, b in tim_duoc)  #: Tổng ký tự nếu đưa hết cho LLM.
sau = sum(b - a for a, b in ra)
print(f"{len(tim_duoc)} đoạn, {truoc} ký tự → {len(ra)} đoạn, {sau} ký tự")
print(van_ban[ra[0][0]:ra[0][1]][:60] + "...")  #: Lấy lại đoạn văn từ vị trí. Nhờ giữ vị trí chứ không giữ chữ mà ghép được dễ như vậy.
:::

Không gộp thì LLM đọc lại cùng một câu nhiều lần, tốn token và dễ trích dẫn sai.

# 7. Lỗi hay gặp
> Quên `max` và quên mép.

:::hoi loi-1
In ra gì?
```
ds = [[1, 10], [2, 3], [5, 6]]
ra = [ds[0]]
for a, b in ds[1:]:
    if a <= ra[-1][1]:
        ra[-1][1] = b
    else:
        ra.append([a, b])
print(ra)
```
- [ ] [[1, 10]] :: Đó là kết quả đúng nếu dùng `max`.
- [x] [[1, 3], [5, 6]] :: Gộp 2–3 vào 1–10 mà gán thẳng điểm cuối là 3, làm khoảng bị co lại. Phải lấy `max(10, 3)`.
- [ ] [[1, 6]] :: Sau khi co về 1–3 thì 5–6 không còn chạm nữa.
:::

:::hoi loi-2 tay
Khoảng 1–4 và 4–7 có chạm nhau không?
- [ ] Luôn luôn có :: Với cuộc họp thì không: họp xong lúc 4 giờ, phòng trống cho cuộc 4 giờ.
- [ ] Luôn luôn không, vì một cái kết thúc đúng lúc cái kia bắt đầu :: Với đoạn văn bản hay dãy số nguyên thì nên gộp.
- [x] Tùy bài, phải hỏi lại đề :: Khác nhau đúng một dấu bằng: `<=` hay `<`. Trong phỏng vấn, hỏi câu này là điểm cộng.
:::

# 8. Bài tập
> Vẽ trục thời gian ra giấy cho mỗi bài.

:::baitap bo-it-nhat chen-khoang cho-trong-chung
:::

# 9. Kiểm tra
> Nói được vì sao phải xếp trước.

:::giaithich giai-thich
Vì sao xếp theo điểm đầu biến bài gộp khoảng từ O(n²) thành O(n log n)?
- Chưa xếp thì mỗi khoảng có thể chạm bất kỳ khoảng nào, phải so mọi cặp.
- Xếp rồi thì khoảng tiếp theo chỉ có thể chạm khoảng đang gộp.
- Khoảng đã đóng không bao giờ phải mở lại, nên quét một lượt là đủ.
- Chi phí còn lại chủ yếu là bước xếp.
:::

:::hoi kt-1 tay
Cần biết một server phải chịu nhiều nhất bao nhiêu yêu cầu cùng lúc, từ log giờ bắt đầu và kết thúc. Dùng cách nào?
- [ ] Gộp các khoảng chồng nhau lại rồi đếm xem còn bao nhiêu khoảng :: Gộp xong thì mất thông tin có mấy yêu cầu chồng nhau.
- [x] Tách thành sự kiện cộng 1, trừ 1 rồi cộng dồn :: Con số lớn nhất khi cộng dồn là đáp án.
- [ ] Tìm khoảng dài nhất :: Độ dài không nói lên số lượng cùng lúc.
:::
