---
title: A* và heuristic
phase: 3
order: 21
summary: Dijkstra thêm một lời đoán "còn bao xa nữa tới đích". Đoán khéo thì bớt được phần lớn việc mà vẫn ra đường ngắn nhất.
pattern: đã đi cộng còn phải đi
needs: [dijkstra]
mainTask: a-sao
lab:
  id: a-sao
  title: A* trên bản đồ ô vuông
  text: Chỉnh mức tin vào lời đoán, xem số ô phải mở thay đổi và lúc nào thì ra đường sai.
videos:
  - "ySN5Wnu88nE | A* (A Star) Search Algorithm - Computerphile | Computerphile | Xem sau khi nộp bài chính | Chạy tay A* trên một đồ thị nhỏ, đặt cạnh Dijkstra. | Vì sao có những đỉnh Dijkstra phải mở còn A* thì không?"
sources:
  - "Introduction to the A* Algorithm | https://www.redblobgames.com/pathfinding/a-star/introduction.html | So BFS, Dijkstra, tham lam và A* trên cùng một bản đồ, bấm thử được"
  - "Heuristics, Amit Patel | https://theory.stanford.edu/~amitp/GameProgramming/Heuristics.html | Chọn hàm ước lượng theo cách di chuyển"
---

# 1. Đi ngược hướng
> Từ Hà Nội đi Hải Phòng khoảng 120 km về phía đông. Việt Trì cách Hà Nội khoảng 80 km, về phía tây bắc.

:::hoi doan-1 tay
Chạy Dijkstra từ Hà Nội, tìm đường tới Hải Phòng. Nó có mở Việt Trì ra xem không?
- [ ] Không, vì Việt Trì nằm ở hướng ngược lại với nơi cần tới :: Dijkstra không biết hướng nào cả. Nó chỉ biết mỗi nơi cách điểm xuất phát bao xa.
- [x] Có, vì 80 km gần hơn 120 km :: Nó luôn mở chỗ gần điểm xuất phát nhất. Mọi nơi trong vòng 120 km đều bị mở trước Hải Phòng.
- [ ] Tùy vào thứ tự các cạnh được ghi trong đồ thị :: Thứ tự cạnh chỉ có ý nghĩa khi hai nơi cách đều nhau.
:::

:::hoi nhac-1 tay
Nhắc bài Dijkstra. Lúc nào được phép kết luận khoảng cách tới một đỉnh?
- [ ] Khi vừa nhìn thấy nó từ một hàng xóm :: Có thể còn đường khác ngắn hơn chưa xét tới.
- [x] Khi lấy nó ra khỏi heap :: Lúc đó mọi đường còn lại đều đã dài ít nhất bằng vậy.
- [ ] Khi heap rỗng :: Đúng, nhưng muộn quá. Lấy ra là chốt được rồi.
:::

# 2. Nhìn thấy ngọn tháp
> Bạn đi bộ trong một thành phố lạ, đích là ngọn tháp cao nhất.

Bạn không có bản đồ, nhưng ngẩng đầu lên là thấy tháp. Tới mỗi ngã tư, bạn tự hỏi hai điều: **đã đi bao xa rồi**, và **từ đây tới tháp còn khoảng bao xa**. Ngã tư nào cộng hai số lại nhỏ nhất thì đáng thử trước.

Số thứ hai chỉ là đoán, vì có thể có sông hay tường chắn. Nhưng đoán còn hơn không: bạn sẽ không đi quay lưng lại với ngọn tháp.

# 3. Đã đi cộng còn phải đi
> Chỉ đổi đúng một thứ trong Dijkstra: con số dùng để xếp hàng trong heap.

Với mỗi đỉnh $n$, gọi:

- $g(n)$: quãng đường **thật** đã đi từ điểm xuất phát tới $n$.
- $h(n)$: quãng đường **đoán** từ $n$ tới đích. Hàm đoán này gọi là **heuristic**.
- $f(n) = g(n) + h(n)$: đoán cả chuyến đi dài bao nhiêu nếu đi qua $n$.

Dijkstra luôn lấy ra đỉnh có $g$ nhỏ nhất. **A\*** luôn lấy ra đỉnh có $f$ nhỏ nhất. Hết.

## Tính tay một lần

Trên bản đồ ô vuông, mỗi bước đi sang một trong bốn ô kề. Từ ô (hàng 2, cột 1) tới đích (hàng 0, cột 5), nếu không có tường thì cần ít nhất $|2 - 0| + |1 - 5| = 6$ bước. Cách đoán này tên là **khoảng cách Manhattan**.

| Ô | Đã đi $g$ | Đoán còn $h$ | $f$ | |
|---|---|---|---|---|
| (2, 1) | 1 | 6 | 7 | |
| (1, 2) | 3 | 4 | 7 | |
| (4, 0) | 2 | 9 | 11 | đi lùi, bị xếp sau |

Ô (4, 0) mới đi có 2 bước nên Dijkstra mở nó trước ô (1, 2). A* thì ngược lại, vì nhìn cả chuyến đi thì nó tệ hơn hẳn.

## Đoán thế nào thì không bị sai

Luật chỉ có một: **không bao giờ đoán quá**. Tức là $h(n)$ không được lớn hơn quãng đường thật từ $n$ tới đích. Heuristic như vậy gọi là **admissible** (chấp nhận được).

Vì sao luật này đủ? Giả sử A* lấy đích ra khỏi heap với độ dài $C$. Còn đường nào ngắn hơn không? Đường đó phải đi qua một đỉnh $n$ nào đấy còn nằm trong heap.

- $n$ chưa được lấy ra, nên $f(n) = g(n) + h(n) \ge C$.
- $h(n)$ không đoán quá, nên đường thật qua $n$ dài **ít nhất** $g(n) + h(n)$.
- Vậy đường đó dài ít nhất $C$. Không ngắn hơn được.

| Chọn $h$ | Chuyện gì xảy ra |
|---|---|
| Bằng 0 ở mọi nơi | Chính là Dijkstra: đúng, nhưng mở rất nhiều |
| Nhỏ hơn hoặc bằng quãng đường thật | Đúng. Đoán càng sát thì mở càng ít |
| Bằng đúng quãng đường thật | Đi một mạch tới đích, gần như không mở ô thừa |
| Có chỗ lớn hơn quãng đường thật | Nhanh, nhưng có thể ra đường **không** ngắn nhất |

:::hoi vi-sao tay
Bản đồ cho phép đi chéo, mỗi bước chéo cũng tính là 1. Vẫn dùng khoảng cách Manhattan thì sao?
- [ ] Vẫn đúng, vì Manhattan luôn là đường ngắn nhất trên lưới ô vuông :: Chỉ đúng khi cấm đi chéo.
- [x] Có thể sai, vì nó đoán quá :: Từ (0, 0) tới (3, 3) đi chéo chỉ mất 3 bước, Manhattan đoán 6. Lúc này phải dùng số lớn hơn trong hai độ lệch, là 3.
- [ ] Báo lỗi vì hai cách đo khác nhau :: Máy không biết bạn đoán sai, nó cứ chạy.
:::

# 4. Chỉnh mức tin vào lời đoán
> Con số `tin` nhân với lời đoán: 0 là không tin gì, 1 là A* chuẩn, lớn hơn 1 là tin quá mức.

Số trong mỗi ô là $f$. Ô viền xanh đang chờ trong heap. Chạy mẫu Mặc định trước, rồi so số ô phải mở với mẫu "Không đoán gì".

:::thuat khoa=a-sao
## Tìm đường trên lưới
goi: tim(luoi, tin)
nhap: luoi = ["......", ".S.#..", "...#.D", "......"] :: Bản đồ, S là xuất phát, D là đích, # là tường
nhap: tin = 1 :: Nhân lời đoán với số này
mau: Không đoán gì (Dijkstra) | tin=0
mau: Tin quá mức | luoi=["....#D", "....#.", "S.....", "......"] | tin=5
mau: Không có đường | luoi=["S.#.", "..#.", "..#D"] | tin=1
kiem: 1 <= len(luoi) <= 6 and len(set(map(len, luoi))) == 1 and len(luoi[0]) <= 8 and "".join(luoi).count("S") == 1 and "".join(luoi).count("D") == 1 and set("".join(luoi)) <= set(".#SD") and 0 <= tin <= 10 :: Tối đa 6 hàng 8 cột, các hàng dài bằng nhau, có đúng một S và một D, chỉ gồm . # S D.
ve: bang hien | o=o | tu=[b for _, b in h] | xong=duong or da | ten=Bản đồ, mỗi số là f. Ô trắng là ô đã mở, lúc xong thì là đường tìm được
bien: o, len(da)
---
import heapq

def tim_o(luoi, chu):
    return next((i, j) for i, hang in enumerate(luoi) for j, c in enumerate(hang) if c == chu)
#%%
def tim(luoi, tin):
    dau, dich, o, duong = tim_o(luoi, "S"), tim_o(luoi, "D"), None, []
    hien = [[c.replace(".", "") for c in hang] for hang in luoi]
    def doan(a):
        return abs(a[0] - dich[0]) + abs(a[1] - dich[1])
    g, tu, da = {dau: 0}, {dau: None}, []  #= Điểm xuất phát: đã đi 0
    h = [(tin * doan(dau), dau)]  #= Cho vào heap, xếp theo f = đã đi + đoán  #: Xuất phát ở {dau}. Đoán còn {doan(dau)} bước nữa tới {dich}.
    while h:
        f, o = heapq.heappop(h)  #= Lấy ra ô có f nhỏ nhất
        if o in da:
            continue
        da.append(o)  #+ ô đã mở  #: Mở {o}: đã đi {g[o]}, đoán còn {doan(o)}.
        if o == dich:  #= Là đích thì lần ngược lại đường đi
            while o:
                duong.append(o)
                o = tu[o]
            return g[dich]  #: Tới đích sau {g[dich]} bước, phải mở {len(da)} ô.
        for i, j in ((o[0] - 1, o[1]), (o[0], o[1] + 1), (o[0] + 1, o[1]), (o[0], o[1] - 1)):  #= Nhìn bốn ô kề
            if 0 <= i < len(luoi) and 0 <= j < len(luoi[0]) and luoi[i][j] != "#" and g[o] + 1 < g.get((i, j), INF):
                g[i, j], tu[i, j] = g[o] + 1, o  #= Đường mới ngắn hơn thì sửa g và cho vào heap
                hien[i][j] = g[i, j] + tin * doan((i, j))
                heapq.heappush(h, (hien[i][j], (i, j)))  #: Ô ({i}, {j}): đã đi {g[i, j]}, đoán còn {doan((i, j))}, f = {hien[i][j]}.
    return None  #: Heap rỗng mà chưa tới đích. Không có đường.
:::

Ở mẫu "Tin quá mức", đường ngắn nhất chỉ dài 7 bước: đi thẳng theo hàng của S rồi rẽ lên. Nhưng A* bị lời đoán kéo vào góc sát tường, rồi đi tiếp từ trong góc đó, nên ra 11 bước. Đổi `tin` về 1 rồi chạy lại để so. Trong game, người ta vẫn hay tăng `tin` lên một chút: đường dài hơn tí nhưng tính nhanh hơn nhiều.

# 5. Tự code A*
> Từ bài Dijkstra của bạn, thêm hàm ước lượng vào đúng một chỗ.

:::code a-sao
:::

# 6. Trong AI: đếm xem bớt được bao nhiêu
> Cùng một mê cung 40 × 40, ba cách xếp hàng trong heap.

:::chay so_ba_cach.py
import heapq, random

r = random.Random(4)
N = 40
tuong = {(i, j) for i in range(N) for j in range(N) if r.random() < 0.25} - {(0, 0), (N - 1, N - 1)}  #: Rải tường ngẫu nhiên lên một phần tư số ô, chừa điểm đầu và đích.

def tim(xep):  #: `xep` nhận số đã đi và số đoán, trả về con số dùng để xếp hàng. Ba thuật toán chỉ khác nhau ở đây.
    dich, g, h, mo = (N - 1, N - 1), {(0, 0): 0}, [(0, (0, 0))], set()
    while h:
        _, o = heapq.heappop(h)
        if o in mo:
            continue
        mo.add(o)
        if o == dich:
            return g[o], len(mo)  #: Độ dài đường tìm được, và số ô đã phải mở.
        for i, j in ((o[0] + 1, o[1]), (o[0] - 1, o[1]), (o[0], o[1] + 1), (o[0], o[1] - 1)):
            if 0 <= i < N and 0 <= j < N and (i, j) not in tuong and g[o] + 1 < g.get((i, j), 10**9):
                g[i, j] = g[o] + 1
                heapq.heappush(h, (xep(g[i, j], N - 1 - i + N - 1 - j), (i, j)))  #: Đích ở góc dưới phải nên khoảng cách Manhattan không cần trị tuyệt đối.

for ten, xep in [("Dijkstra", lambda g, h: g), ("A*", lambda g, h: g + h), ("Chỉ nhìn đích", lambda g, h: h)]:  #: Cách thứ ba bỏ hẳn quãng đã đi, gọi là tìm kiếm tham lam.
    dai, mo = tim(xep)
    print(f"{ten:<14} đường {dai} bước, mở {mo} ô")
:::

Trong môn Trí tuệ nhân tạo, A* thuộc phần **tìm kiếm có thông tin** (*informed search*). Ở đó, "đỉnh" không nhất thiết là một chỗ trên bản đồ. Nó có thể là một thế cờ, một cách xếp hàng vào kho, hay một kế hoạch đang viết dở. Miễn là bạn đoán được "còn khoảng bao nhiêu việc nữa", A* dùng được.

LLM agent cũng gặp đúng bài này: có nhiều kế hoạch dở dang, nên phát triển tiếp cái nào. Khi đó lời đoán $h$ thường do chính một model chấm điểm. Vì model hay chấm sai nên không còn lời hứa "chắc chắn tốt nhất" nữa.

# 7. Lỗi hay gặp
> Cả hai lỗi đều vẫn ra một con đường, chỉ là không phải đường ngắn nhất.

:::hoi loi-1 tay
Để A* chạy nhanh hơn, bạn nhân lời đoán với 3. Chuyện gì xảy ra?
- [ ] Nhanh hơn, và vẫn chắc chắn ra đường ngắn nhất vì chỉ đổi thứ tự :: Chính thứ tự mới là thứ bảo đảm kết quả đúng.
- [x] Thường nhanh hơn, nhưng đường tìm được có thể dài hơn :: Lời đoán đã vượt quá quãng thật. Đường ra không dài quá 3 lần đường ngắn nhất, đôi khi người ta chấp nhận đổi như vậy.
- [ ] Chậm hơn hẳn :: Tin vào đích nhiều hơn thì ít mở ô thừa hơn.
:::

:::hoi loi-2 tay
Có người viết: vừa thấy đích trong lúc nhìn các ô kề thì trả về luôn, khỏi chờ lấy ra khỏi heap. Sai ở đâu?
- [ ] Không sai, vì đã thấy đích thì chắc chắn đó là đường ngắn nhất rồi :: Đó mới là **một** đường tới đích.
- [x] Có thể còn đường khác ngắn hơn đang chờ trong heap :: Ví dụ đi thẳng tới đích tốn 10, còn đường vòng tốn 3 + 4 thì chưa kịp xét. Giống hệt lỗi ở bài Dijkstra.
- [ ] Sai vì heap chưa rỗng thì chương trình không được dừng :: Dừng khi heap còn đồ là bình thường, miễn là đích đã được lấy ra.
:::

# 8. Bài tập
> Bài đầu là hàm ước lượng, bài giữa kiểm nó có đáng tin không, bài cuối dùng A* cho thứ không phải bản đồ.

:::baitap uoc-luoi doan-qua xep-hinh
:::

# 9. Kiểm tra
> Giải thích như đang trả lời giáo viên hỏi thi vấn đáp.

:::giaithich giai-thich
Vì sao heuristic không được đoán quá quãng đường thật?
- A* dừng khi lấy đích ra khỏi heap, lúc đó mọi đỉnh còn lại có f lớn hơn hoặc bằng.
- f của một đỉnh phải là mức **thấp nhất** mà đường qua nó có thể đạt được, thì mới dám bỏ các đỉnh đó.
- Nếu đoán quá, một đường tốt có thể trông tệ hơn thật và nằm lại trong heap.
- Khi đó A* trả về đường dài hơn mà không báo gì.
- Đoán bằng 0 thì luôn an toàn, nhưng A* trở lại thành Dijkstra.
:::

:::hoi kt-1 tay
Có hai heuristic đều không đoán quá. Ở mọi đỉnh, cái thứ nhất luôn cho số lớn hơn cái thứ hai. Nên dùng cái nào?
- [x] Cái thứ nhất :: Cả hai đều đúng, nhưng cái lớn hơn thì sát sự thật hơn nên bớt được nhiều đỉnh phải mở.
- [ ] Cái thứ hai, vì đoán thấp thì an toàn hơn và đường ra ngắn hơn :: Cả hai đều cho đường ngắn nhất. Đoán thấp chỉ làm chậm.
- [ ] Cái nào cũng vậy :: Kết quả giống nhau, công thì khác nhau nhiều.
:::

:::hoi kt-2 tay
Đích thay đổi liên tục, và bạn cần khoảng cách từ một kho hàng tới **mọi** khách. Dùng gì?
- [ ] A*, chạy một lần cho mỗi khách :: Được, nhưng phải chạy lại từ đầu cho từng người.
- [x] Dijkstra, chạy một lần từ kho :: Nó cho khoảng cách tới mọi nơi. A* chỉ có lợi khi có đúng một đích để nhắm vào.
- [ ] Minimax :: Đó là thuật toán cho trò chơi hai người, vài bài nữa mới học.
:::
