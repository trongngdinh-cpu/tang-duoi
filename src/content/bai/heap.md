---
title: Heap
phase: 3
order: 15
summary: Luôn biết phần tử nhỏ nhất, thêm và lấy ra chỉ O(log n). Một cái cây nằm gọn trong một mảng.
pattern: hàng đợi ưu tiên, giữ k phần tử tốt nhất
needs: [cay, queue]
mainTask: heap-tu-viet
lab:
  id: heap
  title: Heap
  text: Cây và mảng là một. Xem phần tử mới nổi lên và phần tử cuối chìm xuống.
videos:
  - "hOjcdrqMoQ8 | Kth Largest Element in a Stream - Leetcode 703 - Python | NeetCode | Xem sau khi nộp bài K lớn nhất | Giải thích vì sao tìm số lớn lại dùng min-heap. | Vì sao heap chỉ cần giữ đúng k phần tử?"
sources:
  - "heapq | https://docs.python.org/3/library/heapq.html | Heap trong Python là một list bình thường, phần tử nhỏ nhất ở ô 0"
---

# 1. Phòng cấp cứu
> Bệnh nhân tới liên tục. Bác sĩ luôn khám người nặng nhất trước.

:::hoi doan-1 tay
Dùng list đã xếp theo độ nặng thì mỗi bệnh nhân mới tốn bao nhiêu?
- [ ] O(1) :: Phải tìm đúng chỗ chèn.
- [x] O(n), vì phải dời :: Tìm chỗ thì O(log n), nhưng chèn vào giữa phải dời các phần tử sau.
- [ ] O(n log n) :: Đó là khi xếp lại từ đầu, còn tệ hơn.
:::

:::hoi nhac-1 tay
Nhắc bài Cây. Cây nhị phân đầy từ trên xuống, từ trái sang, có 7 nút thì cao mấy tầng?
- [ ] 7 :: Đó là khi cây thành đường thẳng.
- [x] 3 :: 1 + 2 + 4 = 7. Heap luôn giữ đúng hình dạng này nên không bao giờ bị lệch.
- [ ] 4 :: Tầng thứ tư bắt đầu từ nút thứ 8.
:::

# 2. Sếp luôn giỏi hơn nhân viên dưới quyền
> Nhưng hai người khác phòng thì không ai so ai.

Trong **min-heap**, mỗi nút không lớn hơn hai con của nó. Chỉ vậy thôi. Suy ra gốc là số nhỏ nhất. Còn số nhỏ nhì? Chỉ biết nó là một trong hai con của gốc.

Heap xếp **vừa đủ** để biết ai đứng đầu, không phí công xếp hết. Đó là lý do nó rẻ hơn BST khi bạn chỉ cần phần tử nhỏ nhất.

Có người mới vào: đứng ở vị trí thấp nhất, giỏi hơn sếp thì đổi chỗ, cứ thế leo lên. Sếp tổng nghỉ: đưa người ở vị trí cuối cùng lên thay, rồi để người đó tụt xuống tới khi đúng chỗ.

# 3. Dùng khi nào
> Khi cứ phải hỏi đi hỏi lại "cái nào nhỏ nhất bây giờ".

| | Lấy nhỏ nhất | Thêm |
|---|---|---|
| List lộn xộn | O(n) | O(1) |
| List đã xếp | O(1) | O(n) |
| **Heap** | **O(log n)** | **O(log n)** |

Heap thắng khi thêm và lấy **xen kẽ** nhau: lập lịch việc, tìm đường ngắn nhất, trộn k dãy, giữ k kết quả tốt nhất. Nếu có sẵn hết dữ liệu và chỉ cần xếp một lần thì `sorted` đơn giản hơn.

# 4. Cây nằm trong mảng
> Không cần mũi tên. Con của ô i là ô 2i + 1 và 2i + 2, cha của ô i là (i − 1) // 2.

## Làm thử bằng tay

Heap `[1, 3, 2, 7, 4]` vẽ thành cây:

```
      1          ô 0
    /   \
   3     2       ô 1, 2
  / \
 7   4           ô 3, 4
```

**Thêm 0.** Đặt vào cuối, ô 5. Cha của ô 5 là ô (5−1)//2 = 2, giá trị 2. Vì 0 < 2 nên đổi chỗ, giờ ở ô 2. Cha là ô 0, giá trị 1. Vì 0 < 1 nên đổi tiếp. Lên tới gốc thì dừng. Hai lần đổi, đúng bằng số tầng.

**Lấy số nhỏ nhất.** Lấy gốc ra. Đưa phần tử **cuối mảng** lên gốc, vì bỏ phần tử cuối thì mảng không bị thủng. Rồi cho nó chìm xuống, mỗi lần đổi với con nhỏ hơn.

Vì sao cất được cây vào mảng mà không cần mũi tên? Vì heap luôn điền **đầy từng tầng, từ trái sang phải**, không có lỗ hổng. Nhờ vậy vị trí suy ra được bằng phép tính. Cũng nhờ vậy cây luôn thấp: n phần tử thì cao đúng log₂ n tầng, không bao giờ lệch như BST.


:::thuat khoa=heap-tu-viet
## Thêm rồi lấy ra
goi: chay(ds)
nhap: ds = [5, 3, 8, 1, 4] :: Các số thêm vào
mau: Đã xếp | ds=[1, 2, 3, 4, 5, 6]
mau: Ngược | ds=[6, 5, 4, 3, 2, 1]
kiem: 1 <= len(ds) <= 9 :: Nhập từ 1 tới 9 số.
ve: vun h | sang=[i, cha] if cha is not None else [i] | ten=Nhìn như một cái cây
ve: day h | tro=i | sang=i | ten=Thật ra là một mảng
ve: hang ra | ten=Lấy ra theo thứ tự
---
def them(h, x):
    h.append(x)  #= Thêm: đặt vào ô cuối
    i, cha = len(h) - 1, None  #: Thêm {x} vào ô cuối, ô {len(h) - 1}.
    while i > 0:
        cha = (i - 1) // 2  #= So với cha ở ô (i − 1) // 2
        if h[cha] <= h[i]:  #+ so sánh  #: So {h[i]} với cha {h[cha]}. || Cha không lớn hơn, đúng chỗ rồi. || Cha lớn hơn, phải đổi chỗ.
            break
        h[cha], h[i] = h[i], h[cha]  #= Cha lớn hơn thì đổi chỗ, leo lên  #+ đổi chỗ
        i = cha  #: {h[i]} leo lên ô {i}.

def lay(h):
    nho, cha = h[0], None  #= Lấy ra: số nhỏ nhất ở ô 0
    cuoi = h.pop()
    if h:
        h[0] = cuoi  #= Đưa phần tử cuối lên thay  #: Lấy {nho} ra. Đưa {cuoi} từ cuối mảng lên ô 0.
        i = 0
        while 2 * i + 1 < len(h):
            c = 2 * i + 1
            if c + 1 < len(h) and h[c + 1] < h[c]:  #= Chọn con nhỏ hơn trong hai con  #+ so sánh
                c += 1
            if h[i] <= h[c]:  #+ so sánh  #?? {h[i]} và con nhỏ hơn là {h[c]}. Làm gì? | Dừng, đúng chỗ rồi | Đổi chỗ với {h[c]}  #: So {h[i]} với con nhỏ hơn là {h[c]}. || Đúng chỗ rồi. || Phải đổi chỗ.
                break
            h[i], h[c] = h[c], h[i]  #= Con nhỏ hơn thì đổi chỗ, chìm xuống  #+ đổi chỗ
            i, cha = c, i  #: {h[i]} chìm xuống ô {i}.
    return nho

def chay(ds):
    h, ra = [], []
    for x in ds:
        them(h, x)
    while h:
        ra.append(lay(h))  #: Đã lấy ra: {ra}.
    return ra
:::

Khi chìm xuống, phải đổi với con **nhỏ hơn**. Đổi với con lớn hơn thì nó thành cha của đứa nhỏ hơn, sai quy tắc ngay.

Lấy ra lần lượt cho tới hết thì được dãy đã xếp. Đó là heapsort, O(n log n).

# 5. Tự viết heap
> Hai hàm phụ: nổi lên và chìm xuống.

:::code heap-tu-viet
:::

# 6. Trong AI: top k mà không cần nhớ hết
> Một tỷ tài liệu đi qua, chỉ giữ 3 tài liệu giống câu hỏi nhất.

:::chay top_k.py
import heapq

def top_k(luong, k):  #: `luong` là một luồng dài, đi qua một lần rồi mất.
    """Giữ một min-heap k phần tử. Gốc là phần tử yếu nhất trong nhóm tốt nhất."""
    h = []  #: Heap của Python chỉ là một list thường, dùng qua các hàm của `heapq`.
    for ten, diem in luong:
        if len(h) < k:  #: Chưa đủ k thì cứ nhận.
            heapq.heappush(h, (diem, ten))  #: Đặt điểm đứng trước trong tuple, vì heap so phần tử đầu.
        elif diem > h[0][0]:  #: `h[0]` là người yếu nhất trong nhóm. Không hơn được người này thì bỏ qua ngay, tốn đúng một phép so.
            heapq.heapreplace(h, (diem, ten))  #: Lấy người yếu nhất ra và cho người mới vào, trong một lần làm.
    return sorted(h, reverse=True)  #: Heap không xếp sẵn, nên xếp lại lần cuối. Chỉ k phần tử nên rất rẻ.

luong = ((f"doc{i}", (i * 7919 % 1000) / 1000) for i in range(100_000))  #: Một generator 100 000 tài liệu, không nằm hết trong bộ nhớ.
for diem, ten in top_k(luong, 3):
    print(ten, diem)
:::

Muốn giữ k số **lớn nhất** thì dùng **min**-heap. Nghe ngược, nhưng hợp lý: bạn cần biết nhanh ai yếu nhất trong nhóm để loại ra khi có người giỏi hơn tới. Bộ nhớ chỉ O(k). Beam search khi LLM sinh chữ cũng giữ k câu tốt nhất như vậy.

# 7. Lỗi hay gặp
> Cả hai đều do tưởng heap là list đã xếp.

:::hoi loi-1
In ra gì?
```
import heapq
h = []
for x in [3, 1, 2]:
    heapq.heappush(h, x)
print(h[0], h == sorted(h))
```
- [x] 1 False :: Bên trong là `[1, 3, 2]`. Ô 0 luôn nhỏ nhất, nhưng phần còn lại không theo thứ tự. Muốn dãy đã xếp thì phải lấy ra lần lượt.
- [ ] 1 True :: Heap chỉ hứa cha không lớn hơn con. Hai con đứng cạnh nhau thì không ai so ai.
- [ ] 5 False :: `heapq` là min-heap, ô 0 là số nhỏ nhất.
:::

:::hoi loi-2
In ra gì?
```
import heapq
h = []
heapq.heappush(h, (0.9, {"ten": "A"}))
heapq.heappush(h, (0.9, {"ten": "B"}))
print(len(h))
```
- [ ] 2 :: Hai điểm bằng nhau nên Python phải so tiếp phần tử thứ hai của tuple.
- [x] Báo TypeError :: Không so được hai dict bằng dấu `<`. Chen một số thứ tự vào giữa: `(diem, i, tai_lieu)`.
- [ ] 1 :: Không có phần tử nào bị bỏ.
:::

# 8. Bài tập
> Bài khó dùng hai heap cùng lúc.

:::baitap k-lon-nhat lap-lich-gpu trung-vi-dong
:::

# 9. Kiểm tra
> So heap với BST và với list đã xếp.

:::giaithich giai-thich
Để giữ k phần tử lớn nhất của một luồng dữ liệu rất dài, vì sao dùng min-heap chứ không phải max-heap?
- Khi có phần tử mới, chỉ cần so nó với phần tử nhỏ nhất trong nhóm k đang giữ.
- Min-heap cho biết phần tử nhỏ nhất đó ngay ở gốc.
- Phần tử mới lớn hơn thì thay gốc rồi cho chìm xuống, O(log k). Không cần nhớ những phần tử đã loại.
:::

:::hoi kt-1 tay
Trong heap để trong mảng, cha của ô số 6 là ô nào?
- [ ] Ô 3 :: Đó là công thức khi đánh số từ 1.
- [x] Ô 2 :: (6 − 1) // 2 = 2. Kiểm tra lại: con của ô 2 là 5 và 6.
- [ ] Ô 5 :: Ô 5 là anh em của ô 6.
:::
