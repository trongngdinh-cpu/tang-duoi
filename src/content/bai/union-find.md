---
title: Union-Find
phase: 3
order: 22
summary: Hai người có cùng nhóm không, khi các nhóm cứ gộp dần vào nhau. Gần như O(1) mỗi câu hỏi.
pattern: đại diện của nhóm, nén đường
needs: [dfs]
mainTask: union-find
lab:
  id: union-find
  title: Union-Find
  text: Nối từng cặp, xem các nhóm gộp lại và đường đi tới gốc được rút ngắn.
videos:
  - "8f1XPm4WOUc | Number of Connected Components in an Undirected Graph - Union Find - Leetcode 323 - Python | NeetCode | Xem sau khi nộp bài chính | Vẽ rõ mảng cha và phần gộp theo kích thước. | Nén đường làm thay đổi điều gì, và không thay đổi điều gì?"
sources:
  - "scipy DisjointSet | https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.DisjointSet.html | Cấu trúc này trong SciPy, có gộp theo kích thước và nén đường"
---

# 1. Các nhóm cứ lớn dần
> Mỗi phút lại có hai người kết bạn. Sau mỗi lần, có người hỏi: "An với Dũng đã cùng nhóm chưa?"

:::hoi doan-1 tay
Bạn đã biết DFS đếm cụm. Trả lời một triệu câu hỏi xen kẽ với một triệu lần kết bạn bằng DFS thì sao?
- [ ] Ổn, mỗi câu hỏi là một lần loang, mà một lần loang chỉ tốn O(V + E) :: Nhân với một triệu câu hỏi là quá nhiều.
- [x] Quá chậm, vì mỗi câu hỏi phải loang lại từ đầu :: DFS hợp khi đồ thị đứng yên. Ở đây đồ thị đổi liên tục.
- [ ] Không trả lời được :: Trả lời được, chỉ là chậm.
:::

:::hoi nhac-1 tay
Nhắc bài Cây. Cây có n nút thì đi từ một lá lên gốc tốn nhiều nhất bao nhiêu bước?
- [ ] Luôn là log n, vì mỗi tầng của cây chứa gấp đôi tầng trên nó :: Chỉ khi cây cân đối.
- [x] Tới n − 1 bước, nếu cây lệch thành đường thẳng :: Vì vậy bài này phải có cách giữ cho cây thấp.
- [ ] 1 bước :: Chỉ khi mọi nút nối thẳng vào gốc. Đó là đích đến của bài hôm nay.
:::

# 2. Mỗi nhóm có một trưởng nhóm
> Muốn biết hai người cùng nhóm không, chỉ cần hỏi trưởng nhóm của họ là ai.

Ban đầu ai cũng là trưởng của nhóm một người. Mỗi người chỉ nhớ **sếp trực tiếp** của mình.

- **Tìm trưởng:** hỏi sếp, rồi sếp của sếp, tới người không có sếp.
- **Gộp hai nhóm:** trưởng nhóm này nhận trưởng nhóm kia làm sếp. Một phép gán, xong. Không phải báo cho từng người.

Cả cấu trúc là một mảng: `cha[i]` là sếp của i.

# 3. Hai mẹo để cây luôn thấp
> Thiếu chúng thì cây thành đường thẳng và mọi thứ thành O(n).

**Gộp theo kích thước:** nhóm nhỏ nhập vào nhóm lớn. Mỗi lần một người bị sâu thêm một tầng thì nhóm của họ ít nhất gấp đôi, nên không ai sâu quá log₂ n tầng.

**Nén đường:** tìm được trưởng rồi thì cho mọi người vừa hỏi qua nối **thẳng** vào trưởng. Lần sau họ hỏi một câu là xong.

Dùng cả hai thì mỗi thao tác gần như O(1). Con số chính xác là một hàm tăng chậm tới mức không bao giờ quá 5 với mọi dữ liệu có thật.

:::hoi vi-sao tay
Nén đường có làm thay đổi ai cùng nhóm với ai không?
- [ ] Có, vì cha của các nút thay đổi nên nhóm cũng thay đổi :: Trưởng nhóm vẫn là người cũ.
- [x] Không, chỉ đổi đường đi tới trưởng nhóm :: Cùng trưởng thì cùng nhóm. Nối thẳng hay đi vòng đều dẫn tới cùng một trưởng.
- [ ] Có, nó tách nhóm ra :: Không có phép nào tách nhóm. Union-Find chỉ biết gộp.
:::

# 4. Xem các nhóm gộp lại
> Mũi tên đi từ mỗi người lên sếp của họ.

## Làm thử bằng tay

Năm người, 0 tới 4. Lúc đầu `cha = [0, 1, 2, 3, 4]`, ai cũng tự làm trưởng.

| Việc | Trưởng hai bên | Kết quả `cha` | Số nhóm |
|---|---|---|---|
| gộp(0, 1) | 0 và 1 | `[0, 0, 2, 3, 4]` | 4 |
| gộp(2, 3) | 2 và 3 | `[0, 0, 2, 2, 4]` | 3 |
| gộp(1, 3) | **0** và **2** | `[0, 0, 0, 2, 4]` | 2 |
| cùng nhóm(3, 1)? | 0 và 0 | nén: `cha[3] = 0` | 2 |

Dòng ba là chỗ hay sai: gộp 1 với 3 nghĩa là nối hai **trưởng nhóm** với nhau, không phải viết `cha[3] = 1`. Viết như vậy thì số 2 bị bỏ lại một mình.

**Khi nào dùng, khi nào dùng BFS?** Đồ thị có sẵn hết rồi, hỏi một lần: BFS hoặc DFS là đủ. Các cạnh **tới dần dần**, và cứ phải hỏi "giờ hai người này đã nối nhau chưa": Union-Find.


:::thuat khoa=union-find
## Gộp và tìm
goi: chay(n, cap)
nhap: n = 7 :: Số người
nhap: cap = [[0, 1], [2, 3], [1, 3], [4, 5], [3, 5], [0, 4]] :: Các cặp nối nhau
mau: Nối thành dây | cap=[[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6]]
mau: Chưa nối ai | cap=[[0, 0]]
kiem: 1 <= n <= 9 and all(0 <= x < n for c in cap for x in c) :: Tối đa 9 người, số thứ tự từ 0 tới n − 1.
ve: dt {i: [cha[i]] if cha[i] != i else [] for i in range(n)} | dang=x | da=[i for i in range(n) if cha[i] == i] | nhan=nhan | ten=Nền trắng là trưởng nhóm
ve: day cha | sang=x | ten=Mảng cha
bien: a, b, nhom
---
cha, co, nhan = [], [], {}
nhom = 0

def tim(x):
    goc = x
    while cha[goc] != goc:  #= Tìm trưởng: đi lên tới người là sếp của chính mình  #+ bước đi lên
        goc = cha[goc]
    while cha[x] != goc and x != goc:
        x, cha[x] = cha[x], goc  #= Nén đường: nối thẳng mọi người vừa đi qua vào trưởng  #: Nén đường: cho một người nối thẳng vào {goc}.
    return goc

def chay(n, cap):
    global nhom
    a = b = x = None
    cha[:], co[:], nhom = range(n), [1] * n, n  #= Mỗi người là trưởng của nhóm một người
    nhan.update({i: "1 người" for i in range(n)})  #: {n} nhóm, mỗi nhóm một người.
    for a, b in cap:
        x, y = tim(a), tim(b)  #= Tìm trưởng của cả hai  #: Trưởng của {a} là {x}, trưởng của {b} là {y}.
        if x == y:  #= Cùng trưởng: đã cùng nhóm  #?? Trưởng của {a} là {x}, của {b} là {y}. Có phải gộp không? | Không, đã cùng nhóm | Có, khác nhóm  #: Hai trưởng có giống nhau không? || Giống. Đã cùng nhóm, không làm gì. || Khác, phải gộp.
            continue
        if co[x] < co[y]:
            x, y = y, x
        cha[y] = x  #= Khác trưởng: trưởng nhóm nhỏ nhận trưởng nhóm lớn làm sếp
        co[x] += co[y]
        nhom -= 1
        nhan.pop(y)
        nhan[x] = f"{co[x]} người"  #: {y} nhận {x} làm sếp. Nhóm của {x} giờ có {co[x]} người. Còn {nhom} nhóm.
    return nhom
:::

# 5. Tự viết Union-Find
> Chưa tới 20 dòng.

:::code union-find
:::

# 6. Trong AI: gom các tài liệu gần trùng
> A giống B, B giống C. Vậy cả ba là một cụm, chỉ giữ lại một bản để train.

:::chay bo_trung.py
van_ban = ["mèo ngồi trên ghế", "mèo ngồi trên cái ghế", "con mèo ngồi trên cái ghế", "giá vàng hôm nay tăng", "hôm nay giá vàng tăng"]  #: Năm câu, thật ra chỉ là hai ý.

def giong(a, b):  #: **Độ giống Jaccard**: số từ chung chia cho tổng số từ khác nhau. Giống hệt ra 1, không chung từ nào ra 0.
    a, b = set(a.split()), set(b.split())
    return len(a & b) / len(a | b)

cha = list(range(len(van_ban)))  #: Ban đầu mỗi văn bản là một nhóm riêng.
def tim(x):  #: Tìm trưởng nhóm.
    while cha[x] != x:
        cha[x] = cha[cha[x]]  #: Nén đường ngay trong lúc đi: nối thẳng lên ông nội.
        x = cha[x]
    return x

for i in range(len(van_ban)):
    for j in range(i):  #: So mọi cặp. Dữ liệu thật thì không làm nổi, phải dùng MinHash để tìm cặp ứng viên trước.
        if giong(van_ban[i], van_ban[j]) >= 0.8:
            cha[tim(i)] = tim(j)  #: Nối hai trưởng nhóm.

cum = {}  #: Gom theo trưởng nhóm.
for i in range(len(van_ban)):
    cum.setdefault(tim(i), []).append(van_ban[i])  #: Chưa có nhóm này thì tạo list rỗng, rồi thêm vào.
for ds in cum.values():
    print(len(ds), "bản:", ds[0])
:::

Lọc trùng cho dữ liệu train LLM làm đúng như vậy với hàng tỷ tài liệu: tìm các cặp giống nhau, rồi dùng Union-Find gom thành cụm.

# 7. Lỗi hay gặp
> Gán cho người, hay gán cho trưởng nhóm?

:::hoi loi-1
In ra gì?
```
cha = [0, 1, 2, 3]
def tim(x):
    while cha[x] != x:
        x = cha[x]
    return x

for a, b in [(0, 1), (2, 3), (0, 2)]:
    cha[a] = b
print(tim(0) == tim(1))
```
- [ ] True :: Cặp đầu nối 0 với 1, nhưng cặp cuối ghi đè `cha[0]`.
- [x] False :: `cha[a] = b` làm 0 bỏ nhóm của 1 để sang nhóm của 2. Phải gộp hai **trưởng nhóm**: `cha[tim(a)] = tim(b)`.
- [ ] Báo lỗi :: Mọi chỉ số đều hợp lệ.
:::

:::hoi loi-2 tay
Cần **tách** một cặp đã nối ra. Union-Find làm được không?
- [ ] Được, gán lại cha :: Không biết trong nhóm ai còn nối với ai qua đường khác.
- [x] Không, nó chỉ biết gộp :: Nó đã quên mất các cạnh, chỉ nhớ nhóm. Cần tách thì phải dựng lại, hoặc xử lý ngược thời gian: đọc từ cuối về đầu để tách thành gộp.
- [ ] Được, nhưng tốn O(log n) :: Không có thao tác đó.
:::

# 8. Bài tập
> Bài nào cũng là: duyệt các cạnh, gộp, rồi hỏi.

:::baitap canh-thua gop-tai-khoan cay-khung
:::

# 9. Kiểm tra
> So với cách dùng DFS.

:::giaithich giai-thich
Khi nào nên dùng Union-Find thay cho DFS hoặc BFS để xét các nhóm?
- Khi các cạnh được thêm dần và phải trả lời câu hỏi xen kẽ.
- DFS phải loang lại sau mỗi lần thêm, Union-Find chỉ tốn gần O(1).
- Khi chỉ cần biết cùng nhóm hay không, không cần đường đi giữa hai điểm.
:::

:::hoi kt-1 tay
Vì sao nên cho nhóm nhỏ nhập vào nhóm lớn?
- [x] Để ít người bị sâu thêm một tầng hơn :: Làm ngược lại thì cả nhóm lớn cùng sâu thêm, lặp lại vài lần là cây thành đường thẳng.
- [ ] Để trưởng nhóm lớn luôn có số nhỏ nhất :: Số thứ tự của trưởng không có ý nghĩa gì.
- [ ] Vì nhóm lớn được tạo trước :: Không liên quan tới thời điểm.
:::
