---
title: Agent đúng một lần chưa phải là đáng tin
phase: 11
order: 7
summary: Agent làm được 80% số việc. Nhưng giao cùng một việc 5 lần thì cả 5 lần đều đúng là bao nhiêu? Con số đó mới quyết định có dám dùng không.
pattern: chạy nhiều lần, đo cả lúc xui, dừng sớm khi đã đủ bằng chứng
needs: [hoi-quy-prompt, danh-gia-agent]
mainTask: do-on-dinh
lab:
  id: do-tin-cay-agent
  title: Dừng khi đã đủ bằng chứng
  text: Mỗi lần chạy thêm đẩy kim về "đạt" hoặc "hỏng". Chạm vạch thì dừng, khỏi chạy hết 100 lần.
sources:
  - "τ-bench | https://arxiv.org/abs/2406.12045 | Thước đo pass^k cho độ tin cậy qua nhiều lần chạy"
  - "Sequential probability ratio test | https://en.wikipedia.org/wiki/Sequential_probability_ratio_test | Kiểm định tuần tự của Wald"
---

# 1. Tài xế có bằng
> "Tôi lái xe về nhà an toàn 9 trên 10 lần."

:::hoi doan-1 tay
Agent đặt vé đúng 90% số lần. Mỗi ngày 1 000 khách. Một khách quen đặt 10 lần trong năm. Khả năng cả 10 lần đều trơn tru?
- [ ] 90% :: Đó là một lần.
- [x] Khoảng 35% :: 0,9 mũ 10. Gần hai phần ba khách quen sẽ gặp ít nhất một lần hỏng.
- [ ] 9% :: Nhân sai.
:::

:::hoi nhac-1 tay
Nhắc bài Đánh giá agent. Ngoài kết quả cuối, còn phải xem gì?
- [x] Đường đi: gọi hàm nào, thừa bao nhiêu bước, tốn bao nhiêu, có làm điều cấm không :: Hôm nay thêm: **lần nào cũng vậy** hay chỉ lúc may.
- [ ] Không cần xem gì thêm. Việc đã xong đúng ý người dùng thì đi đường nào cũng được :: Đúng do may và đúng do chắc tay trông giống nhau.
- [ ] Độ dài câu trả lời :: Ít quan trọng.
:::

# 2. Vận động viên ném phạt
> Người ném trúng 80% đều đều khác người 100% ở sân nhà, 60% ở sân lạ.

Hai agent cùng đạt trung bình 80%:
- **A**: việc nào cũng đúng 8 trên 10 lần. Hỏng lúc nào không ai biết trước.
- **B**: 8 loại việc đúng 10 trên 10, 2 loại việc đúng 0 trên 10. **Biết trước** chỗ hỏng: chuyển hai loại đó cho người.

B dùng được ngay. A thì không. Điểm trung bình không phân biệt được hai người này.

# 3. Đo độ ổn định
> Muốn biết ổn định thì phải lặp lại cùng một việc.

## Tính tay: pass^k

Một việc chạy 10 lần, xong 8 lần. Hỏi: bốc 3 lần bất kỳ thì khả năng **cả ba** đều xong là bao nhiêu?

Số cách chọn 3 lần trong 8 lần xong: $\binom{8}{3} = 56$. Số cách chọn 3 lần trong 10: $\binom{10}{3} = 120$. Vậy pass^3 = 56/120 ≈ **47%**.

Nghe 80% thì tưởng là khá đáng tin. Nhưng một khách dùng ba lần thì quá nửa số khách sẽ gặp ít nhất một lần hỏng.

Ngược lại, pass@3 (ít nhất một lần xong): $1 - \binom{2}{3}/120 = 100\%$, vì chỉ có 2 lần hỏng nên không cách nào bốc trúng cả ba lần hỏng.

Cùng một agent, hai con số 47% và 100%. Dùng số nào thì tùy: có máy kiểm kết quả không? Có thì cứ chạy ba lần rồi lấy bản đúng.


**pass@k**: chạy $k$ lần, có **ít nhất một** lần đúng. Hợp với việc kiểm được kết quả, như viết code có test.

**pass^k**: chạy $k$ lần, **cả $k$ lần** đều đúng. Hợp với việc làm thẳng cho khách, không ai kiểm lại.

Với một việc chạy $n$ lần đúng $c$ lần, ước lượng không lệch là:

$$
\text{pass}^k = \frac{\binom{c}{k}}{\binom{n}{k}} \qquad\qquad \text{pass@}k = 1 - \frac{\binom{n-c}{k}}{\binom{n}{k}}
$$

rồi lấy trung bình trên các việc. Ký hiệu $\binom{n}{k}$ là số cách bốc $k$ món từ $n$ món. Phân số đầu đọc là: bốc bừa $k$ lần chạy trong $n$ lần, khả năng cả $k$ lần đều đúng là bao nhiêu.

**Chi phí cho mỗi việc xong.** Agent rẻ 0,01 đô mà đúng 50% thì mỗi việc xong tốn 0,02 đô, cộng tiền người dọn dẹp lần hỏng. Phần sau thường đắt hơn cả.

**Dừng sớm (SPRT).** Muốn biết "tỉ lệ đúng là 95% hay chỉ 85%?" thì không cần chạy hết 200 lần. Sau mỗi lần chạy, cộng vào một cây kim:

$$
\Lambda \mathrel{+}= \ln\frac{P(\text{kết quả} \mid \text{tốt})}{P(\text{kết quả} \mid \text{xấu})}
$$

$\alpha$ và $\beta$ là hai mức sai bạn chịu được: khen nhầm agent xấu, và chê nhầm agent tốt. Kim chạm $\ln\frac{1-\beta}{\alpha}$ thì kết luận tốt, chạm $\ln\frac{\beta}{1-\alpha}$ thì kết luận xấu. Khác với "nhìn liên tục rồi dừng lúc đẹp", hai vạch này được tính trước để giữ đúng tỉ lệ sai.

:::hoi vi-sao tay
temperature 0 thì agent có cho cùng một kết quả mỗi lần không?
- [ ] Có, temperature 0 nghĩa là không còn ngẫu nhiên. Cùng một prompt thì mọi bước đi, mọi lời gọi hàm và câu trả lời đều y hệt nhau :: Bớt ngẫu nhiên, nhưng chưa hết.
- [x] Không chắc: máy chủ gộp request theo lô nên phép cộng số thực khác thứ tự, và kết quả công cụ cũng đổi theo thời gian :: Đừng giả định, hãy đo.
- [ ] Không, temperature 0 còn ngẫu nhiên hơn :: Ngược lại.
:::

# 4. Cây kim SPRT
> 1 là xong việc, 0 là hỏng. Một lần hỏng đẩy kim mạnh hơn nhiều lần xong.

:::thuat
## Tốt là 95%, xấu là 80%
goi: xet(kq)
nhap: kq = [1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1] :: Kết quả từng lần chạy
mau: Hỏng ba lần đầu tiên | kq=[1, 0, 1, 0, 0, 1, 1, 1, 1, 1]
mau: Lưng chừng | kq=[1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1]
kiem: 1 <= len(kq) <= 40 and all(x in (0, 1) for x in kq) :: Từ 1 tới 40 số 0 hoặc 1.
ve: hang kq | sang=[i] if i is not None else [] | ten=Các lần chạy, sáng là lần đang xét
ve: duong {"kim": vet, "vạch tốt": [2.77] * max(2, len(vet)), "vạch xấu": [-2.77] * max(2, len(vet))} | ten=Đường đi của cây kim
ve: tu {"đã chạy": da, "kết luận": kl} | ten=Trạng thái
---
from math import log
TOT, XAU, SAI = 0.95, 0.80, 0.0588
#%%
def xet(kq):
    kim, da, kl, i, vet = 0.0, 0, "chưa rõ", None, [0.0]
    vach = round(log((1 - SAI) / SAI), 2)
    for i, x in enumerate(kq):  #= Chạy agent thêm một lần
        them = log(TOT / XAU) if x else log((1 - TOT) / (1 - XAU))
        kim += them
        vet.append(round(kim, 2))
        da += 1  #= Đẩy kim  #: {'Xong việc' if x else 'Hỏng'}: kim {'lên' if x else 'xuống'} {abs(them):.2f}, giờ là {kim:.2f}.
        if kim >= vach or kim <= -vach:  #= Chạm vạch chưa  #: Hai vạch ở cộng trừ {vach}. || Chạm rồi, dừng. || Chưa, chạy tiếp.
            kl = "tốt" if kim > 0 else "xấu"
            break
    i = None
    return kl  #: Kết luận: {kl} sau {da} lần chạy{', còn ' + str(len(kq) - da) + ' lần khỏi phải chạy' if da < len(kq) else ''}.
:::

# 5. Tự code: đo độ ổn định
> pass@k, pass^k, và việc nào hỏng lúc nào không biết trước.

:::code do-on-dinh
:::

# 6. Trong AI: hai agent cùng 80%
> Điểm trung bình giống nhau, quyết định khác hẳn nhau.

:::chay hai_agent.py
import random
from math import comb, log
r = random.Random(0)
VIEC, N = 50, 10  #: 50 việc, mỗi việc chạy 10 lần.
A = [sum(r.random() < 0.8 for _ in range(N)) for _ in range(VIEC)]  #: Agent A: việc nào cũng khoảng 80%.
B = [sum(r.random() < (0.98 if v < 40 else 0.08) for _ in range(N)) for v in range(VIEC)]  #: Agent B: 40 việc rất chắc, 10 việc gần như luôn hỏng.
def ca_k(c, k):  #: pass^k: bốc `k` lần thì đều xong.
    return comb(c, k) / comb(N, k)
def mot_trong_k(c, k):  #: pass@k: ít nhất một lần xong.
    return 1 - comb(N - c, k) / comb(N, k)
def tb(ds):
    ds = list(ds)
    return sum(ds) / len(ds)
print(f"{'':10}{'trung bình':>12}{'pass@3':>9}{'pass^3':>9}{'pass^8':>9}{'việc lúc được lúc không':>26}")
for ten, c in (("agent A", A), ("agent B", B)):
    lung_chung = sum(2 <= x <= 8 for x in c)  #: Số việc không biết trước là sẽ được hay hỏng.
    print(f"{ten:10}{tb(x / N for x in c):12.0%}{tb(mot_trong_k(x, 3) for x in c):9.0%}{tb(ca_k(x, 3) for x in c):9.0%}{tb(ca_k(x, 8) for x in c):9.0%}{lung_chung:23}/50")
def tien(p, chay, don):  #: Tiền cho mỗi việc **xong**, tính cả tiền dọn dẹp những lần hỏng.
    return (chay + (1 - p) * don) / p
b_va_nguoi = (40 * tien(0.98, 0.02, 5) + 10 * 3) / 50  #: B làm 40 việc chắc, 10 việc còn lại giao cho người, mỗi việc 3 đô.
print(f"\nmỗi việc xong, lần chạy 0,02 đô, mỗi lần hỏng tốn 5 đô để dọn: A {tien(0.8, 0.02, 5):.2f} đô; B nếu giao 10 việc khó cho người (3 đô): {b_va_nguoi:.2f} đô")
def sprt(p, tot=0.95, xau=0.85, sai=0.05):  #: Chạy từng lần, cộng dồn bằng chứng, chạm vạch nào thì dừng.
    kim = n = 0
    vach = log((1 - sai) / sai)
    while abs(kim) < vach:
        if r.random() < p:
            kim += log(tot / xau)  #: Một lần xong đẩy kim lên một chút.
        else:
            kim += log((1 - tot) / (1 - xau))  #: Một lần hỏng kéo kim xuống mạnh hơn nhiều.
        n += 1
    return kim > 0, n
for p in (0.97, 0.95, 0.85, 0.75):
    g = [sprt(p) for _ in range(2000)]
    print(f"agent thật {p:.0%}: SPRT nói 'tốt' {tb(x for x, _ in g):4.0%}, trung bình {tb(n for _, n in g):3.0f} lần chạy")
:::

Hai agent gần bằng điểm trung bình, nhưng chạy 8 lần liền không hỏng thì A gần như không làm nổi, và tính cả tiền dọn dẹp thì A đắt gần gấp đôi B. Và khi agent rất tốt hoặc rất tệ, SPRT chỉ cần vài chục lần chạy là biết.

# 7. Lỗi hay gặp
> Thử lại cho tới khi được.

:::hoi loi-1 tay
Báo cáo: "Agent hoàn thành 98% số việc." Đọc kỹ: mỗi việc được thử tới 5 lần, có một lần đúng là tính. Đây là số nào?
- [x] pass@5. Khách chỉ có một lần :: Nếu ngoài đời không có cách kiểm và thử lại thì phải báo pass^k hoặc tỉ lệ một lần.
- [ ] pass^5. Năm lần đều được tính vào kết quả :: pass^5 đòi cả 5 lần đúng.
- [ ] Độ chính xác bình thường :: Bình thường là một lần chạy.
:::

:::hoi loi-2
Tính pass^3 bằng cách mũ 3 trung bình. In ra gì?
```
viec = [1.0, 1.0, 0.0, 0.0]
tb = sum(viec) / 4
print(tb ** 3, sum(v ** 3 for v in viec) / 4)
```
- [x] 0.125 0.5 :: Hai việc chắc chắn đúng vẫn đúng cả 3 lần. Phải tính trên **từng việc** rồi mới lấy trung bình.
- [ ] 0.5 0.5 :: 0,5 mũ 3 là 0,125.
- [ ] 0.125 0.125 :: Từng việc là 1, 1, 0, 0.
:::

# 8. Bài tập
> Bài cuối tìm bước nào làm agent hỏng, bằng cách so các lần chạy với nhau.

:::baitap tien-moi-viec sprt re-nhanh
:::

# 9. Kiểm tra
> Nhớ người tài xế 9 trên 10.

:::giaithich giai-thich
Vì sao điểm trung bình không đủ để quyết định có đưa agent ra dùng không? Phải đo thêm gì?
- Cùng trung bình 80% có thể là việc nào cũng lúc được lúc không, hoặc có việc luôn được và có việc luôn hỏng.
- Chạy lặp lại cùng một việc, đo pass^k khi khách chỉ có một lần, pass@k khi kiểm và thử lại được.
- Tính chi phí cho mỗi việc xong, gồm cả tiền dọn dẹp lần hỏng.
- Dùng kiểm định tuần tự để dừng sớm mà vẫn giữ đúng tỉ lệ sai.
:::

:::hoi kt-1 tay
pass@1 là 70%, pass^5 là 65%. Agent này thuộc kiểu nào?
- [x] Ổn định: việc nào làm được thì lần nào cũng được. Tìm ra nhóm 30% kia rồi chuyển cho người :: Nếu việc nào cũng 70% thì pass^5 chỉ còn 17%.
- [ ] Rất thất thường: lúc được lúc không, nhưng cứ chạy lại vài lần là gần như việc nào cũng xong :: Thất thường thì pass^5 tụt sâu.
- [ ] Không thể xảy ra :: Hoàn toàn có thể.
:::
