---
title: Lấy mẫu và sai số chuẩn
phase: 4
order: 14
summary: Test trên 100 câu ra 82%. Con số thật có thể là bao nhiêu? Định lý giới hạn trung tâm và bootstrap.
pattern: con số đo được luôn kèm sai số
needs: [phan-phoi]
mainTask: bootstrap
lab:
  id: lay-mau
  title: Trung bình của nhiều mẫu
  text: Lấy mẫu nhiều lần từ một phân phối méo mó, xem trung bình các mẫu thành hình chuông.
videos:
  - "zeJD6dqJ5lo | But what is the Central Limit Theorem? | 3Blue1Brown | Cả video | Vì sao cộng nhiều thứ ngẫu nhiên lại ra hình chuông, dù từng thứ méo mó thế nào. | Cỡ mẫu gấp 4 thì cái chuông hẹp lại mấy lần?"
sources:
  - "Adding Error Bars to Evals | https://arxiv.org/abs/2411.00640 | Cách báo cáo sai số khi đánh giá LLM"
  - "Efron, Bootstrap Methods | https://projecteuclid.org/journals/annals-of-statistics/volume-7/issue-1/Bootstrap-Methods-Another-Look-at-the-Jackknife/10.1214/aos/1176344552.full | Bài báo gốc về bootstrap"
---

# 1. 82% hay 85%
> Prompt cũ đúng 82 trên 100 câu. Prompt mới đúng 85 trên 100 câu.

:::hoi doan-1 tay
Prompt mới tốt hơn thật không?
- [ ] Có, vì cùng 100 câu mà 85 lớn hơn 82, số nào lớn hơn thì tốt hơn :: Đổi sang 100 câu khác thì rất có thể thứ tự đảo ngược.
- [x] Chưa kết luận được, chênh 3 câu có thể chỉ do may mắn :: Với 100 câu, con số dao động khoảng ±7,5 điểm phần trăm. Cuối bài bạn tự tính được số này.
- [ ] Không, hai prompt như nhau :: Cũng chưa kết luận được điều đó.
:::

:::hoi nhac-1 tay
Nhắc bài Phân phối. Cộng 100 thứ độc lập, mỗi thứ phương sai 4. Phương sai của tổng?
- [ ] 4 :: Đó là của một thứ.
- [x] 400 :: Độc lập thì phương sai cộng lại. Độ lệch chuẩn của tổng là 20, chỉ gấp 10 lần chứ không gấp 100.
- [ ] 40 000 :: Đó là khi nhân **một** thứ với 100.
:::

# 2. Nếm canh
> Không cần uống hết nồi để biết mặn nhạt.

Một thìa là đủ, miễn là đã **khuấy đều**. Nồi canh to gấp mười thì vẫn chỉ cần một thìa. Độ chắc chắn phụ thuộc vào **cỡ thìa**, không phụ thuộc vào cỡ nồi.

Còn không khuấy, múc toàn lớp mỡ bên trên, thì múc cả gáo cũng vẫn sai. Đó là mẫu bị lệch (bias), thứ mà tăng cỡ mẫu không chữa được.

# 3. Căn bậc hai của n
> Công thức đáng nhớ nhất của thống kê.

Mỗi mẫu cho một trung bình khác nhau. Các trung bình đó dao động với độ lệch chuẩn:

$$
\text{SE} = \frac{\sigma}{\sqrt{n}}
$$

gọi là **sai số chuẩn (standard error)**. $\sigma$ là độ lệch chuẩn của dữ liệu gốc, $n$ là số mẫu bạn lấy. Muốn chính xác gấp đôi thì cần dữ liệu gấp **bốn**.

**Định lý giới hạn trung tâm**: dù dữ liệu gốc méo mó cỡ nào, trung bình của các mẫu đủ lớn có hình cái chuông. Nên khoảng 95% trường hợp, con số thật nằm trong:

$$
\bar x \pm 1{,}96 \cdot \text{SE}
$$

$\bar x$ là trung bình bạn đo được, $\pm$ là "cộng trừ". Số 1,96 là khoảng cách tính bằng độ lệch chuẩn mà hình chuông chứa đúng 95% ở giữa.

Với tỉ lệ đúng sai, $\sigma = \sqrt{p(1 - p)}$. Đúng 82 trên 100 câu:

$$
\text{SE} = \sqrt{\frac{0{,}82 \times 0{,}18}{100}} \approx 0{,}038 \quad\Rightarrow\quad 82\% \pm 7{,}5\%
$$

:::hoi vi-sao tay
Muốn khoảng ±7,5% co lại còn ±2,5% thì cần khoảng bao nhiêu câu?
- [ ] 300 :: Gấp 3 dữ liệu thì sai số chỉ giảm √3 lần.
- [x] 900 :: Nhỏ đi 3 lần thì cần dữ liệu gấp 9.
- [ ] 1 000 000 :: Nhiều quá mức cần thiết.
:::

## Bootstrap: khi không có công thức

Công thức $\sigma/\sqrt{n}$ chỉ dùng cho trung bình. Muốn biết sai số của **trung vị**, của F1, của BLEU thì sao?

Ý tưởng: mẫu của bạn là bức ảnh thu nhỏ tốt nhất về thế giới mà bạn có. Vậy hãy **coi nó là cả thế giới**, rồi lấy mẫu từ nó:

1. Có n số. Bốc ngẫu nhiên n lần, **bốc xong thả lại**. Có số được bốc hai lần, có số không lần nào.
2. Tính thước đo trên bộ vừa bốc.
3. Lặp lại vài nghìn lần, được vài nghìn con số.
4. Bỏ 2,5% ở mỗi đầu. Phần còn lại là khoảng tin cậy 95%.

:::chay bootstrap_trung_vi.py
import numpy as np
r = np.random.default_rng(0)
luong = np.array([8, 9, 10, 10, 11, 12, 13, 15, 18, 60])  #: Lương của 10 người, triệu đồng. Có một người rất cao.
print("trung bình", luong.mean(), "| trung vị", np.median(luong))  #: Trung bình bị một người kéo lệch hẳn, trung vị thì không.
kq = []
for _ in range(5000):
    mau = r.choice(luong, size=10, replace=True)  #: Bốc 10 người, thả lại. Không thả lại thì lần nào cũng ra đúng bộ cũ.
    kq.append(np.median(mau))  #: Tính đúng thước đo mình quan tâm.
print("khoảng 95% của trung vị:", np.percentile(kq, [2.5, 97.5]))  #: `percentile` tìm hai mốc cắt ở hai đầu.
:::

# 4. Trung bình của nhiều mẫu
> Dữ liệu gốc: đa số là 1, thỉnh thoảng có 10. Méo hẳn.

:::thuat
## Lấy mẫu nhiều lần
goi: lay(goc, n, lan)
nhap: goc = [1, 1, 1, 1, 2, 2, 3, 10] :: Dữ liệu gốc
nhap: n = 4 :: Cỡ mỗi mẫu
nhap: lan = 60 :: Số lần lấy mẫu
mau: Mẫu lớn hơn | n=16
mau: Mẫu rất lớn | n=64
mau: Mỗi mẫu một số | n=1
kiem: 2 <= len(goc) <= 20 and all(0 <= x <= 12 for x in goc) and 1 <= n <= 100 and 5 <= lan <= 80 :: Số từ 0 tới 12, cỡ mẫu tới 100, từ 5 tới 80 lần.
ve: cot cot | sang=[o] if o is not None else [] | ten=Đếm các trung bình, mỗi cột rộng 0,5 tính từ goc_x
ve: day mau | ten=Mẫu vừa lấy (tối đa 16 số đầu)
bien: goc_x, tb, lech_do, SE
---
import random
#%%
def lay(goc, n, lan):
    r, cot, mau, o, tb, tam, lech_do, SE = random.Random(3), [0] * 12, [], None, None, None, None, None
    mu = sum(goc) / len(goc)
    sigma = (sum((x - mu) ** 2 for x in goc) / len(goc)) ** 0.5
    goc_x, het = max(0, int(mu * 2) / 2 - 3), []
    for t in range(lan):  #= Lặp lại nhiều lần
        ca = [r.choice(goc) for _ in range(n)]  #= Bốc ngẫu nhiên n số từ dữ liệu gốc
        mau, tb = ca[:16], round(sum(ca) / n, 2)
        het.append(tb)
        o = max(0, min(11, int((tb - goc_x) * 2)))
        cot[o] += 1  #= Tính trung bình rồi thả vào đúng cột  #: Lần {t + 1}: trung bình mẫu là {tb}, thả vào cột {o}.
    o, tam = None, round(sum(het) / lan, 2)
    lech_do = round((sum((x - tam) ** 2 for x in het) / lan) ** 0.5, 2)  #= Đo xem các trung bình dao động bao nhiêu  #: Các trung bình quanh {tam} (tâm thật {mu:.2f}), dao động {lech_do}.
    SE = round(sigma / n ** 0.5, 2)  #= So với công thức  #: Công thức σ/√n cho {SE}. Khớp với số vừa đo.
    return lech_do
:::

# 5. Tự code: bootstrap
> Không có công thức? Để máy tự lấy mẫu lại từ chính dữ liệu bạn có.

Ý tưởng: coi mẫu của bạn như "nồi canh". Bốc lại từ nó, **có hoàn lại**, hàng nghìn lần. Mỗi lần tính con số bạn quan tâm. Xem nó dao động bao nhiêu. Dùng được cho trung vị, F1, hay bất kỳ thước đo nào.

:::code bootstrap
:::

# 6. Trong AI: so hai prompt cho đàng hoàng
> Cùng bộ câu hỏi thì phải so theo cặp.

:::chay so_prompt.py
import numpy as np
r = np.random.default_rng(1)
n = 200
kho = r.random(n)  #: Độ khó của từng câu hỏi, chung cho cả hai prompt.
cu = (r.random(n) < 0.95 - 0.4 * kho).astype(int)  #: Prompt cũ: câu càng khó càng dễ sai. 1 là đúng, 0 là sai.
giu_nguyen = r.random(n) < 0.8
moi = np.where(giu_nguyen, cu, r.random(n) < 1 - 0.1 * kho).astype(int)  #: Prompt mới: 80% câu trả lời y như cũ, phần còn lại khá hơn. Đời thật cũng vậy, hai prompt giống nhau ở đa số câu.
print(f"cũ {cu.mean():.1%}, mới {moi.mean():.1%}")
def in_khoang(ten, v):
    duoi, tren = np.percentile(v, [2.5, 97.5])
    print(f"{ten}: [{duoi:+.1%}, {tren:+.1%}]")
rieng, cap = [], []
for _ in range(4000):
    i, j = r.integers(0, n, n), r.integers(0, n, n)  #: Hai bộ vị trí bốc ngẫu nhiên có thả lại.
    rieng.append(moi[i].mean() - cu[j].mean())  #: Bốc **riêng**: hai bên gặp những câu khác nhau, nên một bên có thể may mắn gặp câu dễ.
    cap.append((moi[i] - cu[i]).mean())  #: Bốc **theo cặp**: cùng một câu cho cả hai, phần may rủi của độ khó bị trừ mất.
in_khoang("bốc riêng hai bên", rieng)
in_khoang("bốc theo cặp     ", cap)  #: Hẹp hơn nhiều. Khoảng nằm trọn bên phải số 0 thì mới có cơ sở nói prompt mới tốt hơn.
:::

Bốc theo cặp cho khoảng hẹp hơn nhiều, vì độ khó của câu hỏi bị triệt tiêu. Khoảng không chứa 0 thì mới có cơ sở nói "prompt mới tốt hơn".

# 7. Lỗi hay gặp
> Mẫu lớn không cứu được mẫu lệch.

:::hoi loi-1 tay
Khảo sát 1 triệu người trên một trang công nghệ: 90% thích AI. Kết luận "90% dân số thích AI, sai số ±0,06%". Sai ở đâu?
- [ ] Sai số tính nhầm, với 1 triệu người thì phải lớn hơn thế nhiều :: Tính đúng, nhưng nó chỉ nói về dao động do may rủi.
- [x] Người đọc trang công nghệ không đại diện cho dân số :: Sai số chuẩn không biết gì về mẫu lệch. Một triệu người lệch vẫn thua một nghìn người chọn ngẫu nhiên.
- [ ] Cần 10 triệu người :: Vẫn lệch y như vậy.
:::

:::hoi loi-2 tay
Chạy một câu hỏi 10 lần, với 20 câu khác nhau, rồi tính SE với n = 200. Vấn đề?
- [ ] Không có vấn đề gì, 200 lần chạy là 200 mẫu độc lập nên cứ lắp vào công thức :: 200 kết quả này không độc lập.
- [x] 10 lần chạy cùng một câu rất giống nhau, thông tin thật chỉ cỡ 20 câu :: SE tính ra nhỏ hơn thực tế nhiều. Lấy trung bình mỗi câu trước, rồi tính SE trên 20 con số.
- [ ] n phải là 10 :: Đơn vị độc lập là câu hỏi, có 20 câu.
:::

# 8. Bài tập
> Bài đầu trả lời câu hỏi ở bước 1.

:::baitap khoang-tin-cay co-mau-can lay-mau-kho
:::

# 9. Kiểm tra
> Dùng hình ảnh nồi canh.

:::giaithich giai-thich
Vì sao kết quả đo trên một bộ test phải kèm khoảng sai số?
- Bộ test chỉ là một mẫu, đổi mẫu khác thì con số đổi.
- Sai số chuẩn cho biết nó dao động bao nhiêu, bằng độ lệch chuẩn chia căn n.
- Chênh lệch nhỏ hơn mức dao động thì chưa nói được bên nào tốt hơn.
- Sai số này không tính tới việc mẫu bị lệch.
:::

:::hoi kt-1 tay
Bootstrap bốc "có hoàn lại" để làm gì?
- [x] Để mỗi lần bốc ra một bộ khác nhau :: Không hoàn lại mà bốc đủ n thì lần nào cũng ra đúng bộ cũ, chỉ đổi thứ tự.
- [ ] Để chạy nhanh hơn :: Tốc độ gần như nhau.
- [ ] Để có nhiều dữ liệu hơn lúc đầu, nên kết quả chính xác hơn :: Không có thông tin mới nào được tạo ra.
:::
