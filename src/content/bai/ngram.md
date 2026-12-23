---
title: Mô hình ngôn ngữ đầu tiên
phase: 7
order: 3
summary: Đoán từ tiếp theo bằng cách đếm. LLM làm đúng việc này, chỉ thay bảng đếm bằng một mạng neural.
pattern: xác suất của từ tiếp theo, cho biết các từ trước
needs: [bpe, xac-suat]
mainTask: ngram
lab:
  id: ngram
  title: Bigram đếm rồi sinh chữ
  text: Đọc một đoạn ngắn, đếm từ nào hay theo sau từ nào, rồi tự viết tiếp.
videos:
  - "PaCmpygFfXo | The spelled-out intro to language modeling - building makemore | Andrej Karpathy | Nửa đầu, tới hết phần đếm bigram và tính loss | Mô hình ngôn ngữ nhỏ nhất, dựng bằng một bảng đếm. | Vì sao cộng thêm 1 vào mọi ô đếm?"
sources:
  - "Speech and Language Processing, N-gram Language Models | https://web.stanford.edu/~jurafsky/slp3/3.pdf | Chương 3, làm trơn và perplexity"
  - "Prediction and Entropy of Printed English | https://www.princeton.edu/~wbialek/rome/refs/shannon_51.pdf | Shannon 1951, đo độ khó đoán của tiếng Anh"
---

# 1. Bàn phím điện thoại đoán chữ
> Gõ "chúc mừng", nó gợi ý "sinh nhật".

:::hoi doan-1 tay
Bàn phím đời cũ biết gợi ý bằng cách nào?
- [ ] Nó hiểu "chúc mừng" là lời chúc nên tìm trong từ điển các dịp hay được chúc :: Nó không hiểu gì cả.
- [x] Nó đếm: sau "chúc mừng" thì từ nào xuất hiện nhiều nhất trong dữ liệu :: Chỉ là một bảng đếm. Điều đáng ngạc nhiên là LLM được train với **đúng một nhiệm vụ đó**: đoán token tiếp theo.
- [ ] Có người viết sẵn các gợi ý :: Không ai viết nổi hết.
:::

:::hoi nhac-1 tay
Nhắc bài Hàm loss. Đoán từ đúng với xác suất 0,25 thì cross-entropy (log tự nhiên) là bao nhiêu?
- [x] Khoảng 1,39 :: -ln 0,25 = ln 4. Đây chính là loss của mọi LLM.
- [ ] 0,75 :: Đó là 1 trừ đi, không phải cross-entropy.
- [ ] 0,25 :: Đó là xác suất.
:::

# 2. Đọc truyện nhiều tới mức thuộc giọng văn
> "Ngày xửa ngày..." bạn điền ngay được từ tiếp theo.

Bạn không tính toán gì, chỉ là đã gặp quá nhiều lần. Nhìn một từ trước đó thì đoán hơi mù mờ. Nhìn được năm từ thì đoán trúng hơn hẳn. Nhưng nhớ mọi cụm sáu từ từng đọc thì không ai nhớ nổi, và đa số cụm sáu từ bạn **chưa gặp bao giờ**.

Đó là toàn bộ câu chuyện của n-gram, và lý do phải có mạng neural.

# 3. Xác suất của cả câu
> Nhân dồn từng bước đoán.

## Mô hình ngôn ngữ là gì

**Mô hình ngôn ngữ** (*language model*) là một hàm: đưa vào đoạn chữ đã có, trả ra xác suất cho **mọi** từ có thể đứng tiếp. Chỉ vậy thôi. GPT cũng đúng là hàm này, chỉ khác cách tính.

Có hàm đó rồi thì làm được hai việc: chấm xem một câu có tự nhiên không, và viết tiếp bằng cách rút từng từ một.

## Tính tay một lần

Dữ liệu: "tôi ăn cơm", "tôi ăn phở", "tôi uống trà". Đếm bigram:

| Sau "tôi" | Đếm | Xác suất |
|---|---|---|
| ăn | 2 | 2/3 |
| uống | 1 | 1/3 |

| Sau "ăn" | Đếm | Xác suất |
|---|---|---|
| cơm | 1 | 1/2 |
| phở | 1 | 1/2 |

Xác suất của "ăn phở" khi đã có "tôi" là $\frac{2}{3} \times \frac{1}{2} = \frac{1}{3}$.

Còn "uống cơm"? Cặp này chưa từng gặp nên xác suất là 0. Nghe hợp lý, nhưng "uống nước" cũng bị 0, chỉ vì dữ liệu ít. Cộng thêm $k$ chính là để chừa chỗ cho những thứ chưa gặp.


$$
P(w_1, \dots, w_T) = \prod_{t=1}^{T} P(w_t \mid w_1, \dots, w_{t-1})
$$

Đọc bằng lời: xác suất của cả câu bằng xác suất từ thứ nhất, nhân xác suất từ thứ hai khi đã biết từ thứ nhất, cứ thế tới hết. $w_t$ là từ thứ $t$, dấu gạch đứng là "khi đã biết".

N-gram gian lận một chút: chỉ nhìn $n - 1$ từ gần nhất. Với bigram ($n = 2$):

$$
P(b \mid a) = \frac{\text{đếm}(a\,b)}{\text{đếm}(a)}
$$

**Cặp chưa từng gặp** thì xác suất 0, cả câu thành 0, loss thành vô cùng. Cách sửa đơn giản nhất: cộng thêm $k$ vào mọi ô đếm.

$$
P(b \mid a) = \frac{\text{đếm}(a\,b) + k}{\text{đếm}(a) + k V}
$$

**Đo chất lượng**: *perplexity*, tức $e$ mũ loss trung bình. Perplexity 20 nghĩa là model phân vân như thể đang chọn đều giữa 20 từ. Càng thấp càng tốt.

**Lời nguyền**: bảng từ 10 nghìn, trigram có $10^{12}$ ô, hầu hết trống mãi mãi. Bảng đếm không biết "con mèo" và "con chó" giống nhau, nên học câu này không giúp gì cho câu kia. Mạng neural dùng vector nên giúp được.

:::hoi vi-sao tay
Tăng n từ 2 lên 5 trên dữ liệu ít. Loss train và val thay đổi thế nào?
- [ ] Cả hai cùng giảm :: Val sẽ đi hướng khác.
- [x] Train giảm mạnh, val tăng :: n lớn thì mỗi cụm chỉ gặp một lần, model thuộc lòng câu cũ và bí trước câu mới. Vẫn là bias và variance.
- [ ] Cả hai cùng tăng, vì đoán theo 5 từ khó hơn :: Train chắc chắn giảm.
:::

# 4. Đếm rồi viết tiếp
> Sinh chữ: nhìn từ cuối, rút từ tiếp theo theo bảng đếm.

:::thuat khoa=ngram
## Bigram
goi: hoc(chu, dai)
nhap: chu = "con mèo ngủ con chó ngủ con mèo ăn cá" :: Văn bản để học
nhap: dai = 6 :: Số từ muốn sinh
mau: Chỉ có một đường đi | chu="ta về ta tắm ao ta"
mau: Đồng dao | chu="con kiến mà leo cành đa leo phải cành cộc leo ra leo vào" | dai=10
kiem: isinstance(chu, str) and 2 <= len(chu.split()) <= 24 and 1 <= dai <= 14 :: 2 tới 24 từ, sinh tối đa 14 từ.
ve: hang tu | sang=[i, i + 1] if i is not None else [] | ten=Văn bản
ve: tu {a: " ".join(f"{b}:{n}" for b, n in d.items()) for a, d in bang.items()} | sang=[nay] if nay else [] | ten=Bảng đếm, sau từ này là từ gì
ve: hang ra | sang=[len(ra) - 1] if ra else [] | ten=Câu tự sinh
---
import random
#%%
def hoc(chu, dai):
    tu, bang, i, nay, ra, r = chu.split(), {}, None, None, [], random.Random(2)
    for i in range(len(tu) - 1):  #= Học: đi qua từng cặp từ liền nhau
        nay, sau = tu[i], tu[i + 1]
        bang.setdefault(nay, {})
        bang[nay][sau] = bang[nay].get(sau, 0) + 1  #= Đếm thêm một lần cho cặp này  #: Sau "{nay}" là "{sau}", đã gặp {bang[nay][sau]} lần.
    i, nay = None, tu[0]
    ra = [nay]
    while len(ra) < dai:  #= Sinh: lặp cho tới khi đủ số từ
        if nay not in bang:  #= Từ này chưa từng có gì theo sau thì dừng  #: || "{nay}" chỉ đứng cuối văn bản, không biết viết gì tiếp. || Các lựa chọn sau "{nay}": {", ".join(f"{b} {n}/{sum(bang[nay].values())}" for b, n in bang[nay].items()) if nay in bang else ""}.
            break
        nay = r.choices(list(bang[nay]), list(bang[nay].values()))[0]
        ra.append(nay)  #= Rút ngẫu nhiên theo tỉ lệ đếm, rồi đi tiếp từ đó  #: Rút được "{nay}".
    return " ".join(ra)  #: Câu sinh ra: {" ".join(ra)}. Từng cặp đều có thật, cả câu thì có thể vô nghĩa.
:::

# 5. Tự code: n-gram có làm trơn
> Học, tính loss, sinh chữ. Đủ ba việc của một mô hình ngôn ngữ.

:::code ngram
:::

# 6. Trong AI: n càng lớn càng thuộc lòng
> Train trên tên người, so loss khi tăng n.

:::chay so_n.py
import random
from collections import Counter, defaultdict
from math import exp, log
ten = """an anh bao binh cam chau chi cuong dai dan dao dat diep dinh dong duc dung duong giang ha hai han hanh
hao hien hiep hieu hoa hoai hoang hong hung huong huy huyen khai khang khanh khoa khoi kien lam lan linh loan loc
long ly mai manh minh my nam nga ngan nghia ngoc nguyen nhan nhat nhi nhung oanh phat phong phu phuc phuong quan
quang quyen quynh son tai tam tan thai thanh thao thi thien thinh thoa thu thuy tien tin toan tra trang tri trinh
trong truc trung tu tuan tung tuyen tuyet uyen van viet vinh vu xuan yen""".split()
random.Random(1).shuffle(ten)
train, val = ten[:80], ten[80:]
V = len(set("".join(ten))) + 1  #: Số chữ cái, cộng một dấu chấm đánh dấu đầu và cuối tên.
def cap(tap, n):  #: Sinh ra từng cặp (ngữ cảnh, chữ tiếp theo).
    for s in tap:
        s = "." * (n - 1) + s + "."  #: Thêm dấu chấm ở đầu để chữ đầu tiên cũng có ngữ cảnh.
        for i in range(n - 1, len(s)):
            yield s[i - n + 1:i], s[i]
def loss(n, tap, dem, k=0.02):
    ds = []
    for canh, chu in cap(tap, n):
        d = dem[canh]
        p = (d[chu] + k) / (sum(d.values()) + k * V)  #: Xác suất có cộng thêm `k`, nên không bao giờ bằng 0.
        ds.append(-log(p))
    return sum(ds) / len(ds)
print(f"đoán bừa: loss {log(V):.2f}, perplexity {V}")
for n in (1, 2, 3, 4, 6):
    dem = defaultdict(Counter)  #: Mỗi ngữ cảnh một bảng đếm.
    for canh, chu in cap(train, n):
        dem[canh][chu] += 1
    a, b = loss(n, train, dem), loss(n, val, dem)
    print(f"n = {n}: train {a:.2f}, val {b:.2f}, perplexity val {exp(b):.1f}")  #: Train giảm mãi, val giảm rồi tăng lại. Lại là overfitting.
:::

# 7. Lỗi hay gặp
> Lỗi thứ nhất làm mọi LLM tự viết đều hỏng nếu quên.

:::hoi loi-1
Nhân xác suất của một câu dài. In ra gì?
```
p = 1.0
for _ in range(400):
    p *= 0.1
print(p)
```
- [ ] 1e-400 :: Số đó quá nhỏ, float không chứa nổi.
- [x] 0.0 :: Tràn dưới. Luôn cộng log xác suất thay vì nhân xác suất.
- [ ] inf :: Nhỏ dần thì không ra vô cùng.
:::

:::hoi loi-2 tay
Hai model dùng tokenizer khác nhau. Model A perplexity 12, model B perplexity 20. A tốt hơn?
- [ ] Đúng, perplexity càng thấp càng tốt, không cần biết gì thêm :: Chỉ khi đo trên cùng một đơn vị.
- [x] Chưa biết: token của B dài hơn thì mỗi lần đoán khó hơn :: Phải đổi về cùng đơn vị, ví dụ số bit trên mỗi **byte**.
- [ ] B tốt hơn :: Cũng chưa kết luận được.
:::

# 8. Bài tập
> Bài giữa đổi loss thành con số so được giữa mọi model.

:::baitap perplexity bit-tren-byte lui-ve
:::

# 9. Kiểm tra
> Nhớ bàn phím đoán chữ.

:::giaithich giai-thich
Mô hình ngôn ngữ là gì? N-gram làm việc đó thế nào và vướng ở đâu?
- Nó cho xác suất của từ tiếp theo khi biết các từ trước.
- N-gram chỉ nhìn vài từ gần nhất và dùng tỉ lệ đếm được trong dữ liệu.
- Tăng n thì số cụm phải nhớ tăng theo hàm mũ, đa số chưa gặp bao giờ.
- Nó không biết hai từ giống nghĩa nên không suy ra được từ câu tương tự.
:::

:::hoi kt-1 tay
Bảng có 100 token, model chưa học gì, đoán đều. Loss và perplexity?
- [x] 4,6 và 100 :: ln 100 ≈ 4,6. Dùng nó để kiểm tra loss lúc đầu khi train LLM.
- [ ] 0 và 1 :: Đó là model đoán đúng tuyệt đối.
- [ ] 100 và 4,6 :: Ngược lại.
:::
