---
title: Random forest
phase: 5
order: 14
summary: Một cây thì thất thường, một rừng cây khác nhau thì vững. Bagging, chọn cột ngẫu nhiên, và điểm OOB miễn phí.
pattern: nhiều ý kiến độc lập, lấy trung bình
needs: [decision-tree, lay-mau]
mainTask: rung
lab:
  id: random-forest
  title: Đám đông bỏ phiếu
  text: Mỗi cây chỉ khá hơn đoán bừa một chút, xem cả rừng đúng bao nhiêu.
videos:
  - "J4Wdy0Wc_xQ | StatQuest, Random Forests Part 1 - Building, Using and Evaluating | StatQuest with Josh Starmer | Cả video | Dựng một khu rừng nhỏ và đo bằng mẫu bị bỏ lại. | Vì sao mỗi lần chia chỉ được xem vài cột?"
sources:
  - "Breiman, Random Forests | https://link.springer.com/article/10.1023/A:1010933404324 | Bài báo gốc"
  - "scikit-learn, Ensembles | https://scikit-learn.org/stable/modules/ensemble.html | Tham số quan trọng của random forest"
---

# 1. Đoán số kẹo trong lọ
> 800 người ở hội chợ đoán cân nặng một con bò.

:::hoi doan-1 tay
Không ai đoán đúng. Trung bình của 800 lần đoán thì sao?
- [ ] Cũng sai như từng người :: Người đoán cao, người đoán thấp, phần sai triệt tiêu nhau.
- [x] Lệch chưa tới 1% :: Chuyện có thật năm 1906. Điều kiện: mọi người đoán **độc lập**. Nếu ai cũng nghe theo một người thì trung bình cũng sai theo người đó.
- [ ] Đúng tuyệt đối :: Gần đúng, không phải tuyệt đối.
:::

:::hoi nhac-1 tay
Nhắc bài Cây quyết định. Điểm yếu lớn nhất của một cây sâu là gì?
- [x] Variance cao, đổi vài dòng là ra cây khác :: Lấy trung bình là thuốc trị variance.
- [ ] Bias cao, nó quá đơn giản nên không học nổi dữ liệu :: Cây sâu khớp được gần như mọi thứ.
- [ ] Chạy chậm :: Đi từ gốc tới lá rất nhanh.
:::

# 2. Hội chẩn
> Mười bác sĩ học chung một thầy, đọc chung một quyển sách thì hỏi mười người cũng như hỏi một.

Muốn hội chẩn có ích thì các bác sĩ phải **khác nhau**: học ở nơi khác, từng gặp bệnh nhân khác. Random forest cố tình tạo ra sự khác nhau bằng hai cách.

# 3. Hai lần ngẫu nhiên
> Khác nhau về dữ liệu, khác nhau về câu hỏi.

1. **Bagging**: mỗi cây được train trên một bộ bootstrap, tức là bốc $n$ dòng có hoàn lại. Mỗi bộ thiếu khoảng 37% số dòng.
2. **Chọn cột ngẫu nhiên**: ở **mỗi lần chia**, cây chỉ được xem $\sqrt{d}$ cột bốc ngẫu nhiên. Không có bước này thì cây nào cũng hỏi cùng một câu đầu tiên và cả rừng giống hệt nhau.

Trung bình của $B$ con số có phương sai $\sigma^2$ và tương quan $\rho$:

$$
\text{Var} = \rho \sigma^2 + \frac{1 - \rho}{B} \sigma^2
$$

Ở đây $B$ là số cây, và $\rho$ (đọc là "rô") cho biết các cây giống nhau tới đâu: 1 là y hệt, 0 là không liên quan. Thêm cây chỉ làm nhỏ số hạng thứ hai. Muốn giảm số hạng đầu thì phải giảm $\rho$, tức là làm các cây **khác nhau** hơn.

**OOB (out-of-bag)**: mỗi dòng có khoảng 37% số cây chưa từng thấy nó. Cho riêng các cây đó bỏ phiếu thì được một điểm val miễn phí.

:::hoi vi-sao tay
Tăng số cây từ 100 lên 10 000 có gây overfitting không?
- [ ] Có, vì 10 000 cây thì phức tạp gấp 100 lần so với 100 cây :: Thêm cây chỉ làm trung bình ổn định hơn.
- [x] Không, điểm sẽ đi ngang, chỉ tốn thời gian :: Khác với boosting ở bài sau, nơi thêm cây quá nhiều thì hỏng.
- [ ] Có nếu dữ liệu ít :: Ít dữ liệu thì từng cây overfitting, nhưng thêm cây không làm nặng hơn.
:::

## Vì sao số đông lại đúng

Mỗi cây đúng 70%, ba cây bỏ phiếu **độc lập**. Đa số đúng khi có ít nhất 2 cây đúng:

$$
P = 3 \times 0{,}7^2 \times 0{,}3 + 0{,}7^3 = 0{,}441 + 0{,}343 = 0{,}784
$$

Từ 70% lên 78%. Với 11 cây thì khoảng 92%, với 101 cây thì gần như 100%. Không cây nào giỏi lên cả, chỉ là các lỗi **rơi vào chỗ khác nhau** nên bị số đông át đi.

Điều kiện nằm ở chữ "độc lập". Ba cây giống hệt nhau thì cả ba cùng sai một chỗ, và kết quả vẫn là 70%. Vì vậy toàn bộ thiết kế của random forest xoay quanh việc làm cho các cây khác nhau.

**37% từ đâu ra?** Bốc $n$ lần từ $n$ dòng, có thả lại. Xác suất một dòng **không** được bốc lần nào là $(1 - 1/n)^n$, tiến về $1/e \approx 0{,}368$ khi $n$ lớn.

# 4. Rừng gồm những cây tầm thường
> Mỗi cây chỉ đúng 60%. Để ý khi chúng giống nhau.

:::thuat
## Bỏ phiếu
goi: bo_phieu(p, giong, so_cay)
nhap: p = 0.6 :: Mỗi cây đúng bao nhiêu
nhap: giong = 0 :: Tỉ lệ cây chép bài nhau
nhap: so_cay = 25 :: Số cây
mau: Chép bài nhau nhiều | giong=0.7
mau: Tệ hơn đoán bừa | p=0.45
kiem: 0 < p < 1 and 0 <= giong <= 1 and 1 <= so_cay <= 41 :: p giữa 0 và 1, tỉ lệ chép từ 0 tới 1, tối đa 41 cây.
ve: duong {"cả rừng đúng": ti_le, "một cây đúng": [p] * len(ti_le)} | x=so | ten=Tỉ lệ đúng trên 3 000 câu theo số cây
ve: day phieu | sang=[k for k, v in enumerate(phieu) if v] | ten=Phiếu của các cây ở câu hỏi đầu tiên, 1 là đúng
bien: b, dung
---
import numpy as np
#%%
def bo_phieu(p, giong, so_cay):
    r = np.random.default_rng(1)
    rieng, chung = r.random((3000, so_cay)) < p, r.random((3000, 1)) < p  #= Mỗi cây tự trả lời, đúng với xác suất p
    kq = np.where(r.random((3000, so_cay)) < giong, chung, rieng).astype(int)  #= Một phần các cây chép cùng một đáp án
    ti_le, so, phieu, dung, b = [], [], [], None, None
    for b in range(1, so_cay + 1, 2):  #= Thêm dần cây vào rừng
        dung = round(float((kq[:, :b].sum(axis=1) * 2 > b).mean()), 3)  #= Đáp án là ý kiến của đa số
        ti_le.append(dung)
        so.append(b)
        phieu = kq[0, :b].tolist()  #: {b} cây: câu đầu tiên có {sum(phieu)} phiếu đúng. Cả rừng đúng {dung:.1%} số câu.
    return dung
:::

Mẫu "Chép bài nhau nhiều": thêm bao nhiêu cây cũng chỉ nhích được một chút. Mẫu "Tệ hơn đoán bừa": càng đông càng sai chắc hơn.

# 5. Tự code: rừng
> Dùng lại cây của bài trước. Bài này đã có sẵn một cái cây đơn giản cho bạn.

:::code rung
:::

# 6. Trong AI: mô hình mặc định cho dữ liệu bảng
> Gần như không phải chỉnh gì.

:::chay rung_mac_dinh.py
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
d = load_breast_cancer()
Xa, Xb, ya, yb = train_test_split(d.data, d.target, test_size=0.3, stratify=d.target, random_state=1)
mot = DecisionTreeClassifier(random_state=0).fit(Xa, ya)
print(f"một cây:   {mot.score(Xb, yb):.1%}")
m = RandomForestClassifier(200, oob_score=True, random_state=0).fit(Xa, ya)  #: 200 cây, và bật phần tự chấm bằng các dòng mỗi cây chưa thấy.
print(f"200 cây:   {m.score(Xb, yb):.1%}, OOB ước lượng trước: {m.oob_score_:.1%}")  #: Điểm OOB có được **trước khi** mở tập test, mà sát với điểm thật.
q = permutation_importance(m, Xb, yb, n_repeats=5, random_state=0)  #: Xáo từng cột 5 lần, đo điểm tụt bao nhiêu.
for i in np.argsort(-q.importances_mean)[:4]:
    print(f"   xáo cột {d.feature_names[i]:22} thì tụt {q.importances_mean[i]:.1%}")  #: Tụt rất ít, vì 30 cột này nói gần như cùng một chuyện. Mất cột này thì còn cột kia.
:::

**Permutation importance**: xáo trộn một cột rồi xem điểm tụt bao nhiêu. Dễ hiểu, dùng được cho mọi mô hình. Hai cột dính nhau thì cả hai đều trông như không quan trọng.

# 7. Lỗi hay gặp
> Rừng không chữa được mọi bệnh.

:::hoi loi-1 tay
OOB báo 97%, lên production còn 70%. Mỗi khách hàng có khoảng 20 dòng. Vì sao?
- [ ] OOB dùng sai công thức, phải nhân với tỉ lệ dòng được bốc ra :: Công thức đúng, giả định thì không.
- [x] Dòng "chưa thấy" vẫn có 19 dòng anh em của cùng khách đã thấy :: OOB bốc theo dòng nên rò rỉ theo nhóm. Phải tự chia theo khách hàng.
- [ ] Cần nhiều cây hơn :: Thêm cây không sửa được rò rỉ.
:::

:::hoi loi-2 tay
Dữ liệu có xu hướng tăng đều theo năm, random forest đoán năm tới thấp hơn thực tế. Sửa thế nào?
- [ ] Thêm cây, vì càng nhiều cây thì trung bình càng gần giá trị thật :: Vẫn bị chặn trên bởi giá trị lớn nhất đã thấy.
- [x] Cho nó đoán **mức thay đổi** thay vì giá trị tuyệt đối :: Cây không ngoại suy được. Trừ xu hướng ra trước, hoặc đoán chênh lệch so với năm trước.
- [ ] Tăng độ sâu :: Lá vẫn chỉ là trung bình của quá khứ.
:::

# 8. Bài tập
> Bài đầu chứng minh con số 37%.

:::baitap ngoai-tui dam-dong tv-tim-tham-so xao-cot
:::

# 9. Kiểm tra
> Nhớ buổi hội chẩn.

:::giaithich giai-thich
Vì sao nhiều cây tầm thường ghép lại thành một mô hình tốt? Cần điều kiện gì?
- Sai số của các cây khác nhau triệt tiêu nhau khi lấy trung bình hoặc bỏ phiếu.
- Điều kiện là các cây sai theo những cách khác nhau, và mỗi cây khá hơn đoán bừa.
- Tạo khác biệt bằng bootstrap dữ liệu và chỉ xem vài cột ngẫu nhiên mỗi lần chia.
- Nó giảm variance, không giảm bias.
:::

:::hoi kt-1 tay
Bỏ bước chọn cột ngẫu nhiên, giữ bootstrap. Rừng sẽ thế nào?
- [ ] Tốt hơn, vì cây nào cũng được dùng cột mạnh nhất :: Từng cây mạnh hơn chút, nhưng cả rừng thường kém đi.
- [x] Các cây giống nhau hơn, trung bình bớt có ích :: Cột mạnh nhất luôn được chọn ở gốc của mọi cây.
- [ ] Không chạy được :: Vẫn chạy, tên của nó là bagging.
:::
