---
title: Topological Sort
phase: 3
order: 19
summary: Xếp thứ tự công việc sao cho việc cần trước luôn đứng trước. Cách pip, make và PyTorch đang làm.
pattern: đếm số việc còn phải chờ
needs: [dfs, bfs]
mainTask: thu-tu-hoc
lab:
  id: topo-sort
  title: Topological Sort
  text: Gỡ dần các việc không còn phải chờ ai, và thấy vòng lặp làm nó kẹt lại.
videos:
  - "EgI5nU9etnU | Course Schedule - Graph Adjacency List - Leetcode 207 | NeetCode | Xem sau khi nộp bài chính | Giải cùng bài toán bằng DFS, khác cách trong bài này. | Cách trong video phát hiện vòng lặp bằng gì?"
sources:
  - "graphlib | https://docs.python.org/3/library/graphlib.html | Python có sẵn TopologicalSorter, gặp vòng thì ném CycleError"
  - "Autograd mechanics | https://docs.pytorch.org/docs/stable/notes/autograd.html | PyTorch dựng đồ thị các phép tính rồi đi ngược lại để tính gradient"
---

# 1. Mặc đồ buổi sáng
> Tất phải đi trước giày. Áo sơ mi phải mặc trước áo khoác.

:::hoi doan-1 tay
Có bao nhiêu thứ tự đúng để mặc bốn món đó?
- [ ] Đúng một :: Tất và áo không liên quan gì nhau, xen kẽ thế nào cũng được.
- [x] Nhiều hơn một :: Có 6 thứ tự đúng. Topological sort chỉ cần tìm ra **một** thứ tự hợp lệ.
- [ ] 24, thứ tự nào cũng được :: Có những thứ tự sai, như đi giày trước tất.
:::

:::hoi nhac-1 tay
Nhắc bài DFS. Trong đồ thị phụ thuộc có một vòng lặp A → B → A. Xếp thứ tự được không?
- [ ] Được, chọn A trước :: Nhưng A lại cần B trước.
- [x] Không thể :: Không ai đứng trước được. Vì vậy bài này luôn đi kèm việc phát hiện vòng.
- [ ] Được nếu có thêm C :: C không gỡ được vòng giữa A và B.
:::

# 2. Gỡ dần những việc không chờ ai
> Nhìn danh sách việc, việc nào làm được ngay?

Ghi cạnh mỗi việc một con số: **còn phải chờ mấy việc**. Việc nào ghi số 0 thì làm ngay. Làm xong một việc thì những việc đang chờ nó giảm số đi 1. Số nào về 0 thì tới lượt.

Lặp lại tới khi hết việc. Cách này tên là thuật toán Kahn.

Nếu tới lúc không còn việc nào ghi số 0 mà vẫn còn việc chưa làm, thì những việc còn lại đang chờ lẫn nhau: có vòng.

# 3. Vì sao không sắp xếp bình thường
> `sorted` cần so được **mọi** cặp.

Tất và áo khoác, cái nào trước? Không ai trước ai. `sorted` cần câu trả lời cho mọi cặp, còn ở đây chỉ có vài cặp có quan hệ, và quan hệ đó còn bắc cầu qua nhau.

Dữ liệu dạng này là **DAG**: đồ thị một chiều không có vòng (directed acyclic graph). Bạn sẽ gặp chữ này liên tục: Airflow, dbt, workflow của agent, đồ thị tính toán của PyTorch đều là DAG.

Chi phí là O(V + E), như BFS.

:::hoi vi-sao tay
Mười việc không việc nào phụ thuộc việc nào, và bạn có 10 người. Mất mấy đợt?
- [x] Một đợt :: Cả 10 việc đều ghi số 0 ngay từ đầu. Các việc cùng ghi số 0 ở một thời điểm thì làm song song được.
- [ ] 10 đợt :: Đó là khi mỗi việc phải chờ việc trước.
- [ ] Không xác định được :: Số đợt bằng độ dài chuỗi phụ thuộc dài nhất, ở đây là 1.
:::

# 4. Xem số việc phải chờ giảm dần
> Số dưới mỗi đỉnh là số việc còn phải chờ.

## Làm thử bằng tay

Bốn môn: Toán, Python, ML, DL. ML cần Toán và Python. DL cần ML.

| Bước | Số việc còn chờ | Làm được ngay | Kết quả |
|---|---|---|---|
| Đầu | Toán 0, Python 0, ML 2, DL 1 | Toán, Python | |
| Học Toán | ML còn 1 | Python | Toán |
| Học Python | ML còn 0 | ML | Toán, Python |
| Học ML | DL còn 0 | DL | Toán, Python, ML |
| Học DL | | | Toán, Python, ML, DL |

Học Python trước Toán cũng được. Một DAG thường có **nhiều** thứ tự đúng, và bài toán chỉ đòi một cái.

Con số "còn phải chờ mấy việc" có tên chính thức là **bậc vào** (*in-degree*): số mũi tên đi vào đỉnh đó.


:::thuat khoa=thu-tu-hoc
## Kahn
goi: xep(g)
nhap: g = {"python": ["numpy", "dsa"], "toan": ["ml"], "numpy": ["ml"], "dsa": ["agent"], "ml": ["llm"], "llm": ["agent"], "agent": []} :: Việc → các việc phải chờ nó
mau: Có vòng | g={"a": ["b"], "b": ["c"], "c": ["b", "d"], "d": []}
mau: Làm song song được hết | g={"a": [], "b": [], "c": []}
kiem: 1 <= len(g) <= 10 and all(v in g for ds in g.values() for v in ds) :: Tối đa 10 việc, việc nào được nhắc tới cũng phải có trong dict.
ve: dt g | dang=u | da=ra | cho=q | nhan=cho | canh=(u, v) | ten=Mũi tên đi từ việc phải làm trước
ve: hang q | ten=Queue các việc làm được ngay
ve: hang ra | ten=Thứ tự đã xếp
---
from collections import deque

def xep(g):
    u = v = None
    cho = {k: 0 for k in g}  #= Đếm mỗi việc phải chờ mấy việc
    for ds in g.values():
        for k in ds:
            cho[k] += 1
    ra = []
    q = deque(k for k in g if cho[k] == 0)  #= Việc không chờ ai thì vào queue  #: Các việc không phải chờ ai: {", ".join(q) if q else "không có"}.
    while q:
        u = q.popleft()
        ra.append(u)  #= Lấy một việc ra làm  #: Làm {u}. Thứ tự tới giờ: {ra}.
        for v in g[u]:
            cho[v] -= 1  #= Việc đang chờ nó giảm số chờ đi 1  #? {v} đang chờ {cho[v] + 1} việc, vừa xong một việc. Còn chờ mấy? | {cho[v]} | {cho[v] + 1} | {cho[v] + 2}  #: {v} bớt được một việc phải chờ, còn {cho[v]}.
            if cho[v] == 0:
                q.append(v)  #= Số chờ về 0 thì vào queue  #: {v} không còn phải chờ ai, cho vào queue.
    if len(ra) < len(g):  #= Còn việc chưa làm: có vòng  #: Làm được {len(ra)} trên {len(g)} việc. || Các việc còn lại chờ lẫn nhau, có vòng. || Đủ, không có vòng.
        return None
    return ra
:::

# 5. Tự code: thứ tự học các môn
> Để ý chiều của cặp dữ liệu vào.

:::code thu-tu-hoc
:::

# 6. Trong AI: PyTorch tính gradient theo thứ tự nào
> Mỗi phép tính là một đỉnh. Backpropagation đi ngược thứ tự topological.

:::chay backward.py
# y = (a * b) + a. Mỗi đỉnh nhớ giá trị và cách truyền gradient về các đỉnh vào.
gt = {"a": 3.0, "b": 2.0}
gt["tich"] = gt["a"] * gt["b"]  #: Tính xuôi: 3 × 2 = 6.
gt["y"] = gt["tich"] + gt["a"]  #: 6 + 3 = 9.
vao = {  #: Với mỗi đỉnh: nó được tính từ những đỉnh nào, và **đạo hàm** theo từng đỉnh đó là bao nhiêu.
    "y": [("tich", 1.0), ("a", 1.0)],  #: Phép cộng: mỗi bên tăng 1 thì tổng tăng 1.
    "tich": [("a", gt["b"]), ("b", gt["a"])],  #: Phép nhân: `a` tăng 1 thì tích tăng `b`, và ngược lại.
    "a": [],
    "b": [],
}
def thu_tu(goc):
    ra, gap = [], set()
    def tham(u):
        if u in gap:
            return
        gap.add(u)
        for v, _ in vao[u]:
            tham(v)
        ra.append(u)  #: Ghi **sau khi** mọi đỉnh vào đã ghi xong. DFS ghi muộn như vậy cho ra thứ tự topological.
    tham(goc)
    return ra[::-1]  #: Đảo lại: kết quả đứng trước, đầu vào đứng sau.
g = dict.fromkeys(gt, 0.0)  #: Gradient của mọi đỉnh bắt đầu từ 0.
g["y"] = 1.0  #: `y` thay đổi theo chính nó với tỉ lệ 1.
for u in thu_tu("y"):
    for v, dao_ham in vao[u]:
        g[v] += g[u] * dao_ham  #: Dùng `+=` vì `a` nhận từ hai nơi. Viết `=` là mất một nửa. Tới lượt `u` thì `g[u]` đã được cộng đủ, nhờ thứ tự topological.
print("Thứ tự:", thu_tu("y"))
print("dy/da =", g["a"], " dy/db =", g["b"])
:::

Phải xử lý `tich` xong rồi mới tới `a`, vì `a` nhận gradient từ **hai** nơi và phải cộng đủ cả hai. Đó chính là "việc phải chờ". Phase 6 bạn sẽ tự viết một bản đầy đủ.

# 7. Lỗi hay gặp
> Chiều mũi tên và vòng lặp.

:::hoi loi-1 tay
Đề cho cặp `[a, b]` nghĩa là "muốn học a phải học b trước". Mũi tên phải vẽ thế nào để dùng thuật toán trên?
- [ ] a → b :: Vậy thì a được làm trước, ngược hẳn với đề.
- [x] b → a :: Mũi tên đi từ việc làm trước sang việc làm sau, và a là việc phải chờ. Đọc kỹ chiều của cặp trước khi viết.
- [ ] Chiều nào cũng được :: Vẽ ngược thì ra thứ tự ngược.
:::

:::hoi loi-2 tay
Quên bước so `len(ra)` với số việc ở cuối. Đồ thị có vòng thì hàm trả về gì?
- [ ] Hàm chạy mãi không dừng vì queue không bao giờ rỗng :: Queue sẽ rỗng nên vòng lặp vẫn kết thúc.
- [x] Một danh sách thiếu việc, không báo gì :: Các việc trong vòng và các việc chờ chúng bị bỏ im lặng. Đây là lỗi rất khó phát hiện trong pipeline thật.
- [ ] Báo KeyError :: Không có key nào bị thiếu.
:::

# 8. Bài tập
> Bài khó thêm yếu tố thời gian.

:::baitap mot-thu-tu-duy-nhat so-dot-song-song thoi-gian-build
:::

# 9. Kiểm tra
> Lấy ví dụ từ chính lộ trình học của bạn.

:::giaithich giai-thich
Thuật toán Kahn phát hiện vòng lặp bằng cách nào?
- Nó chỉ làm những việc không còn phải chờ ai.
- Trong một vòng, việc nào cũng chờ một việc khác trong vòng, nên số chờ không bao giờ về 0.
- Vì vậy các việc đó không bao giờ vào queue.
- Kết thúc mà số việc đã làm ít hơn tổng số việc thì có vòng.
:::

:::hoi kt-1 tay
Bản đồ học ở trang chủ của web này vẽ các bài và mũi tên phụ thuộc. Điều gì bắt buộc phải đúng?
- [x] Đồ thị không có vòng :: Nếu có vòng thì không ai bắt đầu học được. Lúc dựng web có bước kiểm tra điều này.
- [ ] Mỗi bài chỉ có một bài cần trước :: Nhiều bài cần hai, ba bài trước.
- [ ] Bài nào cũng có mũi tên đi ra :: Bài cuối cùng không dẫn tới đâu.
:::
