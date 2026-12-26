---
title: Decision tree
phase: 5
order: 14
summary: Hỏi từng câu có hay không để chia dữ liệu cho tới khi mỗi nhóm thuần một loại. Đọc được, vẽ được.
pattern: tham lam chọn câu hỏi tốt nhất, rồi đệ quy
needs: [ham-loss, bias-variance, cay]
mainTask: cay-quyet-dinh
lab:
  id: decision-tree
  title: Chọn câu hỏi tốt nhất
  text: Thử từng chỗ cắt, đo độ lẫn lộn hai bên rồi chọn chỗ sạch nhất.
videos:
  - "_L39rN6gz7Y | Decision and Classification Trees, Clearly Explained!!! | StatQuest with Josh Starmer | Cả video | Dựng một cái cây từ đầu, tính tay từng con số Gini. | Khi nào thì dừng chia một nhánh?"
sources:
  - "scikit-learn, Decision Trees | https://scikit-learn.org/stable/modules/tree.html | Thuật toán CART, độ phức tạp, mẹo dùng"
---

# 1. Trò hai mươi câu hỏi
> Tôi nghĩ tới một con vật. Bạn chỉ được hỏi câu có hoặc không.

:::hoi doan-1 tay
Câu hỏi đầu tiên nên là gì?
- [ ] "Nó là con mèo à?" :: Nếu đúng thì hay, nhưng gần như luôn sai và chỉ loại được một con.
- [x] "Nó có biết bay không?" :: Chia các khả năng thành hai nhóm khá cân. Câu hỏi tốt là câu làm giảm sự mù mờ nhiều nhất. Cây quyết định chọn câu hỏi đúng theo cách này.
- [ ] "Bạn thích nó không?" :: Câu trả lời không giúp loại con nào.
:::

:::hoi nhac-1 tay
Nhắc bài Hàm loss. Entropy bằng 0 khi nào?
- [x] Khi chắc chắn, mọi mẫu cùng một loại :: Cây sẽ chia tới khi các nhóm gần như vậy.
- [ ] Khi mọi loại có số mẫu bằng nhau, vì chúng triệt tiêu nhau :: Khi đó entropy lớn nhất.
- [ ] Không bao giờ :: Một nhóm thuần thì đúng bằng 0.
:::

# 2. Bác sĩ khám bệnh
> Sốt không? Có. Ho không? Không. Đau họng không? ...

Mỗi câu trả lời dẫn sang một câu hỏi khác. Tới cuối đường là kết luận. Bạn đọc ngược lại được **vì sao** có kết luận đó, thứ mà mạng neural không cho bạn.

# 3. Đo độ lẫn lộn
> Chọn câu hỏi làm hai bên "sạch" nhất.

## Tính tay một lần

10 người, 6 mua, 4 không mua. Ta đo "độ lẫn lộn" của nhóm bằng: 1 trừ đi tổng bình phương các tỉ lệ. Lúc đầu: $1 - (0{,}6^2 + 0{,}4^2) = 0{,}48$. Nhóm toàn một loại thì ra 0.

**Câu A: "tuổi ≤ 30?"**

- Trái 5 người, 4 mua 1 không: $1 - (0{,}8^2 + 0{,}2^2) = 0{,}32$.
- Phải 5 người, 2 mua 3 không: $1 - (0{,}4^2 + 0{,}6^2) = 0{,}48$.
- Trung bình theo số người: $0{,}5 \times 0{,}32 + 0{,}5 \times 0{,}48 = 0{,}40$. Giảm được 0,08.

**Câu B: "có con?"**

- Trái 4 người, cả 4 mua: ra 0.
- Phải 6 người, 2 mua 4 không: $1 - (0{,}333^2 + 0{,}667^2) = 0{,}444$.
- Trung bình: $0{,}4 \times 0 + 0{,}6 \times 0{,}444 = 0{,}267$. Giảm được **0,213**.

Câu B tốt hơn hẳn, vì nó tách ra được một nhóm sạch hoàn toàn. Máy làm đúng phép tính này cho **mọi cột và mọi chỗ cắt**, rồi chọn câu giảm nhiều nhất.

## Công thức

Trong một nhóm, $p_c$ là tỉ lệ của lớp $c$. **Gini** là xác suất bốc hai mẫu mà chúng khác lớp:

$$
G = 1 - \sum_c p_c^2 \qquad H = -\sum_c p_c \log_2 p_c
$$

$H$ là **entropy**, cách đo thứ hai. Cả hai bằng 0 khi nhóm thuần. Kết quả gần như nhau, Gini nhanh hơn vì không có log.

Mỗi câu hỏi có dạng "cột $j$ nhỏ hơn hoặc bằng $t$?". Chọn câu có **mức giảm** lớn nhất:

$$
\Delta = G(\text{cha}) - \frac{n_L}{n} G(\text{trái}) - \frac{n_R}{n} G(\text{phải})
$$

$n$ là số mẫu của nhóm cha, $n_L$ và $n_R$ là số mẫu rơi sang trái và phải.

Rồi lặp lại cho từng bên. Đây là thuật toán **tham lam**: chọn câu tốt nhất ngay lúc này, không đảm bảo cả cây tốt nhất.

**Không chặn lại thì cây học thuộc lòng**: chia tới khi mỗi lá một mẫu. Chặn bằng độ sâu tối đa, số mẫu tối thiểu mỗi lá, hoặc cắt tỉa sau.

**Ưu**: không cần chuẩn hóa, dùng được cả số lẫn loại, tự bắt được quan hệ kết hợp. **Nhược**: đổi vài dòng dữ liệu là ra cây khác hẳn (variance cao), và ranh giới toàn đường ngang dọc.

:::hoi vi-sao tay
Vì sao cây không cần chuẩn hóa dữ liệu?
- [ ] Vì cây tự chuẩn hóa từng cột về khoảng từ 0 tới 1 trước khi cắt lần đầu :: Nó không làm vậy.
- [x] Vì nó chỉ hỏi "lớn hơn ngưỡng không", đổi đơn vị thì ngưỡng đổi theo :: Thứ tự các mẫu trong cột không đổi nên cây không đổi.
- [ ] Vì cây chỉ dùng số nguyên :: Dùng được cả số thực.
:::

# 4. Thử từng chỗ cắt
> Vùng sáng là nhánh trái.

:::thuat
## Tìm chỗ cắt tốt nhất
goi: cat(x, y)
nhap: x = [1, 2, 3, 5, 6, 8, 9] :: Tuổi xe
nhap: y = [0, 0, 0, 1, 1, 1, 0] :: Có hỏng không
mau: Chia được sạch | y=[0, 0, 0, 1, 1, 1, 1]
mau: Xen kẽ, khó chia | y=[0, 1, 0, 1, 0, 1, 0]
kiem: 2 <= len(x) == len(y) <= 10 and list(x) == sorted(x) and set(y) <= {0, 1} :: Từ 2 tới 10 mẫu, x tăng dần, nhãn 0 hoặc 1.
ve: day y | vung=(0, k - 1) if k else None | ten=Nhãn, xếp theo x tăng dần
ve: tu giam | sang=t | ten=Mức giảm Gini của từng ngưỡng
bien: G, trai, phai, tot
---
#%%
def gini(ds):
    p = sum(ds) / len(ds)
    return round(1 - p * p - (1 - p) ** 2, 3)
def cat(x, y):
    n, k, t, trai, phai, giam, tot = len(y), None, None, None, None, {}, None
    G = gini(y)  #= Đo độ lẫn lộn trước khi chia  #: Trước khi chia, Gini = {G}. Số 0 là thuần, 0,5 là lẫn nhất.
    for k in range(1, n):  #= Thử cắt giữa từng cặp mẫu liền nhau
        if x[k] == x[k - 1]:
            continue
        t = (x[k] + x[k - 1]) / 2
        trai, phai = gini(y[:k]), gini(y[k:])  #= Đo độ lẫn lộn mỗi bên
        giam[t] = round(G - k / n * trai - (n - k) / n * phai, 3)  #= Tính mức giảm, có trọng số theo số mẫu  #: Cắt ở {t}: trái {k} mẫu Gini {trai}, phải {n - k} mẫu Gini {phai}. Giảm được {giam[t]}.
    tot = max(giam, key=giam.get)
    k, t = sum(v <= tot for v in x), tot  #= Chọn chỗ giảm nhiều nhất, rồi làm lại cho từng bên  #: Câu hỏi tốt nhất: "x ≤ {tot}?", giảm {giam[tot]}. Sau đó mỗi bên lại tự hỏi câu của mình.
    return tot
## Dựng cả cây
goi: goc_cay(x, y)
nhap: x = [1, 2, 3, 5, 6, 8, 9] :: Tuổi xe
nhap: y = [0, 0, 0, 1, 1, 1, 0] :: Có hỏng không
mau: Xen kẽ, cây học thuộc | y=[0, 1, 0, 1, 0, 1, 0]
kiem: 2 <= len(x) == len(y) <= 8 and len(set(x)) == len(x) and set(y) <= {0, 1} :: Từ 2 tới 8 mẫu, x khác nhau, nhãn 0 hoặc 1.
ve: cay goc | sang=nut | ten=Cây đang dựng, nhánh trái là "có"
bien: sau
---
#%%
class Nut:
    def __init__(self, ten): self.val, self.left, self.right = ten, None, None
def gini(ds):
    p = sum(ds) / len(ds)
    return 1 - p * p - (1 - p) ** 2
goc = None
def dung(ds, sau):
    global goc
    nhan = [b for _, b in ds]
    nut = Nut("?")
    goc = goc or nut
    if len(set(nhan)) == 1:  #: Nhóm {len(ds)} mẫu, nhãn {nhan}. || Thuần rồi, thành lá. || Còn lẫn, phải hỏi tiếp.
        nut.val = f"lớp {nhan[0]}"
        return nut
    k = min(range(1, len(ds)), key=lambda k: k * gini(nhan[:k]) + (len(ds) - k) * gini(nhan[k:]))
    nut.val = f"≤ {(ds[k - 1][0] + ds[k][0]) / 2:g}"  #= Chọn câu hỏi tốt nhất cho nhóm này  #: Câu hỏi của nút này: x {nut.val}? Trái {k} mẫu, phải {len(ds) - k} mẫu.
    nut.left = dung(ds[:k], sau + 1)  #= Dựng tiếp nhánh trái
    nut.right = dung(ds[k:], sau + 1)  #= Dựng tiếp nhánh phải
    return nut
def goc_cay(x, y):
    global goc
    goc = None
    return dung(sorted(zip(x, y)), 0)
:::

Mẫu "Xen kẽ": cây cần một lá cho mỗi mẫu. 100% đúng trên train và không học được gì.

# 5. Tự code: cây quyết định
> Đệ quy, một thuật toán tham lam, và một điều kiện dừng.

:::code cay-quyet-dinh
:::

# 6. Trong AI: đọc cây thành luật
> Đưa cho người trong nghề xem có hợp lý không.

:::chay doc_cay.py
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier, export_text
d = load_breast_cancer()
for sau in (1, 2, 3, 5, None):  #: `None` là không giới hạn độ sâu, cho chia tới cùng.
    m = DecisionTreeClassifier(max_depth=sau, random_state=0)
    train = m.fit(d.data, d.target).score(d.data, d.target)  #: Chấm trên chính dữ liệu đã học.
    cv = cross_val_score(m, d.data, d.target, cv=5).mean()  #: Chấm trên dữ liệu chưa thấy.
    print(f"sâu {str(sau):4}: train {train:.1%}, cross-validation {cv:.1%}, {m.get_n_leaves()} lá")  #: Cây càng sâu, cột train càng gần 100%, nhưng cột bên cạnh thì không tăng theo.
cay = DecisionTreeClassifier(max_depth=2, random_state=0).fit(d.data, d.target)
print(export_text(cay, feature_names=list(d.feature_names)))  #: In cây thành các câu nếu, thì. Người không biết lập trình cũng đọc được.
:::

# 7. Lỗi hay gặp
> Độ quan trọng của đặc trưng cũng biết nói dối.

:::hoi loi-1 tay
Bảng có cột `ma_khach_hang`, mỗi người một mã. Cây không chặn độ sâu nói đây là đặc trưng quan trọng nhất. Tin không?
- [ ] Tin, vì mỗi mã gắn với đúng một người nên chứa nhiều thông tin nhất :: Với khách mới thì mã đó chưa từng xuất hiện.
- [x] Không. Cột nhiều giá trị cho cây nhiều chỗ cắt để học thuộc :: Độ quan trọng kiểu Gini thiên vị cột nhiều giá trị. Bỏ cột mã đi, và đo bằng permutation importance trên tập val.
- [ ] Tin một nửa :: Hãy bỏ cột đó ra rồi đo lại.
:::

:::hoi loi-2 tay
Cây học giá nhà trên các căn từ 1 tới 10 tỉ. Gặp căn 50 tỉ, nó đoán bao nhiêu?
- [ ] Khoảng 50 tỉ, vì nó suy ra từ xu hướng tăng :: Cây không kéo dài được xu hướng.
- [x] Nhiều nhất khoảng 10 tỉ :: Lá chỉ trả về trung bình của những căn đã thấy. Cây và mọi mô hình ghép từ cây đều không ngoại suy được, rất nguy hiểm với dữ liệu có xu hướng tăng theo thời gian.
- [ ] Báo lỗi :: Nó vẫn trả lời rất tự tin.
:::

# 8. Bài tập
> Bài giữa làm cho cây nhanh hơn hàng trăm lần.

:::baitap gini cat-nhanh cat-tia
:::

# 9. Kiểm tra
> Nhớ trò hai mươi câu hỏi.

:::giaithich giai-thich
Cây quyết định chọn câu hỏi như thế nào? Vì sao phải giới hạn độ sâu?
- Thử mọi cột và mọi ngưỡng, chọn câu làm hai bên thuần nhất, đo bằng Gini hoặc entropy.
- Làm lại đệ quy cho từng bên.
- Không giới hạn thì chia tới khi mỗi lá chỉ có một mẫu, tức là học thuộc.
- Giới hạn độ sâu hoặc số mẫu mỗi lá để giảm variance.
:::

:::hoi kt-1 tay
Nhóm có 5 mẫu lớp A, 5 mẫu lớp B. Gini bằng bao nhiêu?
- [ ] 0 :: Đó là nhóm thuần.
- [x] 0,5 :: 1 - 0,25 - 0,25. Lẫn nhất có thể với hai lớp.
- [ ] 1 :: Hai lớp thì không bao giờ tới 1.
:::
