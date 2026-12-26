---
title: Greedy
phase: 3
order: 25
summary: Mỗi bước chọn cái tốt nhất trước mắt, không bao giờ xét lại. Rất nhanh, nhưng phải chứng minh được là đúng.
pattern: chọn tốt nhất tại chỗ, lập luận đổi chỗ
needs: [sap-xep-co-ban, backtracking]
mainTask: nhay-toi-cuoi
lab:
  id: greedy
  title: Greedy
  text: Tham lam trả tiền thừa đúng với tiền Việt Nam, và sai với một bộ tiền khác.
videos:
  - "Yan0cv2cLy8 | Jump Game - Greedy - Leetcode 55 | NeetCode | Xem sau khi nộp bài chính | So ba cách: thử hết, dynamic programming, rồi greedy. | Vì sao dời đích về gần hơn lại đúng?"
books:
  - "Grokking Algorithms, bản 2 | Aditya Bhargava | Chương 10, Greedy algorithms | Có ví dụ tham lam sai và khi nào chấp nhận đáp án gần đúng. | https://www.manning.com/books/grokking-algorithms-second-edition"
sources:
  - "Text generation strategies | https://huggingface.co/docs/transformers/generation_strategies | Greedy search là cách sinh chữ mặc định, luôn lấy token có xác suất cao nhất"
---

# 1. Trả tiền thừa
> Thối lại 80 nghìn bằng ít tờ nhất. Có tờ 50, 20, 10.

:::hoi doan-1 tay
Người bán hàng làm thế nào?
- [ ] Liệt kê mọi cách rồi chọn cách ít tờ nhất :: Đúng, nhưng không ai làm vậy.
- [x] Đưa tờ lớn nhất còn vừa, rồi lặp lại: 50, 20, 10 :: Đó là tham lam. Với tiền Việt Nam nó luôn đúng.
- [ ] Đưa toàn tờ 10 :: Đủ tiền nhưng 8 tờ.
:::

:::hoi doan-2 tay
Vẫn cách đó, nhưng ở một nước có các đồng 1, 3, 4. Thối 6 thì sao?
- [ ] 2 đồng, tối ưu :: 2 đồng đúng là tối ưu, là 3 + 3. Nhưng tham lam không tìm ra nó.
- [x] 3 đồng, chưa tối ưu :: Nó lấy 4 trước, rồi 1, rồi 1. Tham lam không bao giờ quay lại xét xem bỏ số 4 có tốt hơn không.
- [ ] Không thối được :: Có đồng 1 thì luôn thối được.
:::

# 2. Không bao giờ hối hận
> Backtracking thử rồi quay lại. Greedy chọn rồi đi luôn.

Nhờ không quay lại, greedy rất nhanh, thường là O(n log n) vì phải xếp trước. Đổi lại, nó chỉ đúng khi **lựa chọn tốt nhất trước mắt luôn nằm trong một đáp án tốt nhất**.

Điều đó phải được chứng minh. "Thử vài ví dụ thấy đúng" không đủ: bộ tiền 1, 3, 4 cho đáp án đúng với 1, 2, 3, 4, 5 và chỉ sai từ 6.

# 3. Chứng minh bằng cách đổi chỗ
> Lấy một đáp án tối ưu bất kỳ, sửa nó thành đáp án của tham lam mà không làm nó tệ đi.

Ví dụ: phòng họp chỉ một phòng, chọn nhiều cuộc họp nhất. Tham lam: luôn chọn cuộc **kết thúc sớm nhất**.

Giả sử có đáp án tối ưu mà cuộc đầu tiên là X, không phải cuộc kết thúc sớm nhất S. Thay X bằng S. S kết thúc không muộn hơn X nên không đụng vào cuộc nào phía sau. Số cuộc họp vẫn vậy. Vậy có một đáp án tối ưu bắt đầu bằng S, và lập luận lặp lại cho phần còn lại.

:::hoi vi-sao tay
Cũng bài đó, nếu chọn cuộc họp **ngắn nhất** trước thì sao?
- [ ] Cũng đúng, họp ngắn thì xếp được nhiều :: Nghe hợp lý, nhưng thử ba cuộc: 1–5, 4–7, 6–10.
- [x] Có thể sai :: Cuộc 4–7 ngắn nhất, chọn nó thì đụng cả hai cuộc kia, chỉ được 1. Đúng ra là 2. Nhiều quy tắc tham lam nghe có lý mà sai.
- [ ] Đúng nếu các cuộc họp dài bằng nhau :: Khi đó "ngắn nhất" không chọn được gì.
:::

## Cách nghĩ khi gặp một bài lạ

1. Nghĩ ra một quy tắc chọn đơn giản: lớn nhất trước, kết thúc sớm nhất trước, rẻ nhất trước.
2. **Cố tìm ví dụ làm nó sai**, với dữ liệu thật nhỏ. Dành năm phút cho việc này.
3. Tìm được thì quy tắc đó hỏng. Thử quy tắc khác, hoặc chuyển sang quy hoạch động.
4. Không tìm được thì thử chứng minh bằng cách đổi chỗ.

Bước 2 làm bằng máy còn nhanh hơn: viết một bản chậm nhưng chắc chắn đúng, rồi cho hai bản đấu nhau trên dữ liệu ngẫu nhiên.

:::chay tim_phan_vi_du.py
from functools import cache
def tham_lam(dong, tien):  #: Quy tắc: luôn lấy đồng to nhất còn vừa.
    so = 0
    for d in sorted(dong, reverse=True):
        so += tien // d
        tien %= d
    return so
def dung(dong, tien):  #: Bản chậm: thử mọi khả năng cho đồng cuối cùng, nên chắc chắn đúng.
    @cache
    def f(t):
        return 0 if t == 0 else 1 + min(f(t - d) for d in dong if d <= t)
    return f(tien)
for dong in ((1, 2, 5, 10), (1, 3, 4), (1, 5, 6, 9)):
    sai = [t for t in range(1, 60) if tham_lam(dong, t) != dung(dong, t)]  #: Tìm mọi số tiền mà hai bản cãi nhau.
    print(dong, "tham lam sai ở:", sai[:5] or "không chỗ nào")
:::

# 4. Đúng ở đây, sai ở kia
> Cùng một đoạn code, chỉ đổi bộ tiền.

:::thuat
## Trả tiền thừa
goi: thoi(tien, to)
nhap: tien = 80 :: Số tiền cần thối
nhap: to = [50, 20, 10] :: Các mệnh giá, từ lớn tới nhỏ
mau: Tham lam sai | tien=6 | to=[4, 3, 1]
mau: Tham lam bị kẹt | tien=6 | to=[4, 3]
kiem: 1 <= len(to) <= 6 and min(to) > 0 and to == sorted(to, reverse=True) and tien <= 200 :: Mệnh giá dương, xếp giảm dần, số tiền không quá 200.
ve: day to | sang=i | bo=range(i) | ten=Các mệnh giá
ve: hang dua | ten=Đã đưa
bien: con
---
def thoi(tien, to):
    con, dua, i = tien, [], 0  #: Cần thối {tien}.
    for i, t in enumerate(to):
        while con >= t:  #: Tờ {t}, còn thiếu {con}. || Vừa. || Quá lớn, xuống tờ nhỏ hơn.
            dua.append(t)
            con -= t  #: Đưa tờ {t}. Còn thiếu {con}.
    return dua if con == 0 else None  #: Kết thúc với {len(dua)} tờ: {dua}. {"Đủ tiền." if con == 0 else "Còn thiếu " + str(con) + ", tham lam bị kẹt."}
## Nhảy tới cuối
goi: toi(ds)
nhap: ds = [2, 3, 1, 1, 4] :: Mỗi ô ghi số bước nhảy xa nhất
mau: Bị kẹt | ds=[3, 2, 1, 0, 4]
mau: Một ô | ds=[0]
mau: Nhảy một phát | ds=[9, 0, 0, 0]
kiem: 1 <= len(ds) <= 14 and min(ds) >= 0 :: Từ 1 tới 14 số không âm.
ve: day ds | tro=i,xa | sang=i | vung=0,min(xa,len(ds)-1) | ten=Phần sáng là các ô tới được
bien: i, xa
do: ds = [1] * n | 1,2,4,8,16,32,64
---
def toi(ds):
    i = xa = 0  #: Đứng ở ô 0, xa nhất tới được là ô 0.
    for i, x in enumerate(ds):
        if i > xa:  #+ ô đã xem  #: Ô {i}, xa nhất tới được là ô {xa}. || Không tới được ô này. || Tới được.
            return False  #: Kẹt lại. Không thể tới cuối.
        xa = max(xa, i + x)  #? Từ ô {i} nhảy được {x}. Xa nhất giờ là ô mấy? | Ô {max(xa, i + x)} | Ô {max(xa, i + x) + 1} | Ô {i if i != max(xa, i + x) else i + 2}  #: Từ ô {i} nhảy được tới ô {i + x}. Xa nhất giờ là ô {xa}.
    return True  #: Xem hết các ô mà không kẹt, vậy tới được cuối.
:::

Bài nhảy ô không cần biết đi đường nào. Chỉ cần một con số: **xa nhất tới được**. Một ô tới được thì mọi ô trước nó cũng tới được, nên một con số là đủ.

# 5. Tự code: nhảy tới cuối
> Cách backtracking thử mọi bước nhảy sẽ quá 5 giây.

:::code nhay-toi-cuoi
:::

# 6. Trong AI: LLM chọn từng token
> Temperature bằng 0 nghĩa là tham lam.

:::chay giai_ma.py
# Xác suất của token tiếp theo, tùy token trước đó
p = {  #: Một "model ngôn ngữ" tí hon: biết từ trước thì biết xác suất của từ sau.
    "<đầu>": {"Tôi": 0.6, "Trời": 0.4},
    "Tôi": {"đi": 0.4, "ăn": 0.35, "ngủ": 0.25},
    "Trời": {"mưa": 0.9, "nắng": 0.1},
}

def tham_lam():  #: Luôn chọn từ có xác suất cao nhất ngay lúc này.
    cau, xs = "<đầu>", 1.0
    ra = []
    while cau in p:  #: Còn biết từ tiếp theo thì còn đi.
        cau, q = max(p[cau].items(), key=lambda kv: kv[1])  #: `items()` là các cặp (từ, xác suất). `key` bảo `max` so bằng phần tử thứ hai.
        xs *= q  #: Xác suất cả câu là tích các bước.
        ra.append(cau)
    return ra, xs

tot = max((([a, b], p["<đầu>"][a] * p[a][b]) for a in p["<đầu>"] for b in p[a]), key=lambda x: x[1])  #: Thử **mọi** câu hai từ, tính tích, lấy câu cao nhất. Chỉ làm được vì ví dụ này bé xíu.
print("Tham lam :", *tham_lam())  #: 0.6 × 0.4 = 0.24.
print("Tốt nhất :", *tot)  #: 0.4 × 0.9 = 0.36. Bước đầu thiệt mà cả câu lại hơn.
:::

Chọn "Tôi" trước mắt có lợi hơn, nhưng cả câu "Trời mưa" lại có xác suất cao hơn. Greedy decoding không đảm bảo câu tốt nhất. Người ta vẫn dùng vì nó nhanh, và với LLM thì câu có xác suất cao nhất cũng chưa chắc là câu hay nhất.

# 7. Lỗi hay gặp
> Quy tắc nghe có lý không phải là chứng minh.

:::hoi loi-1
Ba lô chứa được 50 kg. Tham lam theo giá trị trên mỗi kg. In ra tổng giá trị là bao nhiêu?
```
do = [(10, 60), (20, 100), (30, 120)]     # (kg, giá trị)
con, tong = 50, 0
for kg, gia in sorted(do, key=lambda d: -d[1] / d[0]):
    if kg <= con:
        con -= kg
        tong += gia
print(tong)
```
- [x] 160 :: Lấy món 10 kg và 20 kg, còn 20 kg trống. Tốt nhất là 220, lấy món 20 và 30 kg. Bài ba lô không được cắt nhỏ đồ thì tham lam sai, phải dùng dynamic programming.
- [ ] 220 :: Đó là đáp án tốt nhất, nhưng món 10 kg có giá mỗi kg cao nhất nên bị lấy trước.
- [ ] 280 :: Cả ba món nặng 60 kg.
:::

:::hoi loi-2 tay
Bạn nghĩ ra một quy tắc tham lam và nó qua 5 ví dụ. Bước tiếp theo nên là gì?
- [ ] Viết code cho gọn rồi nộp, vì 5 ví dụ khác nhau đều đúng thì khó mà còn trường hợp nào sai nữa :: Bộ tiền 1, 3, 4 cũng qua 5 ví dụ đầu.
- [x] Viết một bản thử hết chậm mà chắc, so hai bản trên hàng trăm dữ liệu nhỏ ngẫu nhiên :: Tìm phản ví dụ bằng máy nhanh hơn nghĩ. Các bài tập trên web này cũng chấm bằng cách đó. Sau đó mới cố chứng minh.
- [ ] Hỏi LLM xem có đúng không :: Nó cũng có thể tự tin mà sai. Phản ví dụ thì không cãi được.
:::

# 8. Bài tập
> Viết ra vì sao lựa chọn của bạn không bao giờ phải hối hận.

:::baitap chia-keo so-buoc-nhay tram-xang
:::

# 9. Kiểm tra
> Nêu được một ví dụ đúng và một ví dụ sai.

:::giaithich giai-thich
Khi nào dùng được greedy, và làm sao tin là nó đúng?
- Khi lựa chọn tốt nhất trước mắt luôn nằm trong ít nhất một đáp án tốt nhất.
- Chứng minh bằng cách đổi chỗ: thay lựa chọn của một đáp án tối ưu bằng lựa chọn tham lam mà đáp án không tệ đi.
- Không chứng minh được thì so với bản thử hết trên nhiều dữ liệu nhỏ để tìm phản ví dụ.
- Nếu sai, thường phải chuyển sang dynamic programming.
:::

:::hoi kt-1 tay
Greedy khác backtracking ở điểm nào?
- [x] Không bao giờ quay lại xét lựa chọn đã bỏ :: Nhờ vậy nhanh hơn nhiều, nhưng không đảm bảo đúng nếu chưa chứng minh.
- [ ] Luôn cho kết quả tốt hơn :: Backtracking thử hết nên không bao giờ thua.
- [ ] Chỉ dùng được cho dãy số :: Dijkstra và Kruskal đều là greedy trên đồ thị.
:::
