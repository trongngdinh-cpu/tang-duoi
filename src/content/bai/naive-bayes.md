---
title: Naive Bayes
phase: 5
order: 12
summary: Bayes cộng một giả định ngây thơ. Train bằng một lượt đếm, và là baseline văn bản rất khó bị đánh bại.
pattern: đếm theo lớp rồi cộng log
needs: [xac-suat, do-phan-lop]
mainTask: naive-bayes
lab:
  id: naive-bayes
  title: Từng từ bỏ phiếu
  text: Mỗi từ trong câu đẩy cán cân về một lớp, xem log cộng dồn.
videos:
  - "O2L2Uv9pdDA | Naive Bayes, Clearly Explained!!! | StatQuest with Josh Starmer | Cả video | Tính tay một ví dụ lọc thư rác từ đầu tới cuối. | Vì sao phải cộng thêm 1 vào mọi số đếm?"
sources:
  - "scikit-learn, Naive Bayes | https://scikit-learn.org/stable/modules/naive_bayes.html | Các biến thể multinomial, Bernoulli, Gaussian"
  - "Speech and Language Processing | https://web.stanford.edu/~jurafsky/slp3/ | Chương về Naive Bayes và phân loại văn bản"
---

# 1. Một triệu câu, một giây
> Cần phân loại bình luận khen hay chê ngay hôm nay, trên laptop.

:::hoi doan-1 tay
Bạn thử gì đầu tiên?
- [ ] Fine-tune một LLM trên vài nghìn câu đã gắn nhãn khen hoặc chê :: Tốn GPU, tốn ngày, và không biết có hơn cách đơn giản không.
- [x] Đếm xem từ nào hay có trong câu khen, từ nào hay có trong câu chê :: Naive Bayes, train một triệu câu trong vài giây. Có con số này rồi mới biết LLM đáng giá bao nhiêu.
- [ ] Tự viết danh sách từ khen chê :: Làm được, nhưng máy đếm thì đầy đủ và khách quan hơn.
:::

:::hoi nhac-1 tay
Nhắc bài Bayes. Posterior tỉ lệ với cái gì?
- [x] Prior nhân likelihood :: Hôm nay likelihood của cả câu được tách thành tích của từng từ.
- [ ] Chỉ likelihood :: Quên prior thì lớp hiếm bị báo quá nhiều.
- [ ] Prior cộng likelihood :: Nhân, không cộng. Cộng là khi đã lấy log.
:::

# 2. Hội đồng không nói chuyện với nhau
> Mỗi giám khảo chỉ nghe đúng một từ rồi viết phiếu.

Giám khảo "tuyệt" gần như luôn viết "khen". Giám khảo "không" thì phân vân. Không ai biết người khác nghe gì, nên cụm "không tuyệt" làm họ bối rối.

Đó là chữ **naive**: giả vờ mọi từ độc lập với nhau khi biết lớp. Giả định sai rõ ràng, nhưng cộng hàng chục phiếu lại thì thứ hạng vẫn thường đúng.

# 3. Đếm và cộng log
> Toàn bộ "train" là đếm.

## Tính tay một lần

Dữ liệu train: câu khen "phim hay" và "rất hay", câu chê "phim tệ". Chấm câu mới: "phim hay".

Từ điển có 4 từ: phim, hay, rất, tệ. Với mỗi bên, ta nhân ba con số: bên đó chiếm bao nhiêu phần câu, và từng từ của câu mới hay gặp ở bên đó tới đâu.

**Bên khen** chiếm 2/3 số câu, có 4 từ, trong đó "phim" 1 lần, "hay" 2 lần. Đếm bao nhiêu thì cộng thêm 1, để không từ nào bằng 0. Mẫu số vì vậy cộng thêm 4, là số từ trong từ điển:

- "phim": (1 + 1)/(4 + 4) = 0,25. "hay": (2 + 1)/8 = 0,375.
- Tích: 0,667 × 0,25 × 0,375 = **0,0625**.

**Bên chê** chiếm 1/3 số câu, có 2 từ, "phim" 1 lần, "hay" 0 lần:

- "phim": (1 + 1)/(2 + 4) = 0,333. "hay": (0 + 1)/6 = 0,167.
- Tích: 0,333 × 0,333 × 0,167 = **0,0185**.

Khen thắng, với xác suất 0,0625 / (0,0625 + 0,0185) ≈ 77%. Nếu không cộng 1 thì "hay" chưa từng có trong câu chê sẽ cho xác suất 0, và cả tích thành 0.

## Công thức

$$
P(c \mid \text{câu}) \propto P(c) \prod_{t \in \text{câu}} P(t \mid c)
\quad\Rightarrow\quad
\text{điểm}(c) = \log P(c) + \sum_{t} \log P(t \mid c)
$$

$$
P(t \mid c) = \frac{\text{đếm}(t, c) + \alpha}{\text{tổng số từ của } c + \alpha V}
$$

Dấu $\prod$ là "nhân hết lại", giống $\sum$ là "cộng hết lại". Dấu $\propto$ đọc là "tỉ lệ với". $c$ là một bên (khen hoặc chê), $t$ là một từ. Vế bên phải đổi nhân thành cộng log: nhân hàng nghìn số bé thì máy làm tròn về 0, cộng log thì không.

$V$ là số từ trong từ điển. $\alpha$ (thường là 1) là **Laplace smoothing**: không có nó thì một từ chưa gặp làm cả tích bằng 0, bất kể mọi từ khác nói gì.

**Các biến thể**: đếm số lần (multinomial) cho văn bản, có hay không (Bernoulli) cho câu ngắn, hình chuông (Gaussian) cho đặc trưng là số thực.

**Dùng khi**: ít dữ liệu, cần nhanh, cần baseline. **Đừng tin con số xác suất** của nó: vì đếm trùng các bằng chứng dính nhau, nó hay ra 0,9999 hoặc 0,0001. Thứ hạng thì dùng được.

:::hoi vi-sao tay
Từ "miễn" và "phí" luôn đi cùng nhau. Naive Bayes sẽ thế nào?
- [ ] Bỏ qua một trong hai từ, vì từ kia đã nói đủ :: Nó không biết hai từ dính nhau.
- [x] Tính bằng chứng đó hai lần, nên quá tự tin :: Hai giám khảo chép bài nhau mà vẫn được tính hai phiếu.
- [ ] Báo lỗi :: Không có lỗi nào.
:::

# 4. Từng từ đẩy cán cân
> Cột cao hơn là lớp đang dẫn điểm.

:::thuat khoa=naive-bayes
## Chấm điểm một câu
goi: cham(khen, che, cau)
nhap: khen = "phim hay tuyệt vời rất hay" :: Mọi từ trong các câu khen
nhap: che = "phim dở chán rất tệ dở" :: Mọi từ trong các câu chê
nhap: cau = "phim rất hay" :: Câu cần đoán
mau: Có từ lạ | cau="phim siêu dở"
mau: Bị lừa bởi chữ không | cau="không hay"
kiem: khen.split() and che.split() and 1 <= len(cau.split()) <= 8 :: Mỗi ô phải có chữ, câu cần đoán tối đa 8 từ.
ve: tu {"khen": dict_khen, "chê": dict_che} | ten=Số lần đếm được
ve: tu diem | ten=Điểm log của mỗi lớp, số lớn hơn (ít âm hơn) thì thắng
ve: chu chu_giai | ten=Từ đang xét
bien: V, xac_suat_khen
---
import math
from collections import Counter
#%%
def cham(khen, che, cau):
    A, B, chu_giai, xac_suat_khen = Counter(khen.split()), Counter(che.split()), "", None
    dict_khen, dict_che = [f"{k} {v}" for k, v in A.most_common()], [f"{k} {v}" for k, v in B.most_common()]
    V = len(set(A) | set(B))  #= Đếm từ của mỗi lớp và cỡ từ điển  #: Câu khen có {sum(A.values())} từ, câu chê có {sum(B.values())} từ, từ điển có {V} từ.
    diem = {"khen": round(math.log(0.5), 2), "chê": round(math.log(0.5), 2)}  #= Bắt đầu bằng log của prior  #: Hai lớp nhiều như nhau, cùng bắt đầu ở log 0,5 = {diem["khen"]}.
    for t in cau.split():  #= Với từng từ, cộng log xác suất của nó trong mỗi lớp
        pa, pb = (A[t] + 1) / (sum(A.values()) + V), (B[t] + 1) / (sum(B.values()) + V)
        chu_giai = f"{t}: khen ({A[t]}+1)/{sum(A.values()) + V} = {pa:.3f}, chê ({B[t]}+1)/{sum(B.values()) + V} = {pb:.3f}"
        diem = {"khen": round(diem["khen"] + math.log(pa), 2), "chê": round(diem["chê"] + math.log(pb), 2)}  #: "{t}" {"nghiêng về khen" if pa > pb else "nghiêng về chê" if pb > pa else "không nghiêng về đâu"}. Điểm: khen {diem["khen"]}, chê {diem["chê"]}.
    xac_suat_khen = round(1 / (1 + math.exp(diem["chê"] - diem["khen"])), 2)  #= Lớp điểm cao hơn thắng  #: Đổi về xác suất: {xac_suat_khen:.0%} là khen.
    return xac_suat_khen
:::

Mẫu "Bị lừa bởi chữ không": câu chê được chấm là khen. Naive Bayes không hiểu thứ tự từ. Đó là lý do cần các mô hình ở Phase 7.

# 5. Tự code: Naive Bayes cho văn bản
> Từ đếm tới dự đoán, nhiều lớp.

:::code naive-bayes
:::

# 6. Trong AI: nó đứng ở đâu so với logistic regression
> Cùng dữ liệu, đổi lượng mẫu.

:::chay nb_va_lr.py
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
r = np.random.default_rng(0)
V = 2000  #: Số từ trong từ điển.
nen = r.dirichlet(np.ones(V) * 0.05)  #: Tần suất từ của ngôn ngữ giả: vài từ rất hay gặp, đa số rất hiếm. `dirichlet` sinh ra các số dương cộng lại bằng 1.
A = nen * np.exp(r.normal(0, 0.8, V))  #: Lớp A hay dùng một số từ hơn, lớp B hay dùng từ khác.
B = nen * np.exp(r.normal(0, 0.8, V))
A /= A.sum()
B /= B.sum()
def sinh(n):
    y = r.integers(0, 2, n)
    X = np.array([r.multinomial(12, B if c else A) for c in y])  #: Mỗi câu là 12 từ bốc **độc lập** theo tần suất của lớp. Đúng y giả định của Naive Bayes.
    return X, y
Xt, yt = sinh(3000)
for n in (20, 100, 1000, 5000):  #: Tăng dần số câu train, cả hai model học trên cùng dữ liệu.
    X, y = sinh(n)
    a = MultinomialNB().fit(X, y).score(Xt, yt)
    b = LogisticRegression(max_iter=500).fit(X, y).score(Xt, yt)
    print(f"{n:5} câu: Naive Bayes {a:.1%}, logistic regression {b:.1%}")
:::

Dữ liệu ở đây được sinh đúng theo giả định của Naive Bayes nên nó thắng. Với văn bản thật và nhiều dữ liệu, logistic regression thường vượt lên. Ít dữ liệu thì giả định mạnh lại là lợi thế.

# 7. Lỗi hay gặp
> Thiếu số 1 bé nhỏ.

:::hoi loi-1
Quên smoothing. In ra gì?
```
dem = {"hay": 5, "tuyệt": 3}
p = 1.0
for t in ["hay", "tuyệt", "xịn"]:
    p *= dem.get(t, 0) / 8
print(p)
```
- [ ] 0.234375 :: Đó là khi chưa gặp từ "xịn".
- [x] 0.0 :: Một từ chưa gặp xóa sạch mọi bằng chứng khác. Lớp nào cũng 0 thì không chọn được lớp nào.
- [ ] Báo KeyError :: `get` có giá trị mặc định.
:::

:::hoi loi-2 tay
Train với 50% thư rác (đã cân bằng cho dễ), nhưng ngoài đời chỉ 5% là rác. Dùng luôn thì sao?
- [ ] Không sao :: Prior học được là 0,5, sai với thực tế.
- [x] Báo rác quá nhiều, vì prior sai :: Sửa prior thành 0,05 là xong, không cần train lại. Đây là một ưu điểm của mô hình tách riêng prior và likelihood.
- [ ] Báo rác quá ít, vì ngoài đời thư rác hiếm hơn :: Prior cao thì báo nhiều hơn.
:::

# 8. Bài tập
> Bài cuối dùng cho dữ liệu là số thực.

:::baitap lam-tron-laplace tu-dac-trung tv-phan-loai-chu gaussian-nb
:::

# 9. Kiểm tra
> Nhớ hội đồng giám khảo.

:::giaithich giai-thich
Vì sao gọi là "naive"? Giả định đó sai mà sao vẫn dùng được?
- Giả vờ các từ độc lập với nhau khi biết lớp.
- Thực tế các từ hay đi cùng nhau nên xác suất tính ra quá tự tin.
- Nhưng để phân lớp chỉ cần lớp đúng có điểm cao nhất, không cần con số chính xác.
- Đổi lại train cực nhanh và cần rất ít dữ liệu.
:::

:::hoi kt-1 tay
α rất lớn, ví dụ 1 000 000. Mô hình sẽ thế nào?
- [ ] Chính xác hơn hẳn, vì không còn xác suất nào bằng 0 làm hỏng phép nhân :: Số đếm thật bị nhấn chìm.
- [x] Mọi từ có xác suất gần như nhau, chỉ còn đoán theo prior :: α là một cái núm regularization: lớn thì underfitting, gần 0 thì overfitting.
- [ ] Báo lỗi :: Phép tính vẫn hợp lệ.
:::
