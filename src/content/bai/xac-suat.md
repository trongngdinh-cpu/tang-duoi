---
title: Xác suất có điều kiện và Bayes
phase: 4
order: 12
summary: Biết thêm một điều thì niềm tin đổi ra sao. Vì sao xét nghiệm đúng 99% mà dương tính vẫn thường là nhầm.
pattern: đếm trong nhóm nhỏ hơn
needs: [numpy-co-ban, dict-set]
mainTask: cap-nhat-bayes
lab:
  id: bayes
  title: Đếm người theo định lý Bayes
  text: Đổi tỉ lệ mắc bệnh và độ chính xác, xem trong số người dương tính có mấy người bệnh thật.
videos:
  - "HZGCoVF3YvM | Bayes theorem, the geometry of changing beliefs | 3Blue1Brown | Cả video | Vẽ định lý Bayes bằng hình vuông, nhìn một lần là nhớ. | Vì sao phải nhớ tới số nông dân đông gấp nhiều lần thủ thư?"
sources:
  - "Think Bayes | https://allendowney.github.io/ThinkBayes2/ | Sách miễn phí, dạy Bayes bằng Python và phép đếm"
---

# 1. Dương tính rồi, có bệnh không
> Bệnh hiếm, 1 trong 1 000 người mắc. Xét nghiệm đúng 99%.

:::hoi doan-1 tay
Một người bất kỳ xét nghiệm ra dương tính. Khả năng người đó thật sự mắc bệnh là khoảng bao nhiêu?
- [ ] 99% :: Ai cũng nghĩ vậy. Hãy đếm: trong 1 000 người có 1 người bệnh, nhưng 999 người khỏe thì 1% bị báo nhầm, tức khoảng 10 người.
- [x] 9% :: Khoảng 11 người dương tính, chỉ 1 người bệnh thật. Bệnh càng hiếm thì dương tính nhầm càng áp đảo.
- [ ] 50% :: Gần hơn 99% nhưng vẫn cao hơn thực tế nhiều.
:::

:::hoi nhac-1
Nhắc bài Dict. In ra gì?
```
dem = {}
for x in "banana":
    dem[x] = dem.get(x, 0) + 1
print(dem["a"] / len("banana"))
```
- [x] 0.5 :: Đếm rồi chia cho tổng. Ước lượng xác suất cũng chỉ là vậy.
- [ ] 3 :: Đó là số lần đếm được, chưa chia.
- [ ] 0.33 :: Chữ n mới có 2 trên 6.
:::

# 2. Thu nhỏ căn phòng
> Trong phòng 100 người, 30 người đeo kính. Trong 20 lập trình viên, 12 người đeo kính.

Hỏi "xác suất đeo kính" thì là 30/100. Hỏi "xác suất đeo kính **nếu biết** là lập trình viên" thì mời 80 người kia ra ngoài, chỉ đếm trong 20 người còn lại: 12/20.

**Xác suất có điều kiện là đếm trong một căn phòng nhỏ hơn.** Mọi công thức trong bài đều suy ra từ câu này.

# 3. Đảo câu hỏi
> Bayes đổi "nếu bệnh thì dương tính" thành "nếu dương tính thì bệnh".

## Tính tay một lần

Bệnh hiếm: 1% dân số mắc. Xét nghiệm phát hiện đúng 90% người bệnh, và báo nhầm 9% người khỏe. Bạn dương tính. Khả năng bị bệnh là bao nhiêu?

Chưa cần công thức. Tưởng tượng **1 000 người**:

- 10 người bệnh. 90% trong đó dương tính: **9 người**.
- 990 người khỏe. 9% trong đó dương tính nhầm: **89 người**.
- Tổng cộng 98 người dương tính, chỉ 9 người thật sự bệnh: 9/98 ≈ **9%**.

Trực giác sai vì ta quên mất người khỏe **đông hơn hẳn**.

## Công thức

$$
P(A \mid B) = \frac{P(A \text{ và } B)}{P(B)}
$$

$P(A \mid B)$ đọc là "xác suất của A **khi đã biết** B xảy ra". Trong ví dụ, 98 người dương tính là B, còn 9 người vừa bệnh vừa dương tính là "A và B".

Viết cho cả hai chiều rồi ghép lại, được định lý Bayes:

$$
P(\text{bệnh} \mid +) = \frac{P(+ \mid \text{bệnh}) \cdot P(\text{bệnh})}{P(+)}
$$

- $P(\text{bệnh})$ là **prior**: tin bao nhiêu trước khi có tin mới.
- $P(+ \mid \text{bệnh})$ là **likelihood**: nếu bệnh thật thì thấy kết quả này dễ tới đâu.
- $P(\text{bệnh} \mid +)$ là **posterior**: tin bao nhiêu sau khi có tin mới.

**Độc lập** nghĩa là biết B cũng không đổi gì về A: $P(A \mid B) = P(A)$. Khi đó $P(A \text{ và } B) = P(A)P(B)$. Chỉ được nhân thẳng khi độc lập.

:::hoi vi-sao tay
Một LLM viết từng chữ. "P(chữ tiếp theo | các chữ trước)" là loại xác suất gì?
- [x] Có điều kiện :: Căn phòng thu nhỏ lại chỉ còn các câu mở đầu giống hệt vậy. Toàn bộ LLM là một cái máy tính xác suất có điều kiện này.
- [ ] Độc lập :: Nếu độc lập thì chữ nào cũng ra "là", "và" vì chúng phổ biến nhất.
- [ ] Prior :: Prior là khi chưa đọc gì cả.
:::

## Thay số vào công thức

Cùng ví dụ ở trên, để thấy công thức nói đúng một điều:

$$
P(\text{bệnh} \mid +) = \frac{0{,}9 \times 0{,}01}{0{,}9 \times 0{,}01 + 0{,}09 \times 0{,}99} = \frac{0{,}009}{0{,}0981} \approx 0{,}092
$$

Mẫu số $P(+)$ là tổng mọi cách để dương tính: bệnh và dương tính, cộng khỏe và dương tính.

# 4. Đếm trong 10 000 người
> Kéo tỉ lệ bệnh lên, xem câu trả lời đổi nhanh thế nào.

:::thuat khoa=cap-nhat-bayes
## Đếm người
goi: dem_nguoi(ti_le, nhay, bao_nham)
nhap: ti_le = 0.001 :: Tỉ lệ mắc bệnh
nhap: nhay = 0.99 :: Bệnh thì dương tính
nhap: bao_nham = 0.01 :: Khỏe mà vẫn dương tính
mau: Bệnh phổ biến | ti_le=0.2
mau: Xét nghiệm lần hai | ti_le=0.0902
mau: Xét nghiệm kém | nhay=0.7 | bao_nham=0.3 | ti_le=0.05
kiem: 0 <= ti_le <= 1 and 0 <= nhay <= 1 and 0 <= bao_nham <= 1 :: Ba số từ 0 tới 1.
ve: bang [[benh_duong, benh_am], [khoe_duong, khoe_am]] | hang=["bệnh", "khỏe"] | cot=["dương tính", "âm tính"] | tu=[(0, 0), (1, 0)] if xem else [] | xong=[(0, 0)] if ket_qua is not None else [] | ten=Mười nghìn người chia vào bốn ô
bien: ket_qua
---
#%%
def dem_nguoi(ti_le, nhay, bao_nham):
    benh_duong = benh_am = khoe_duong = khoe_am = ""
    xem, ket_qua, n = False, None, 10_000
    benh = round(n * ti_le)  #= Chia người thành bệnh và khỏe  #: Trong {n} người có {benh} người bệnh, {n - benh} người khỏe.
    benh_duong = round(benh * nhay)
    benh_am = benh - benh_duong  #= Người bệnh: bao nhiêu dương tính  #: {benh} người bệnh: {benh_duong} dương tính, {benh_am} bị bỏ sót.
    khoe_duong = round((n - benh) * bao_nham)
    khoe_am = n - benh - khoe_duong  #= Người khỏe: bao nhiêu bị báo nhầm  #: {n - benh} người khỏe: {khoe_duong} người bị báo nhầm là dương tính.
    xem = True  #= Chỉ giữ lại những người dương tính  #: Chỉ nhìn cột dương tính: {benh_duong + khoe_duong} người.
    ket_qua = round(benh_duong / max(1, benh_duong + khoe_duong), 3)  #= Đếm người bệnh trong nhóm đó  #: Trong đó {benh_duong} người bệnh thật: {ket_qua:.1%}.  #? Trong nhóm dương tính, tỉ lệ bệnh thật là? | {ket_qua:.1%} | {nhay:.1%} | {1 - bao_nham + 0.004:.1%}
    return ket_qua
:::

Mẫu "Xét nghiệm lần hai" lấy 9% của lần một làm tỉ lệ mới. Dương tính lần nữa thì lên khoảng 91%. **Posterior hôm nay là prior của ngày mai.**

# 5. Tự code: cập nhật niềm tin
> Nhiều giả thuyết, nhiều bằng chứng.

:::code cap-nhat-bayes
:::

# 6. Trong AI: lọc thư rác bằng phép đếm
> Naive Bayes, thuật toán đã giữ sạch hộp thư của bạn suốt nhiều năm.

:::chay loc_thu.py
import math
from collections import Counter
rac = ["trúng thưởng iphone miễn phí", "nhận tiền miễn phí ngay", "trúng tiền tỉ bấm ngay"]
that = ["họp nhóm lúc ba giờ", "gửi báo cáo cho nhóm", "nhận lịch họp mới", "ăn trưa lúc mười hai giờ"]
dem = {  #: Với mỗi loại thư, đếm mỗi từ xuất hiện mấy lần. Đây là toàn bộ phần "học".
    "rác": Counter(" ".join(rac).split()),
    "thật": Counter(" ".join(that).split()),
}
tu_vung = len(set(dem["rác"]) | set(dem["thật"]))  #: Số từ khác nhau trong cả hai loại.
prior = {"rác": len(rac) / 7, "thật": len(that) / 7}  #: Chưa đọc chữ nào thì tin 3/7 là rác.
def du_doan(thu):
    log = {}
    for lop, c in dem.items():
        tong = sum(c.values())
        diem = math.log(prior[lop])  #: Bắt đầu từ mức tin ban đầu.
        for t in thu.split():
            diem += math.log((c[t] + 1) / (tong + tu_vung))  #: Mỗi từ là một bằng chứng. Cộng log thay vì nhân xác suất, vì nhân nhiều số nhỏ thì máy làm tròn thành 0. Cộng 1 để từ chưa từng gặp không làm cả tích thành 0.
        log[lop] = diem
    m = max(log.values())  #: Trừ số lớn nhất trước khi `exp` để không bị tràn hay về 0.
    e = {k: math.exp(v - m) for k, v in log.items()}
    return {k: round(v / sum(e.values()), 3) for k, v in e.items()}  #: Chia cho tổng để hai xác suất cộng lại bằng 1.
for t in ("nhận iphone miễn phí", "họp lúc mười giờ", "nhận tiền họp nhóm"):
    print(t, "→", du_doan(t))
:::

"Naive" (ngây thơ) vì nó giả vờ các từ độc lập với nhau. Giả vờ sai, nhưng kết quả vẫn dùng được.

# 7. Lỗi hay gặp
> Hai lỗi, một của người và một của máy.

:::hoi loi-1 tay
"90% người giàu dậy sớm. Vậy dậy sớm thì sẽ giàu." Sai ở đâu?
- [ ] Con số 90% được khảo sát trên quá ít người nên chưa chính xác :: Cho là đúng đi nữa thì lập luận vẫn sai.
- [x] Nhầm P(dậy sớm | giàu) với P(giàu | dậy sớm) :: Rất nhiều người không giàu cũng dậy sớm. Ngoài ra, đi cùng nhau chưa phải là nguyên nhân.
- [ ] Không sai :: Thử thay "giàu" bằng "tổng thống" xem.
:::

:::hoi loi-2
Nhân 500 xác suất nhỏ với nhau. In ra gì?
```
import math
p = 1.0
for _ in range(500):
    p *= 0.01
print(p, round(500 * math.log(0.01)))
```
- [ ] 1e-1000 -2303 :: Số thực của máy nhỏ nhất chỉ khoảng 5e-324.
- [x] 0.0 -2303 :: Tràn dưới: máy làm tròn thành 0 và mọi lớp đều bằng 0 như nhau. Cộng log thì an toàn. Vì vậy trong ML luôn nói **log**-likelihood.
- [ ] Báo lỗi :: Tràn dưới không báo gì cả.
:::

# 8. Bài tập
> Bài cuối là một câu đố nổi tiếng. Đừng tin trực giác, hãy đếm.

:::baitap tu-bang-dem doc-lap-khong mo-phong-monty
:::

# 9. Kiểm tra
> Kể lại bài toán xét nghiệm cho người nhà.

:::giaithich giai-thich
Vì sao xét nghiệm đúng 99% mà người dương tính vẫn có thể phần lớn là không bệnh?
- Bệnh hiếm nên số người khỏe đông hơn rất nhiều.
- 1% của một nhóm rất đông vẫn nhiều hơn 99% của một nhóm rất nhỏ.
- Phải đếm trong nhóm những người dương tính, không phải trong nhóm người bệnh.
- Xét nghiệm lần hai độc lập thì khả năng bệnh tăng mạnh.
:::

:::hoi kt-1 tay
A và B độc lập, P(A) = 0,5, P(B) = 0,2. P(A | B) bằng bao nhiêu?
- [x] 0,5 :: Độc lập nghĩa là biết B không đổi gì về A.
- [ ] 0,1 :: Đó là P(A và B).
- [ ] 0,7 :: Không cộng như vậy.
:::
