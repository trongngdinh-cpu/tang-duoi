---
title: Hơn 2% có phải là hơn thật
phase: 11
order: 5
summary: Prompt mới 84%, prompt cũ 82%. Trên 100 câu thì đó là may rủi. Khoảng tin cậy, so theo cặp và cỡ mẫu cần thiết.
pattern: luôn kèm khoảng sai số, luôn so theo cặp
needs: [llm-giam-khao, kiem-dinh]
mainTask: khoang-wilson
lab:
  id: thong-ke-danh-gia
  title: So theo cặp
  text: Chỉ những câu mà hai hệ thống trả lời khác nhau mới nói lên điều gì.
videos:
  - "Xz0x-8-cgaQ | Bootstrapping Main Ideas!!! | StatQuest with Josh Starmer | Cả video | Bốc lại mẫu của chính mình để biết con số dao động bao nhiêu. | Vì sao phải bốc có hoàn lại?"
sources:
  - "Adding Error Bars to Evals, Anthropic | https://arxiv.org/abs/2411.00640 | Sai số chuẩn, so theo cặp, cỡ mẫu cho đánh giá LLM"
  - "Binomial proportion confidence interval | https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval | Khoảng Wilson"
---

# 1. Hai đồng xu
> Tung đồng xu A 100 lần: 52 ngửa. Đồng B: 48 ngửa. A "ngửa giỏi hơn"?

:::hoi doan-1 tay
Prompt cũ đúng 82/100, prompt mới đúng 84/100. Có nên đổi sang prompt mới vì nó tốt hơn?
- [ ] Có, 84 lớn hơn 82 thì rõ ràng là prompt mới tốt hơn :: Chạy lại lần nữa có thể thành 81 và 83, hoặc ngược lại.
- [x] Chưa biết: chênh 2 câu hoàn toàn có thể do may :: Với 100 câu, mỗi con số có sai số cỡ 7 tới 8 điểm phần trăm.
- [ ] Không, vì 84 dưới 90 :: 90 là ngưỡng nào vậy?
:::

:::hoi nhac-1 tay
Nhắc bài Kiểm định. p-value = 0,03 nghĩa là gì?
- [x] Nếu thật ra không có khác biệt, thì chỉ 3% khả năng thấy chênh lớn cỡ này :: Nhỏ thì khó tin là do may.
- [ ] Có 97% khả năng bản mới thật sự tốt hơn bản cũ, chỉ còn 3% khả năng là do may :: Hiểu sai hay gặp nhất.
- [ ] Bản mới hơn 3% :: Đó là độ lớn chênh lệch, chuyện khác.
:::

# 2. Cái cân nhà bếp
> Cân chỉ 82 g, sai số 8 g. Muốn phân biệt 82 g với 84 g thì phải đổi cân.

Điểm trên bộ đánh giá là **ước lượng** cho điểm trên mọi câu hỏi có thể có. Mẫu càng nhỏ, sai số càng to. Báo cáo một con số không kèm sai số thì người đọc sẽ tự tưởng tượng sai số bằng 0.

# 3. Ba công thức đủ dùng
> Không cần học thuộc. Cần nhớ khi nào dùng cái nào.

## Tính tay: 82% trên 100 câu nghĩa là gì

Sai số chuẩn: $\sqrt{0{,}82 \times 0{,}18 / 100} = 0{,}038$. Khoảng 95% rộng chừng $\pm 2 \times 3{,}8 = \pm 7{,}7$ điểm. Điểm thật có thể nằm đâu đó từ **74% tới 90%**.

Prompt mới được 84%. Khoảng của nó là 76% tới 91%. Hai khoảng gần như trùng nhau, nên con số "hơn 2 điểm" chưa nói lên gì.

## Vì sao so theo cặp lại mạnh hơn

100 câu, cùng cho hai prompt làm:

| | Mới đúng | Mới sai |
|---|---|---|
| **Cũ đúng** | 78 | 4 |
| **Cũ sai** | 16 | 2 |

Cũ được 82, mới được 94. Chỉ cần nhìn 20 câu mà hai bên khác nhau: 16 so với 4. Nếu ngang nhau thì phải như tung 20 đồng xu, và ra lệch cỡ 16-4 trở lên chỉ có khoảng 1% khả năng. 80 câu còn lại không cho biết ai hơn ai, nên bỏ đi là đúng.


**1. Khoảng tin cậy cho một tỉ lệ (Wilson).** Đúng $k$ trên $n$ câu, $\hat p = k/n$, $z = 1{,}96$:

$$
\frac{\hat p + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}}
$$

Công thức quen hơn $\hat p \pm z\sqrt{\hat p(1-\hat p)/n}$ hỏng khi điểm gần 0% hoặc 100%: đúng 20/20 thì nó cho khoảng [100%, 100%], tức là chắc chắn tuyệt đối sau 20 câu.

**2. So theo cặp (McNemar).** Hai hệ thống làm **cùng một bộ câu hỏi**. Bỏ những câu cả hai cùng đúng hoặc cùng sai. Còn lại $b$ câu chỉ cũ đúng, $c$ câu chỉ mới đúng. Nếu hai bên ngang nhau thì $b$ và $c$ như tung đồng xu. Tính xác suất lệch tới mức này.

So theo cặp **mạnh hơn hẳn** so hai con số tách rời, vì độ khó của câu hỏi đã được khử.

**3. Cần bao nhiêu câu.** Muốn phát hiện chênh từ $p_1$ lên $p_2$:

$$
n \approx \frac{(1{,}96 + 0{,}84)^2 \, [p_1(1-p_1) + p_2(1-p_2)]}{(p_1 - p_2)^2}
$$

Từ 80% lên 85%: khoảng 900 câu mỗi bên. Từ 80% lên 90%: khoảng 200. **Chênh nhỏ một nửa thì cần gấp bốn lần số câu.**

**Câu hỏi đi theo cụm.** 10 câu hỏi về cùng một tài liệu thì không phải 10 mẫu độc lập. Tính theo cụm, không thì sai số bị báo nhỏ hơn thật.

:::hoi vi-sao tay
Chạy 20 prompt khác nhau trên cùng 100 câu, lấy cái cao nhất: 88%. Dùng thật có được 88% không?
- [ ] Có, vì con số đó đã được đo trên 100 câu thật :: Đã đo và đã **chọn cái may nhất**.
- [x] Thường thấp hơn: cái cao nhất trong 20 cái có phần là do may :: Đo lại cái thắng trên bộ để dành.
- [ ] Cao hơn :: Không có lý do gì.
:::

# 4. Chỉ nhìn câu khác nhau
> 1 là đúng, 0 là sai. Mỗi cột một câu hỏi.

:::thuat
## McNemar
goi: so(cu, moi)
nhap: cu = [1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1] :: Hệ thống cũ
nhap: moi = [1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1] :: Hệ thống mới
mau: Mới thắng rõ | cu=[1, 0, 0, 0, 0, 0, 0, 0, 0, 1] | moi=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
mau: Khác nhiều mà ngang nhau | cu=[1, 0, 1, 0, 1, 0, 1, 0] | moi=[0, 1, 0, 1, 0, 1, 0, 1]
kiem: 1 <= len(cu) <= 16 and len(cu) == len(moi) and all(x in (0, 1) for x in cu + moi) :: Hai list 0, 1 cùng độ dài, tới 16 câu.
ve: bang [cu, moi] | hang=["cũ", "mới"] | tu=[(0, i), (1, i)] if i is not None else [] | ten=Đúng hay sai từng câu
ve: tu {"chỉ cũ đúng (b)": b, "chỉ mới đúng (c)": c, "bỏ qua": bo} | ten=Đếm
ve: tu {"p-value": p} | ten=Kết luận
---
from math import comb
#%%
def so(cu, moi):
    b, c, bo, p, i = 0, 0, 0, "?", None
    for i in range(len(cu)):  #= Xem từng câu
        if cu[i] == moi[i]:  #= Hai bên có khác nhau không  #: || Cùng {'đúng' if cu[i] else 'sai'}: không nói gì về ai hơn ai, bỏ. || Khác nhau: câu này có giá trị.
            bo += 1
        elif cu[i]:
            b += 1  #= Chỉ cũ đúng  #: b lên {b}.
        else:
            c += 1  #= Chỉ mới đúng  #: c lên {c}.
    i = None
    n = b + c
    p = 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, k) for k in range(min(b, c) + 1)) / 2 ** n)
    p = round(p, 3)  #= Nếu là đồng xu thì lệch tới mức này hiếm cỡ nào  #: Tung {n} lần đồng xu, bên ít hơn được {min(b, c)} lần trở xuống, tính cả hai phía: {p}.
    return p  #: {'Dưới 0,05: khó là do may.' if p < 0.05 else 'Trên 0,05: chưa đủ bằng chứng. Thêm câu hỏi.'}
:::

# 5. Tự code: báo cáo có sai số
> Khoảng Wilson và so theo cặp, đủ để viết một báo cáo tử tế.

:::code khoang-wilson
:::

# 6. Trong AI: bao nhiêu lần bạn sẽ bị lừa
> Hai prompt **giống hệt nhau** về chất lượng. Mô phỏng 2 000 lần so sánh.

:::chay bi_lua.py
import math
import random
r = random.Random(0)
def mot(n, p_cu, p_moi, giong=0.8):  #: Cho hai prompt làm cùng `n` câu. Câu khó thì cả hai hay cùng sai, nên kết quả đi cùng nhau.
    ds = []
    for _ in range(n):
        u = r.random()
        v = u if r.random() < giong else r.random()
        ds.append((u < p_cu, v < p_moi))
    return ds
def mcnemar(ds):  #: Chỉ nhìn các câu khác nhau, rồi hỏi: tung đồng xu có ra lệch cỡ này không.
    b = sum(x and not y for x, y in ds)
    c = sum(y and not x for x, y in ds)
    n = b + c
    if not n:
        return 1
    return min(1, 2 * sum(math.comb(n, k) for k in range(min(b, c) + 1)) / 2 ** n)
def tach(ds):  #: Cách so vụng: coi như hai bộ câu hỏi chẳng liên quan gì tới nhau.
    n = len(ds)
    a, b = sum(x for x, _ in ds) / n, sum(y for _, y in ds) / n
    s = math.sqrt((a * (1 - a) + b * (1 - b)) / n)
    return math.erfc(abs(a - b) / s / math.sqrt(2)) if s else 1
L = 1000
g = [mot(100, 0.8, 0.8) for _ in range(L)]  #: Hai prompt **giống hệt** nhau về chất lượng.
hon3 = sum(sum(y - x for x, y in d) >= 3 for d in g) / L
keu = sum(mcnemar(d) < 0.05 for d in g) / L
print(f"hai bên NGANG nhau, 100 câu: thấy mới hơn từ 3 điểm trở lên {hon3:.0%}; McNemar kêu nhầm {keu:.1%}")  #: Chỉ nhìn chênh lệch thì bị lừa thường xuyên.
print(f"\nmới hơn THẬT 5 điểm (80% lên 85%), phát hiện được bao nhiêu phần trăm số lần:\n{'số câu':>8}{'so tách rời':>14}{'so theo cặp':>14}")
for n in (100, 300, 900):
    g = [mot(n, 0.8, 0.85) for _ in range(300)]
    a = sum(tach(d) < 0.05 for d in g) / 300
    b = sum(mcnemar(d) < 0.05 for d in g) / 300
    print(f"{n:8}{a:14.0%}{b:14.0%}")  #: Cùng số câu, cùng chi phí, chỉ khác cách so.
:::

Với 100 câu, cứ năm lần so hai thứ giống hệt nhau thì có một lần bạn thấy "hơn 3 điểm". Và so theo cặp phát hiện khác biệt thật nhanh hơn hẳn, chỉ nhờ dùng cùng bộ câu hỏi.

# 7. Lỗi hay gặp
> Nhìn liên tục rồi dừng khi thấy đẹp.

:::hoi loi-1 tay
Chạy 50 câu, chưa có ý nghĩa thống kê. Thêm 50 câu, vẫn chưa. Thêm 50 nữa, p = 0,04, dừng và công bố. Vấn đề?
- [x] Cứ nhìn nhiều lần và dừng lúc đẹp thì tỉ lệ kêu nhầm cao hơn 5% nhiều :: Chốt cỡ mẫu từ trước, hoặc dùng kiểm định tuần tự, bài về agent có dạy.
- [ ] Không vấn đề gì, p đã dưới 0,05 thì dừng lúc nào kết quả cũng đáng tin :: p đó tính với giả định chỉ nhìn một lần.
- [ ] Phải dừng ở 100 câu :: Con số không quan trọng, chốt trước mới quan trọng.
:::

:::hoi loi-2
Công thức quen tay ở mép. In ra gì?
```
import math
k, n = 20, 20
p = k / n
s = 1.96 * math.sqrt(p * (1 - p) / n)
print(round(p - s, 2), round(p + s, 2))
```
- [x] 1.0 1.0 :: "Chắc chắn 100%" sau 20 câu. Wilson cho cận dưới khoảng 0,84.
- [ ] 0.84 1.0 :: Đó là Wilson.
- [ ] 0.9 1.1 :: s bằng 0.
:::

# 8. Bài tập
> Bài cuối xử lý câu hỏi đi theo cụm tài liệu.

:::baitap mcnemar co-mau bootstrap-cum
:::

# 9. Kiểm tra
> Nhớ hai đồng xu.

:::giaithich giai-thich
Đồng nghiệp nói prompt mới tốt hơn vì 84% so với 82% trên 100 câu. Bạn trả lời thế nào?
- Mỗi con số có khoảng tin cậy cỡ bảy tám điểm phần trăm nên chênh hai điểm chưa nói lên gì.
- So theo cặp trên cùng bộ câu hỏi, chỉ đếm câu hai bên trả lời khác nhau.
- Muốn phát hiện chênh nhỏ thì cần nhiều câu, chênh nhỏ một nửa cần gấp bốn.
- Đừng nhìn nhiều lần rồi dừng lúc đẹp, và đo lại cái thắng trên bộ để dành.
:::

:::hoi kt-1 tay
p = 0,4 khi so prompt mới với prompt cũ. Kết luận nào đúng?
- [ ] Hai prompt tốt như nhau, vì p lớn hơn 0,05 đã chứng minh là không có khác biệt nào. Chọn cái nào ngắn hơn cho rẻ :: Không tìm thấy bằng chứng khác với có bằng chứng là không.
- [x] Chưa đủ dữ liệu để nói ai hơn. Xem khoảng tin cậy của **mức chênh** để biết có thể lệch tối đa bao nhiêu :: Nếu khoảng đó là từ -1 tới +2 điểm thì coi như ngang. Nếu từ -8 tới +12 thì chưa biết gì cả.
- [ ] Prompt cũ tốt hơn :: Không có cơ sở.
:::
