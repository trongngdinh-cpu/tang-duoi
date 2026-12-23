---
title: Dijkstra
phase: 3
order: 20
summary: Đường ngắn nhất khi mỗi cạnh có độ dài khác nhau. BFS thay queue bằng heap.
pattern: luôn mở rộng chỗ gần nhất
needs: [bfs, heap]
mainTask: dijkstra
lab:
  id: dijkstra
  title: Dijkstra
  text: Đổi độ dài các cạnh, xem khoảng cách được sửa lại và chốt dần.
videos:
  - "EaphyqKU4PQ | Network Delay Time - Dijkstra's algorithm - Leetcode 743 | NeetCode | Xem sau khi nộp bài chính | Đúng dạng bài, chạy tay cả heap. | Vì sao một đỉnh có thể nằm trong heap nhiều lần?"
books:
  - "Grokking Algorithms, bản 2 | Aditya Bhargava | Chương 9, Dijkstra's algorithm | Làm bằng bảng trên giấy, rất hợp để tự kiểm tra. | https://www.manning.com/books/grokking-algorithms-second-edition"
sources:
  - "heapq, Priority Queue Implementation Notes | https://docs.python.org/3/library/heapq.html | Cách dùng heap làm hàng đợi ưu tiên và bỏ qua mục đã cũ"
---

# 1. Đi thẳng hay đi vòng
> Nhà → Trường: đường thẳng 10 phút. Nhà → Chợ 3 phút, Chợ → Trường 4 phút.

:::hoi doan-1 tay
BFS chọn đường nào, và có đúng không?
- [ ] Qua chợ, đúng :: BFS đếm số cạnh. Qua chợ có hai cạnh, đi thẳng có một.
- [x] Đi thẳng, sai :: Một cạnh thì ít cạnh nhất, nhưng tốn 10 phút trong khi đi vòng chỉ 7.
- [ ] Đi thẳng, đúng :: 3 + 4 = 7 nhỏ hơn 10.
:::

:::hoi nhac-1 tay
Nhắc bài Heap. Lấy phần tử nhỏ nhất ra khỏi heap n phần tử tốn bao nhiêu?
- [ ] O(1) :: Xem thì O(1), lấy ra thì phải sắp lại.
- [x] O(log n) :: Phần tử cuối lên thay rồi chìm xuống, tối đa bằng chiều cao của cây.
- [ ] O(n) :: Đó là tìm trong list lộn xộn.
:::

# 2. Đổ nước vào các đường ống
> Mở vòi ở điểm xuất phát, nước chảy mọi hướng với tốc độ như nhau.

Nước tới chỗ nào **trước tiên** thì đó là đường ngắn nhất tới chỗ đó. Dijkstra giả lập đúng việc này: luôn hỏi "chỗ tiếp theo nước chạm tới là đâu?", tức là chỗ có khoảng cách nhỏ nhất trong những chỗ chưa tới.

Cần hai thứ: bảng ghi **khoảng cách tốt nhất tới giờ** của mỗi đỉnh, và một heap để lấy ngay ra đỉnh gần nhất.

# 3. Vì sao chốt được
> Lấy đỉnh gần nhất ra khỏi heap thì khoảng cách của nó không bao giờ giảm nữa.

Giả sử lấy ra đỉnh X với khoảng cách 7. Có thể nào sau này tìm được đường tới X ngắn hơn không? Đường đó phải đi qua một đỉnh khác còn trong heap, mà mọi đỉnh còn trong heap đều cách **ít nhất 7**. Đi thêm đoạn nào nữa thì chỉ dài ra.

Lập luận này dựa vào một điều: **không có cạnh âm**. Có cạnh âm thì đi thêm có thể ngắn lại, và Dijkstra sai. Khi đó dùng Bellman-Ford: đi qua mọi cạnh, lặp V − 1 lần, chậm hơn nhưng chịu được số âm.

| Bài toán | Dùng |
|---|---|
| Mọi cạnh như nhau | BFS, O(V + E) |
| Cạnh không âm | Dijkstra, O(E log V) |
| Có cạnh âm | Bellman-Ford, O(V × E) |

# 4. Khoảng cách được sửa dần
> Số dưới đỉnh là khoảng cách tốt nhất tới giờ. Nền trắng là đã chốt.

## Làm thử bằng tay

Đường: A–B dài 4, A–C dài 1, C–B dài 2, B–D dài 5. Bắt đầu từ A.

| Lấy ra khỏi heap | Chốt | Sửa được gì | Tốt nhất tới giờ |
|---|---|---|---|
| (0, A) | A = 0 | B: 4, C: 1 | B 4, C 1 |
| (1, C) | C = 1 | B: 1 + 2 = 3, tốt hơn 4 | B 3 |
| (3, B) | B = 3 | D: 3 + 5 = 8 | D 8 |
| (4, B) | bỏ qua, B đã chốt | | |
| (8, D) | D = 8 | | |

Đi thẳng A–B tốn 4, đi vòng qua C chỉ tốn 3. BFS sẽ chọn sai vì nó đếm **số cạnh** chứ không đếm độ dài.

Bước "tìm được đường ngắn hơn thì sửa con số" có tên là **nới lỏng** (*relaxation*). Mọi thuật toán đường ngắn nhất đều xoay quanh phép này, chỉ khác nhau ở thứ tự làm.


:::thuat khoa=dijkstra
## Dijkstra
goi: di(g, dau)
nhap: g = {"A": {"B": 4, "C": 1}, "B": {"D": 1}, "C": {"B": 2, "D": 5}, "D": {"E": 3}, "E": {}} :: Đỉnh → {hàng xóm: độ dài}
nhap: dau = "A" :: Bắt đầu
mau: Có đỉnh không tới được | g={"A": {"B": 2}, "B": {}, "C": {"A": 1}} | dau="A"
mau: Nhiều cạnh nhưng ngắn hơn | g={"A": {"B": 10, "C": 1}, "C": {"D": 1}, "D": {"E": 1}, "E": {"B": 1}, "B": {}} | dau="A"
kiem: dau in g and len(g) <= 9 and all(v in g and w >= 0 for d in g.values() for v, w in d.items()) :: Tối đa 9 đỉnh, độ dài không âm, đỉnh nào cũng phải có trong dict.
ve: dt g | dang=u | da=chot | cho=[k for k, v in kc.items() if v < INF and k not in chot] | nhan=kc | canh=(u, v) | ten=Đồ thị
ve: hang [f"{d}: {k}" for d, k in sorted(h)] | ten=Heap, nhỏ nhất đứng đầu
bien: u, d
---
import heapq

def di(g, dau):
    kc, chot, u = {k: INF for k in g}, set(), None  #= Mọi đỉnh cách vô cùng, điểm đầu cách 0
    kc[dau] = 0
    h = [(0, dau)]  #: {dau} cách 0, mọi đỉnh khác tạm coi là vô cùng.
    while h:
        d, u = heapq.heappop(h)  #= Lấy đỉnh gần nhất ra khỏi heap  #+ lần lấy
        if u in chot:  #= Đã chốt rồi thì bỏ qua  #: Lấy {u} với khoảng cách {d}. || Đã chốt từ trước với số nhỏ hơn, bỏ qua. || Đây là đỉnh gần nhất trong các đỉnh còn lại.
            continue
        chot.add(u)  #= Chốt khoảng cách của nó  #: Chốt {u} = {d}. Không đường nào khác ngắn hơn được nữa.
        for v, w in g[u].items():
            if d + w < kc[v]:  #= Thử đi qua nó tới từng hàng xóm  #+ cạnh  #?? Đi qua {u} tới {v} dài {d + w}, số cũ là {kc[v]}. Có sửa không? | Sửa thành {d + w} | Giữ {kc[v]}  #: Tới {v} qua {u}: {d} + {w} = {d + w}, số cũ {kc[v]}. || Ngắn hơn. || Không ngắn hơn.
                kc[v] = d + w
                heapq.heappush(h, (d + w, v))  #= Ngắn hơn thì sửa số và cho vào heap  #: Sửa {v} thành {d + w}, cho vào heap.
    return kc  #: Xong. Đỉnh nào còn ∞ là không tới được.
:::

Một đỉnh có thể nằm trong heap nhiều lần với các số khác nhau. Heap của Python không cho sửa số ở giữa, nên cách làm quen thuộc là **cứ thêm số mới, gặp số cũ thì bỏ qua**.

# 5. Tự code Dijkstra
> Viết xong hãy thử một đỉnh không tới được.

:::code dijkstra
:::

# 6. Trong AI: chọn chuỗi công cụ rẻ nhất
> Từ câu hỏi tới câu trả lời có nhiều cách đi, mỗi bước tốn tiền khác nhau.

:::chay chuoi_cong_cu.py
import heapq

buoc = {  #: Đồ thị có trọng số: từ mỗi bước đi được sang đâu, tốn bao nhiêu đồng.
    "câu hỏi": {"tìm web": 50, "tìm tài liệu": 5, "model lớn": 900},
    "tìm web": {"model nhỏ": 40},
    "tìm tài liệu": {"xếp lại": 10, "model nhỏ": 60},
    "xếp lại": {"model nhỏ": 30},
    "model nhỏ": {"trả lời": 0},
    "model lớn": {"trả lời": 0},
    "trả lời": {},
}
h, xong = [(0, ["câu hỏi"])], set()  #: Heap chứa cặp (tổng tiền, cả đoạn đường). Để tiền đứng trước vì heap so phần tử đầu.
while h:
    gia, duong = heapq.heappop(h)  #: Lấy ra đoạn đường **rẻ nhất** tới giờ.
    u = duong[-1]  #: Đang đứng ở bước cuối của đoạn đường đó.
    if u == "trả lời":  #: Lấy ra khỏi heap mới được kết luận. Vừa nhìn thấy đích lúc cho vào heap thì chưa chắc rẻ nhất.
        print(gia, "đồng:", " → ".join(duong))
        break
    if u in xong:  #: Đã có đường rẻ hơn tới đây rồi.
        continue
    xong.add(u)
    for v, w in buoc[u].items():  #: Thử mọi bước kế tiếp.
        heapq.heappush(h, (gia + w, duong + [v]))  #: `duong + [v]` tạo list mới, không sửa đoạn đường cũ.
:::

Rẻ nhất chưa chắc đã tốt nhất. Phần chất lượng phải đo bằng bộ đánh giá, Phase 11 dạy việc đó. Thêm phần ước lượng quãng đường còn lại vào Dijkstra thì được A*, thuật toán tìm đường kinh điển của AI.

# 7. Lỗi hay gặp
> Cả hai đều cho kết quả sai mà không báo gì.

:::hoi loi-1 tay
Đồ thị có cạnh A → B dài 2, A → C dài 3, C → B dài **−2**. Dijkstra chạy từ A chốt B bằng bao nhiêu, và đúng ra là bao nhiêu?
- [ ] Chốt 1, đúng là 1 :: Nó chốt B ngay khi lấy ra với số 2, trước khi biết tới cạnh âm.
- [x] Chốt 2, đúng ra là 1 :: 3 + (−2) = 1 ngắn hơn, nhưng B đã chốt rồi. Có cạnh âm thì phải dùng Bellman-Ford.
- [ ] Báo lỗi :: Dijkstra không biết mình đang sai.
:::

:::hoi loi-2 tay
Quên dòng `if u in chot: continue`. Kết quả ra sao?
- [ ] Sai khoảng cách, vì đỉnh đã chốt bị ghi đè bằng số lớn hơn :: Phép so `d + w < kc[v]` vẫn chặn được số xấu hơn.
- [x] Vẫn đúng, nhưng làm thừa rất nhiều :: Mỗi bản cũ của một đỉnh lại duyệt hết hàng xóm lần nữa. Đồ thị dày thì chậm hẳn.
- [ ] Lặp vô hạn :: Heap vẫn cạn dần vì chỉ thêm khi tìm được số nhỏ hơn.
:::

# 8. Bài tập
> Cả ba bài chỉ khác nhau ở cách cộng dồn.

:::baitap tin-toi-het duong-di-ngan-nhat-tren-luoi it-chang-dung
:::

# 9. Kiểm tra
> Lập luận, đừng chỉ mô tả các bước.

:::giaithich giai-thich
Vì sao khi lấy một đỉnh ra khỏi heap thì có thể chốt luôn khoảng cách của nó?
- Nó có khoảng cách nhỏ nhất trong mọi đỉnh chưa chốt.
- Muốn có đường khác ngắn hơn thì phải đi qua một đỉnh chưa chốt, mà đỉnh đó đã xa ít nhất bằng vậy.
- Các cạnh không âm nên đi thêm chỉ dài ra.
- Vì vậy nếu có cạnh âm thì lập luận này sụp đổ.
:::

:::hoi kt-1 tay
Mọi cạnh đều dài 1. Nên dùng gì?
- [x] BFS :: Cho cùng kết quả với Dijkstra, đơn giản hơn và khỏi tốn log n cho heap.
- [ ] Dijkstra, vì nó mạnh hơn :: Vẫn đúng, nhưng làm thừa.
- [ ] Bellman-Ford :: Chậm hơn cả hai, chỉ cần khi có cạnh âm.
:::
