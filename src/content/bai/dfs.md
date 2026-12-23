---
title: DFS
phase: 3
order: 18
summary: Đi hết một đường rồi mới quay lại. Dùng để tìm vòng lặp, chia nhóm, và khám phá mọi thứ nối với nhau.
pattern: đi sâu rồi quay lui, ba màu
needs: [bfs, de-quy, stack]
mainTask: co-vong-lap
lab:
  id: dfs
  title: DFS
  text: Đi sâu theo từng nhánh, xem các đỉnh chuyển từ trắng sang xám rồi đen.
videos:
  - "Urx87-NMm6c | Depth-first search in 4 minutes | Michael Sambol | Cả video | Đi hết một nhánh rồi mới quay lại, thấy bằng hình. | Đổi ngăn xếp thành hàng đợi thì thuật toán thành gì?"
sources:
  - "The import system | https://docs.python.org/3/reference/import.html | Import vòng giữa các module là một vòng lặp trong đồ thị phụ thuộc"
---

# 1. Đi trong mê cung
> Bạn cầm một viên phấn và một cuộn dây.

:::hoi doan-1 tay
Cách nào chỉ cần nhớ ít nhất?
- [ ] Mỗi lúc thử tất cả các ngã rẽ cùng lúc :: Đó là BFS. Phải nhớ cả vành ngoài của vết loang.
- [x] Đi hết một lối, cụt thì lần dây quay lại ngã rẽ gần nhất :: Chỉ phải nhớ đúng đường đang đi. Phấn để đánh dấu chỗ đã qua.
- [ ] Đi ngẫu nhiên, không nhớ gì :: Có thể đi vòng quanh mãi.
:::

:::hoi nhac-1 tay
Nhắc bài BFS. Vì sao BFS không cần so sánh các đường đi với nhau?
- [x] Vì lần đầu gặp một đỉnh đã là đường ít bước nhất :: Đó là nhờ thứ tự của queue. DFS hôm nay dùng stack nên **không** có tính chất này.
- [ ] Vì nó chỉ tìm đúng một đường rồi dừng, không có gì để so :: Nó tìm đường tới mọi đỉnh.
- [ ] Vì đồ thị không có vòng :: BFS chạy được cả khi có vòng.
:::

# 2. Chỉ đổi queue thành stack
> BFS lấy việc cũ nhất, DFS lấy việc mới nhất.

Lấy đúng code BFS, đổi `popleft()` thành `pop()` là được DFS. Nhưng cách viết hay gặp hơn là đệ quy, vì call stack chính là cái stack đó:

> Thăm đỉnh u: đánh dấu u. Với mỗi hàng xóm chưa đánh dấu, thăm nó.

| | BFS | DFS |
|---|---|---|
| Cấu trúc | Queue | Stack, hoặc đệ quy |
| Đường ít bước nhất | Có | Không |
| Bộ nhớ | Cả một lớp, có thể rất rộng | Một đường đi, có thể rất sâu |
| Hợp với | Khoảng cách | Vòng lặp, thứ tự, thử mọi khả năng |

# 3. Phát hiện vòng lặp
> File a import b, b import c, c lại import a.

Trong đồ thị một chiều, gặp lại một đỉnh **chưa chắc** đã có vòng. A → B → D và A → C → D: đi tới D hai lần nhưng không có vòng nào.

Có vòng khi gặp lại một đỉnh **vẫn còn nằm trên đường đang đi**. Vì vậy cần ba trạng thái, quen gọi là ba màu:

- **Trắng:** chưa tới.
- **Xám:** đang ở trên đường đi hiện tại, chưa xong.
- **Đen:** đã thăm xong nó và mọi thứ đi tới được từ nó.

Gặp hàng xóm **xám** là có vòng. Gặp hàng xóm **đen** thì bỏ qua, an toàn.

:::hoi vi-sao tay
Chỉ dùng hai trạng thái, đã gặp và chưa gặp, thì sai ở đâu?
- [ ] Chạy vô hạn khi đồ thị có hai đường cùng tới một đỉnh :: Vẫn dừng, vì mỗi đỉnh chỉ thăm một lần.
- [x] Báo có vòng ở đồ thị A → B → D, A → C → D :: Lần thứ hai tới D thì thấy đã gặp, tưởng là vòng. Thật ra D đã xong từ lâu.
- [ ] Bỏ sót vòng :: Nó báo thừa chứ không bỏ sót.
:::

# 4. Ba màu
> Màu cam là đỉnh đang đứng, viền xanh là xám, nền trắng là đen (đã xong).

## Làm thử bằng tay: vòng hay không vòng

Đồ thị A → B, A → C, B → D, C → D. Bắt đầu từ A:

| Bước | Đang xám (trên đường) | Đã đen |
|---|---|---|
| vào A | A | |
| vào B | A, B | |
| vào D | A, B, D | |
| D xong | A, B | D |
| B xong | A | D, B |
| vào C | A, C | D, B |
| C nhìn D: **đen**, bỏ qua | A, C | D, B |

Gặp lại D nhưng nó đã đen, nên không có vòng. Giờ thêm cạnh D → A: lúc đang ở D nhìn thấy A **còn xám**, tức là từ A đi tới D rồi quay về được A. Đó là vòng.

Chỉ dùng hai màu "đã gặp, chưa gặp" thì không phân biệt nổi hai trường hợp trên. Đó là lý do phải có màu thứ ba.

Chi phí vẫn là O(V + E): mỗi đỉnh chuyển trắng sang xám sang đen đúng một lần, mỗi cạnh được nhìn một lần.


:::thuat khoa=co-vong-lap
## Tìm vòng lặp
goi: tim(g)
nhap: g = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": ["E"], "E": []} :: Danh sách kề, một chiều
mau: Có vòng | g={"A": ["B"], "B": ["C", "D"], "C": ["E"], "D": [], "E": ["B"]}
mau: Hai cụm rời | g={"A": ["B"], "B": [], "C": ["D"], "D": ["C"]}
mau: Tự trỏ vào mình | g={"A": ["B"], "B": ["B"]}
kiem: 1 <= len(g) <= 10 and all(v in g for ds in g.values() for v in ds) :: Tối đa 10 đỉnh, đỉnh nào được nhắc tới cũng phải có mặt trong dict.
ve: dt g | dang=u | da=[k for k, m in mau.items() if m == "đen"] | cho=[k for k, m in mau.items() if m == "xám"] | canh=(u, v) | nhan=mau | ten=Đồ thị
ve: goi | ten=Đường đang đi, cũng chính là call stack
bien: u
nhan: {u}
chi: tham
---
mau = {}

def tham(g, u):
    mau[u] = "xám"  #= Tới một đỉnh: tô xám  #: Tới {u}, tô xám. Nó đang nằm trên đường đi.
    for v in g[u]:  #= Nhìn từng đỉnh đi tới được
        if mau[v] == "xám":  #?? Từ {u} nhìn sang {v}, đang là màu {mau[v]}. Có vòng không? | Có vòng | Chưa kết luận được  #: Nhìn {v}, đang là màu {mau[v]}. || Nó còn nằm trên đường đang đi. || Chưa phải vòng.
            return True  #= Gặp đỉnh xám: có vòng  #: Có vòng: từ {u} quay lại {v}.
        if mau[v] == "trắng" and tham(g, v):  #= Gặp đỉnh trắng: đi tiếp vào đó
            return True
    mau[u] = "đen"  #= Hết hàng xóm: tô đen, quay lại  #: Xong mọi lối đi từ {u}, tô đen rồi quay lại.
    return False

def tim(g):
    for k in g:
        mau[k] = "trắng"
    u = v = None  #= Mọi đỉnh đều trắng  #: Mọi đỉnh đều trắng.
    for u in g:  #= Bắt đầu từ từng đỉnh còn trắng, vì đồ thị có thể rời nhau
        if mau[u] == "trắng" and tham(g, u):
            return True
    return False  #= Hết đỉnh: không có vòng  #: Mọi đỉnh đều đen, không có vòng nào.
:::

Vòng lặp ở cuối hàm `tim` rất hay bị quên. Đồ thị có thể gồm nhiều cụm rời nhau, đi từ một đỉnh thì không tới được cụm khác.

# 5. Tự code: phát hiện vòng lặp
> Dùng ba màu. Nhớ trường hợp đồ thị rời nhau.

:::code co-vong-lap
:::

# 6. Trong AI: agent gọi nhau thành vòng
> Agent A nhờ B, B nhờ C, C lại nhờ A. Tiền API chạy mãi không dừng.

:::chay kiem_workflow.py
luong = {  #: Mỗi bước chuyển tiếp cho những bước nào.
    "nghien_cuu": ["viet"],
    "viet": ["duyet"],
    "duyet": ["viet", "dang"],     # chưa đạt thì gửi viết lại
    "dang": [],
}

def tim_vong(g):  #: `xam` là list chứ không phải set, vì cần giữ **thứ tự** để in ra được vòng.
    xam, den = [], set()
    def tham(u):
        if u in xam:  #: Gặp lại đỉnh đang trên đường: cắt từ chỗ đó tới cuối, thêm nó lần nữa cho thấy rõ là quay về.
            return xam[xam.index(u):] + [u]
        if u in den:  #: Đã xem xong, chắc chắn an toàn.
            return None
        xam.append(u)  #: Bước lên đường.
        for v in g[u]:
            if vong := tham(v):  #: Dấu `:=` vừa gán vừa hỏi: gọi hàm, đặt tên cho kết quả, và nếu có vòng thì trả lên ngay.
                return vong
        den.add(xam.pop())  #: Xem hết hàng xóm mà không có vòng: rời khỏi đường, sang đen.
        return None
    for u in g:  #: Thử từ mọi đỉnh, vì có thể có cụm rời.
        if vong := tham(u):
            return vong
    return None

print("Vòng:", " → ".join(tim_vong(luong)))
:::

Không phải vòng nào cũng sai. Viết rồi duyệt rồi viết lại là vòng **có chủ đích**. Nhưng bạn phải biết nó ở đâu để đặt giới hạn số lần. Phase 9 dành hẳn một bài cho việc này.

# 7. Lỗi hay gặp
> Lỗi đầu gây sai, lỗi sau gây chết.

:::hoi loi-1
In ra gì?
```
g = {"A": ["B", "C"], "B": ["C"], "C": []}
gap = set()
def tham(u):
    if u in gap:
        return True
    gap.add(u)
    return any(tham(v) for v in g[u])
print(tham("A"))
```
- [ ] False :: Đồ thị này đúng là không có vòng, nhưng hàm không biết.
- [x] True :: Tới C lần hai qua A → C thì thấy đã gặp nên báo có vòng. Phải phân biệt "đang trên đường đi" với "đã xong".
- [ ] Báo RecursionError :: Mỗi đỉnh chỉ đi sâu một lần.
:::

:::hoi loi-2 tay
Đếm đảo bằng DFS đệ quy trên lưới 1 000 × 1 000 toàn đất thì sao?
- [ ] Chạy tốt, chỉ có một đảo :: Chỉ một đảo, nên đường đi dài tới một triệu ô.
- [x] RecursionError :: Đường đi có thể sâu cả triệu tầng, Python mặc định chỉ cho khoảng 1 000. Dùng stack tự quản lý, hoặc BFS.
- [ ] Đếm ra nhiều đảo hơn thật :: Nó dừng hẳn vì lỗi.
:::

# 8. Bài tập
> Hỏi trước: cần hai màu hay ba màu?

:::baitap dem-cum to-hai-mau vung-bi-vay
:::

# 9. Kiểm tra
> Giải thích bằng ví dụ import file.

:::giaithich giai-thich
Vì sao tìm vòng lặp trong đồ thị một chiều cần ba trạng thái chứ không phải hai?
- Gặp lại một đỉnh có hai trường hợp khác nhau.
- Nếu đỉnh đó còn đang trên đường đi hiện tại thì có vòng.
- Nếu nó đã được thăm xong từ một nhánh khác thì không có vòng.
- Hai trạng thái không phân biệt được hai trường hợp này.
:::

:::hoi kt-1 tay
Cần số bước ít nhất từ A tới B. Dùng gì?
- [x] BFS :: Lan theo lớp nên gặp B lần đầu là ngắn nhất.
- [ ] DFS :: DFS có thể tới B bằng đường rất vòng trước.
- [ ] Cái nào cũng được :: Chỉ được nếu chỉ cần biết có tới được hay không.
:::
