---
title: Văn bản thành con số
phase: 7
order: 1
summary: Máy không đọc được chữ. Từ Unicode tiếng Việt tới TF-IDF, và một lỗi dấu mà mắt thường không thấy.
pattern: chuẩn hóa trước, đếm sau
needs: [nhi-phan, naive-bayes]
mainTask: chuan-hoa-van-ban
lab:
  id: xu-ly-van-ban
  title: TF-IDF từng bước
  text: Từ nào hiếm mà xuất hiện nhiều trong một câu thì được điểm cao.
sources:
  - "Unicode Normalization Forms | https://unicode.org/reports/tr15/ | NFC và NFD, tài liệu gốc"
  - "Speech and Language Processing | https://web.stanford.edu/~jurafsky/slp3/ | Sách giáo khoa NLP miễn phí của Jurafsky và Martin"
---

# 1. Hai chữ giống hệt nhau
> Người dùng gõ "Hoà". Dữ liệu có "Hoà". Tìm không ra.

:::hoi doan-1
In ra gì?
```
a, b = "tiến", "tie\u0302\u0301n"
print(a == b, len(a), len(b))
```
- [ ] True 4 4 :: Trên màn hình thì giống hệt, trong bộ nhớ thì khác.
- [x] False 4 6 :: Chữ ế có hai cách viết: một mã duy nhất, hoặc chữ e kèm hai dấu rời. Gõ trên máy Mac, copy từ PDF hay gặp cách thứ hai.
- [ ] False 4 4 :: Dấu rời là ký tự riêng nên độ dài khác nhau.
:::

:::hoi nhac-1 tay
Nhắc bài Nhị phân. Chữ "ế" trong UTF-8 chiếm mấy byte?
- [ ] 1 :: Chỉ chữ cái tiếng Anh mới 1 byte.
- [x] 3 :: Nên câu tiếng Việt tính bằng byte dài gần gấp rưỡi. Điều này làm tiếng Việt tốn token hơn tiếng Anh ở nhiều LLM.
- [ ] 6 :: Đó là khi viết bằng dấu rời: 1 + 2 + 2 byte thì là 5.
:::

# 2. Phân loại thư ở bưu điện
> Trước khi phân loại phải viết lại địa chỉ cho cùng một kiểu.

"TP.HCM", "Tp HCM", "thành phố Hồ Chí Minh": một nơi, ba cách viết. Người phân loại phải biết chúng là một.

Mọi hệ thống xử lý chữ đều qua ba bước: **chuẩn hóa** (về cùng một kiểu), **tách** (thành từng mảnh), **đổi thành số**. Sai ở bước đầu thì model giỏi mấy cũng vô ích.

# 3. Ba cách biến chữ thành số
> Mỗi cách sửa một khuyết điểm của cách trước.

## Tính tay một lần

Ba câu: "mèo ăn cá", "chó ăn thịt", "mèo ngủ". Từ điển có 6 từ: ăn, cá, chó, mèo, ngủ, thịt.

**Túi từ** của câu 1: ăn 1, cá 1, mèo 1, còn lại 0, tức là vector $(1, 1, 0, 1, 0, 0)$. "Cá ăn mèo" cũng ra đúng vector này. Thứ tự đã mất.

**IDF** của từng từ trong 3 câu:
- "ăn" có trong 2 câu: $\ln(3/2) = 0{,}41$
- "mèo" có trong 2 câu: 0,41
- "cá" có trong 1 câu: $\ln(3/1) = 1{,}10$

Vậy trong câu 1, "cá" nặng gần gấp ba "ăn". Đúng với trực giác: gặp chữ "cá" thì biết ngay đang nói câu nào, gặp chữ "ăn" thì chưa biết.

**Cosine** so hai vector theo **hướng**, không theo độ dài. Nhờ vậy một bài viết dài không tự động giống mọi thứ chỉ vì nó có nhiều chữ.


**1. Túi từ** (bag of words): đếm mỗi từ xuất hiện mấy lần. Mất thứ tự, và những từ như "là", "của" chiếm hết điểm.

**2. TF-IDF**: nhân số lần xuất hiện với độ hiếm.

$$
\text{điểm}(t, d) = \text{tf}(t, d) \cdot \log \frac{N}{\text{df}(t)}
$$

$N$ là số văn bản, $\text{df}$ là số văn bản có từ đó. Từ có mặt ở mọi nơi thì $\log 1 = 0$. Không cần train gì mà tìm kiếm khá tốt, tới nay vẫn là baseline phải vượt qua.

**3. Embedding**: mỗi từ một vector học được. "Xe hơi" và "ô tô" gần nhau, còn TF-IDF coi chúng không liên quan. Vài bài nữa sẽ tới.

**Tiếng Việt có gì khác?** Khoảng trắng ngăn **âm tiết**, không ngăn từ. "Học sinh học sinh học" có ba từ hay sáu? Tách từ tiếng Việt từng là một bài toán riêng. LLM ngày nay bỏ qua chuyện đó, dùng BPE ở bài sau.

:::hoi vi-sao tay
Có nên luôn bỏ dấu và viết thường hết cho gọn?
- [ ] Có, càng gọn thì bảng từ càng nhỏ, model càng dễ học, và tiếng Việt không dấu thì người đọc vẫn hiểu :: "Bán" và "bạn" thành một.
- [x] Tùy việc: tìm kiếm thì nên giữ thêm một bản không dấu, còn để hiểu nghĩa thì không :: "bo" có thể là bò, bơ, bỏ, bộ, bố. LLM thì giữ nguyên mọi thứ, kể cả chữ hoa và khoảng trắng.
- [ ] Không bao giờ :: Người dùng hay gõ tìm kiếm không dấu.
:::

# 4. Chấm điểm từng từ
> Bốn câu ngắn. Từ nào đặc trưng cho câu nào?

:::thuat
## TF-IDF
goi: tfidf(van_ban)
nhap: van_ban = ["mèo ăn cá", "chó ăn xương", "mèo con ngủ", "chó đuổi mèo"] :: Các câu
mau: Từ có mặt ở mọi câu | van_ban=["học toán vui", "học văn vui", "học sử buồn"]
mau: Câu dài, câu ngắn | van_ban=["cá cá cá bơi", "cá"]
kiem: 1 <= len(van_ban) <= 5 and all(isinstance(v, str) and 0 < len(v.split()) <= 6 for v in van_ban) :: 1 tới 5 câu, mỗi câu tới 6 từ.
ve: hang van_ban | sang=[d] if d is not None else [] | ten=Các văn bản
ve: tu df | sang=[t] if t else [] | ten=df, số câu có từ đó
ve: bang [[f"{x:.2f}" if x is not None else "" for x in h] for h in diem] | hang=[f"câu {k}" for k in range(len(diem))] | cot=tu | o=(d, tu.index(t)) if d is not None and t in tu and diem else None | ten=Điểm TF-IDF
---
from math import log
#%%
def tfidf(van_ban):
    df, tu, diem, d, t = {}, [], [], None, None
    for d, cau in enumerate(van_ban):  #= Lượt 1: đếm mỗi từ có mặt ở mấy câu
        for t in sorted(set(cau.split())):
            df[t] = df.get(t, 0) + 1  #= Mỗi câu chỉ tính một lần  #: Câu {d} có "{t}". Đã có mặt ở {df[t]} câu.
    tu, d, t = sorted(df), None, None
    diem = [[None] * len(tu) for _ in van_ban]
    for d, cau in enumerate(van_ban):  #= Lượt 2: chấm điểm từng từ trong từng câu
        for t in sorted(set(cau.split())):
            tf = cau.split().count(t)
            diem[d][tu.index(t)] = round(tf * log(len(van_ban) / df[t]), 2)  #= Số lần xuất hiện nhân với độ hiếm  #: "{t}" có {tf} lần trong câu {d}, có ở {df[t]}/{len(van_ban)} câu. Điểm {tf} · log({len(van_ban)}/{df[t]}) = {diem[d][tu.index(t)]}.{" Ở đâu cũng có nên không nói lên điều gì." if df[t] == len(van_ban) else ""}
    d = t = None
    return diem  #: Mỗi câu giờ là một vector {len(tu)} số. So hai câu bằng cosine là có ngay một máy tìm kiếm.
:::

# 5. Tự code: chuẩn hóa tiếng Việt
> Hàm này dùng được ngay cho dự án thật.

:::code chuan-hoa-van-ban
:::

# 6. Trong AI: máy tìm kiếm 15 dòng
> Chỉ TF-IDF và cosine, và chỗ nó chịu thua.

:::chay tim_kiem_tfidf.py
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
kho = [
    "Cách nấu phở bò tại nhà",
    "Lịch thi đấu bóng đá cuối tuần",
    "Sửa xe máy không nổ được máy",
    "Giá vàng hôm nay tăng mạnh",
    "Bí quyết nấu nước dùng trong và ngọt",
    "Đội tuyển thắng trận mở màn",
]
v = TfidfVectorizer(token_pattern=r"(?u)\w+")  #: Mẫu mặc định bỏ từ một ký tự. Mẫu này giữ hết.
K = v.fit_transform(kho)  #: `fit` học từ điển và độ hiếm, `transform` đổi 6 câu thành 6 hàng, đã chuẩn hóa về độ dài 1.
for hoi in ["nấu phở", "xe máy hỏng", "môn thể thao vua"]:
    q = v.transform([hoi])  #: Câu hỏi dùng **đúng** từ điển và độ hiếm đã học. Từ lạ bị bỏ qua.
    d = (K @ q.T).toarray().ravel()  #: Dot product với mọi câu trong kho. Các vector dài 1 nên đây chính là cosine.
    i = d.argmax()
    ket_qua = kho[i] if d[i] > 0 else "KHÔNG THẤY GÌ"
    print(f"{hoi!r:22} → {ket_qua} ({d[i]:.2f})")  #: Câu thứ ba không trùng chữ nào nên được 0 với mọi câu.
:::

Câu cuối thua: "môn thể thao vua" là bóng đá, nhưng không có từ nào trùng. Muốn hiểu **nghĩa** thì cần embedding.

# 7. Lỗi hay gặp
> Cả hai đều âm thầm.

:::hoi loi-1
Tách từ bằng `split()`. In ra gì?
```
cau = "Phở ngon, giá rẻ."
print("ngon" in cau.split())
```
- [ ] True :: Nhìn kỹ dấu phẩy.
- [x] False :: `split()` ra `"ngon,"` dính cả dấu phẩy. Dùng `re.findall(r"\w+", cau)`.
- [ ] Báo lỗi :: Chạy bình thường.
:::

:::hoi loi-2 tay
Tính IDF trên toàn bộ dữ liệu rồi mới chia train và test. Vấn đề?
- [x] Rò rỉ: thông tin về tập test đã lọt vào con số IDF :: Chỉ `fit` trên train, rồi `transform` cho test. Cùng một lỗi với chuẩn hóa ở Phase 5.
- [ ] Không sao, vì IDF chỉ đếm từ chứ không nhìn vào nhãn của mẫu nào :: Vẫn là rò rỉ, dù nhẹ hơn.
- [ ] Chạy chậm hơn :: Tốc độ không phải vấn đề.
:::

# 8. Bài tập
> Bài cuối là BM25, thứ các công cụ tìm kiếm thật vẫn dùng.

:::baitap tui-tu bo-dau-de-tim tv-tim-tfidf bm25
:::

# 9. Kiểm tra
> Nhớ người phân loại thư.

:::giaithich giai-thich
TF-IDF chấm điểm một từ trong một văn bản thế nào? Nó không làm được gì?
- Điểm cao khi từ xuất hiện nhiều trong văn bản đó.
- Nhân với độ hiếm: từ có ở mọi văn bản thì điểm bằng 0.
- Mỗi văn bản thành một vector, so nhau bằng cosine.
- Nó chỉ so mặt chữ, không biết hai từ khác nhau có thể cùng nghĩa, và không biết thứ tự.
:::

:::hoi kt-1 tay
1 000 văn bản. Từ A có ở 10 văn bản, từ B có ở 1 000. IDF (log cơ số 10) của A và B?
- [x] 2 và 0 :: log(100) = 2, log(1) = 0.
- [ ] 100 và 1 :: Chưa lấy log.
- [ ] 10 và 1 000 :: Đó là df.
:::
