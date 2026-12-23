---
title: Đồ thị và BFS
phase: 3
order: 17
summary: Lan ra từng lớp như vết dầu loang. Tìm đường ít bước nhất giữa hai điểm bất kỳ.
pattern: loang theo lớp, đường ngắn nhất không trọng số
needs: [cay, queue, hash-table]
mainTask: duong-ngan-nhat
lab:
  id: bfs
  title: BFS
  text: Sửa danh sách kề, xem vết loang ra từng lớp và queue thay đổi.
videos:
  - "pV2kpPD66nE | NUMBER OF ISLANDS - Leetcode 200 - Python | NeetCode | Xem sau khi nộp bài Đếm đảo | Cho thấy bảng ô vuông cũng là một đồ thị. | Vì sao phải đánh dấu ngay lúc cho vào queue?"
books:
  - "Grokking Algorithms, bản 2 | Aditya Bhargava | Chương 6, Breadth-first search | Ví dụ tìm người bán xoài trong mạng bạn bè, rất dễ nhớ. | https://www.manning.com/books/grokking-algorithms-second-edition"
sources:
  - "collections.deque | https://docs.python.org/3/library/collections.html#collections.deque | Queue dùng cho BFS"
---

# 1. Bạn của bạn
> An chơi với Bình. Bình chơi với Chi. Chi chơi với Dũng và An.

:::hoi doan-1 tay
Muốn biết An quen Dũng qua ít nhất mấy người trung gian, bạn hỏi theo thứ tự nào?
- [ ] Hỏi Bình, rồi bạn của Bình, rồi bạn của người đó, đi mãi một hướng :: Có thể đi rất xa trước khi gặp Dũng, và đường tìm được chưa chắc ngắn nhất.
- [x] Hỏi hết bạn trực tiếp của An, rồi mới tới bạn của bạn :: Xong lớp gần mới sang lớp xa hơn. Gặp Dũng lần đầu tiên thì đó chắc chắn là đường ngắn nhất.
- [ ] Hỏi ngẫu nhiên :: Có thể gặp, nhưng không biết đã ngắn nhất chưa.
:::

:::hoi nhac-1 tay
Nhắc bài Queue. Lấy phần tử ở đầu một list bằng `pop(0)` tốn bao nhiêu?
- [ ] O(1) :: Đó là `deque.popleft()`.
- [x] O(n) :: Cả bài hôm nay chạy trên queue, nên dùng nhầm list sẽ làm mọi thứ chậm hẳn.
- [ ] O(log n) :: Đó là heap.
:::

# 2. Đồ thị là các điểm và các đường nối
> Cây chỉ là một đồ thị không có đường vòng.

**Đỉnh** là một thứ gì đó: người, trang web, ô trên bàn cờ. **Cạnh** nối hai đỉnh: quen nhau, có link tới, đi được sang. Cạnh có thể **một chiều**, như theo dõi trên Instagram, hoặc **hai chiều**, như bạn bè Facebook.

Cách cất hay dùng nhất là **danh sách kề**: một dict, key là đỉnh, value là list các đỉnh đi tới được.

```
ban_be = {"An": ["Bình", "Chi"], "Bình": ["An", "Chi"], "Chi": ["An", "Bình", "Dũng"], "Dũng": ["Chi"]}
```

Khác biệt lớn nhất với cây: **có thể đi vòng về chỗ cũ**. Vì vậy phải nhớ đã tới đâu, nếu không sẽ đi mãi.

# 3. Vì sao lan theo lớp
> Thả một giọt mực xuống nước.

BFS dùng queue: lấy đỉnh cũ nhất ra, cho các hàng xóm chưa gặp vào cuối. Vào trước ra trước nên mọi đỉnh cách 1 bước được xử lý trước mọi đỉnh cách 2 bước.

Hệ quả rất mạnh: **lần đầu tiên BFS tới một đỉnh là qua đường ít cạnh nhất**. Không cần so các đường với nhau.

Chi phí là O(V + E): mỗi đỉnh vào queue đúng một lần, mỗi cạnh được nhìn một hoặc hai lần.

:::hoi vi-sao tay
Mỗi cạnh có độ dài khác nhau, ví dụ bản đồ đường bộ tính bằng km. BFS còn cho đường ngắn nhất không?
- [ ] Còn, vì nó luôn tìm đường ngắn nhất :: Nó tìm đường **ít cạnh** nhất. Một đoạn 100 km cũng chỉ tính là một cạnh.
- [x] Không, phải dùng Dijkstra :: Hai đoạn 3 km ngắn hơn một đoạn 10 km, nhưng BFS chọn đường một đoạn. Bài Dijkstra sửa chuyện này.
- [ ] Còn, nếu đồ thị hai chiều :: Chiều của cạnh không liên quan.
:::

# 4. Xem vết loang
> Số dưới mỗi đỉnh là số bước từ điểm xuất phát.

## Làm thử bằng tay

Đồ thị: An nối Bình, Chi. Bình nối Dũng. Chi nối Dũng. Dũng nối Em. Bắt đầu từ An.

| Lấy ra | Hàng xóm chưa gặp | Queue sau đó | Khoảng cách |
|---|---|---|---|
| An | Bình, Chi | `Bình Chi` | An 0 |
| Bình | Dũng | `Chi Dũng` | Bình 1 |
| Chi | không có, Dũng đã gặp | `Dũng` | Chi 1 |
| Dũng | Em | `Em` | Dũng 2 |
| Em | | rỗng | Em 3 |

**Đánh dấu lúc nào?** Ngay khi **cho vào** queue, không phải khi lấy ra. Nếu đợi tới lúc lấy ra thì Dũng bị cả Bình lẫn Chi cho vào, thành hai lần. Đồ thị lớn thì queue phình ra khủng khiếp.

**Muốn biết đường đi** chứ không chỉ khoảng cách? Mỗi đỉnh nhớ **ai đã dẫn tôi tới đây**. Tới đích rồi thì lần ngược về, sau đó đảo lại.


:::thuat khoa=duong-ngan-nhat
## BFS
goi: loang(g, dau, dich)
nhap: g = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D", "E"], "D": ["B", "C", "F"], "E": ["C", "F"], "F": ["D", "E"]} :: Danh sách kề
nhap: dau = "A" :: Bắt đầu
nhap: dich = "F" :: Đích
mau: Không tới được | g={"A": ["B"], "B": ["A"], "C": ["D"], "D": ["C"]} | dau="A" | dich="D"
mau: Chính nó | dau="A" | dich="A"
mau: Một đường thẳng | g={"A": ["B"], "B": ["A", "C"], "C": ["B", "D"], "D": ["C"]} | dau="A" | dich="D"
kiem: dau in g and dich in g and len(g) <= 12 :: Điểm đầu và đích phải có trong đồ thị, tối đa 12 đỉnh.
ve: dt g | huong=hai | dang=u | da=[k for k in buoc if k not in q] | cho=q | nhan=buoc | canh=(u, v) | cay=[(p, k) for k, p in tu.items() if p] | ten=Đồ thị, viền xanh là đang chờ trong queue
ve: hang q | ten=Queue
bien: u
---
from collections import deque

def loang(g, dau, dich):
    buoc, tu = {dau: 0}, {dau: None}  #= Điểm đầu cách 0 bước
    q = deque([dau])  #= Cho điểm đầu vào queue  #: Bắt đầu ở {dau}, cách 0 bước.
    while q:  #= Queue còn đỉnh thì lặp
        u = q.popleft()  #= Lấy đỉnh ở đầu queue  #+ đỉnh  #: Lấy {u} ra, cách {buoc[u]} bước.
        if u == dich:
            duong = []
            while u:
                duong.append(u)
                u = tu[u]
            return duong[::-1]  #= Là đích: lần ngược lại đường đi  #: Tới đích. Lần ngược dấu vết: {" → ".join(duong[::-1])}.
        for v in g[u]:  #= Nhìn từng hàng xóm  #+ cạnh
            if v not in buoc:  #= Chưa gặp bao giờ thì ghi số bước và cho vào queue  #: Hàng xóm {v}. || Chưa gặp. || Gặp rồi, bỏ qua.
                buoc[v], tu[v] = buoc[u] + 1, u
                q.append(v)  #: {v} cách {buoc[v]} bước, đi từ {u} sang. Cho vào cuối queue.
    return None  #= Queue rỗng: không tới được  #: Queue rỗng mà chưa gặp {dich}. Không có đường.
:::

Các cạnh đậm tạo thành một cái cây: từ điểm đầu tới mọi nơi, mỗi nơi đúng một đường ngắn nhất.

# 5. Tự code: đường đi ngắn nhất
> Trả về cả đường đi chứ không chỉ số bước.

:::code duong-ngan-nhat
:::

# 6. Trong AI: gom tài liệu bằng cách đi theo link
> Một crawler lấy dữ liệu để train cũng chỉ là BFS.

:::chay crawler.py
from collections import deque

web = {  #: Một mạng web giả: trang nào có link tới trang nào.
    "trang-chu": ["gioi-thieu", "blog"],
    "gioi-thieu": ["trang-chu"],
    "blog": ["bai-1", "bai-2"],
    "bai-1": ["bai-2", "blog"],
    "bai-2": ["rat-xa"],
    "rat-xa": [],
}

def gom(bat_dau, sau_toi_da):  #: `sau_toi_da` là đi xa nhất mấy bước.
    da_gap, q, ra = {bat_dau}, deque([(bat_dau, 0)]), []  #: Tập đã gặp, có sẵn trang đầu. Queue chứa cặp (trang, độ sâu).
    while q:
        trang, sau = q.popleft()  #: Lấy trang cũ nhất.
        ra.append(trang)
        if sau == sau_toi_da:  #: Đủ sâu rồi thì vẫn lấy trang này nhưng không đi tiếp từ nó.
            continue  #: Bỏ qua phần còn lại của lượt.
        for link in web[trang]:
            if link not in da_gap:  #: Trang chủ và trang giới thiệu trỏ vào nhau. Không có dòng này thì chạy mãi.
                da_gap.add(link)  #: Đánh dấu ngay lúc cho vào queue.
                q.append((link, sau + 1))
    return ra

print(gom("trang-chu", 2))
:::

Giới hạn độ sâu rất tự nhiên với BFS: các trang gần được lấy trước. Graph RAG ở Phase 10 cũng đi ra 1 hoặc 2 bước từ một thực thể để gom thêm ngữ cảnh.

# 7. Lỗi hay gặp
> Đánh dấu đúng lúc.

:::hoi loi-1 tay
Đánh dấu "đã gặp" lúc **lấy ra** khỏi queue thay vì lúc **cho vào**. Chuyện gì xảy ra?
- [ ] Khoảng cách tính ra bị sai ở những đỉnh có nhiều đường tới :: Số bước vẫn đúng, vì lần lấy ra đầu tiên vẫn là lần ngắn nhất.
- [x] Một đỉnh có thể vào queue rất nhiều lần :: Nhiều hàng xóm cùng thấy nó chưa được đánh dấu nên cùng cho vào. Trên lưới ô vuông lớn, queue phình ra gấp nhiều lần và chương trình chậm hẳn.
- [ ] Lặp vô hạn :: Vẫn dừng, vì lúc lấy ra có đánh dấu.
:::

:::hoi loi-2
Đây là đồ thị hai chiều nhưng người viết chỉ ghi một chiều. In ra gì?
```
from collections import deque
g = {}
for a, b in [("A", "B"), ("C", "B")]:
    g.setdefault(a, []).append(b)

def toi_duoc(dau):
    gap, q = {dau}, deque([dau])
    while q:
        for v in g.get(q.popleft(), []):
            if v not in gap:
                gap.add(v); q.append(v)
    return sorted(gap)

print(toi_duoc("A"))
```
- [ ] ['A', 'B', 'C'] :: Phải có thêm `g[b].append(a)` thì từ B mới sang được C.
- [x] ['A', 'B'] :: Tới B rồi thì không có cạnh nào đi ra từ B. Đồ thị hai chiều phải thêm cạnh ở cả hai phía.
- [ ] ['A'] :: Có cạnh từ A sang B.
:::

# 8. Bài tập
> Bảng ô vuông cũng là đồ thị: mỗi ô là một đỉnh, bốn ô kề là hàng xóm.

:::baitap dem-dao cam-thoi doi-tung-chu
:::

# 9. Kiểm tra
> Vẽ các lớp ra giấy.

:::giaithich giai-thich
Vì sao lần đầu BFS gặp một đỉnh thì đó chắc chắn là đường ít bước nhất?
- Queue vào trước ra trước, nên mọi đỉnh ở lớp k được xử lý xong rồi mới tới lớp k + 1.
- Một đỉnh cách k + 1 bước chỉ có thể được phát hiện từ một đỉnh ở lớp k.
- Nếu có đường ngắn hơn thì nó đã bị phát hiện ở lớp trước đó rồi.
:::

:::hoi kt-1 tay
Đồ thị có V đỉnh, E cạnh, cất bằng danh sách kề. BFS tốn bao nhiêu?
- [ ] O(V × E) :: Không phải cứ mỗi đỉnh lại nhìn mọi cạnh.
- [x] O(V + E) :: Mỗi đỉnh vào queue một lần, mỗi cạnh được nhìn từ hai đầu của nó.
- [ ] O(V²) :: Đó là khi cất bằng ma trận kề, vì phải quét cả hàng để tìm hàng xóm.
:::
