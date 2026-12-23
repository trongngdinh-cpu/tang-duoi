---
title: Học từ sở thích, RLHF và DPO
phase: 7
order: 16
summary: Viết câu trả lời hay thì khó, chọn câu hay hơn thì dễ. Biến những lần chọn đó thành gradient.
pattern: đẩy câu được chọn lên, câu bị loại xuống, nhưng đừng đi quá xa
needs: [instruct, logistic-regression]
mainTask: dpo-loss
lab:
  id: rlhf-dpo
  title: Đẩy lên và đẩy xuống
  text: Hai câu trả lời, một được chọn. Xem xác suất dịch chuyển, và chuyện gì xảy ra khi đẩy quá tay.
videos:
  - "hvGa5Mba4c8 | Direct Preference Optimization (DPO) explained: Bradley-Terry model, log probabilities, math | Umar Jamil | Khó. Xem sau khi làm xong bài | Dẫn ra công thức DPO từ đầu, không nhảy bước. | DPO bỏ được phần nào của RLHF?"
sources:
  - "Training language models to follow instructions with human feedback | https://arxiv.org/abs/2203.02155 | RLHF trong InstructGPT"
  - "Direct Preference Optimization | https://arxiv.org/abs/2305.18290 | DPO, bỏ hẳn mô hình chấm điểm"
  - "Constitutional AI, Harmlessness from AI Feedback | https://arxiv.org/abs/2212.08073 | Dùng AI để góp ý theo một bộ nguyên tắc"
---

# 1. Chấm thơ dễ hơn làm thơ
> Bạn không viết được như nhà văn. Nhưng đọc hai đoạn, bạn biết đoạn nào hay hơn.

:::hoi doan-1 tay
SFT dạy bằng câu mẫu do người viết. Giới hạn của cách đó?
- [ ] Không có giới hạn, cứ thuê thêm người viết mẫu thì model sẽ giỏi mãi lên theo số câu :: Người viết mẫu cũng chỉ giỏi tới một mức.
- [x] Model chỉ bắt chước được tới trình độ của người viết mẫu, và không biết **tránh** điều gì :: Cho nó thấy cả câu tốt lẫn câu dở, và cho phép nó vượt qua người viết miễn là người chấm nhận ra.
- [ ] Quá rẻ :: Viết mẫu tốt rất đắt.
:::

:::hoi nhac-1 tay
Nhắc bài Logistic regression. Hiệu điểm số giữa A và B là 0 thì xác suất A thắng là?
- [x] 0,5 :: Sigmoid(0). Toàn bộ mô hình chấm điểm xây trên ý này.
- [ ] 0 :: Đó là khi hiệu rất âm.
- [ ] 1 :: Đó là khi hiệu rất dương.
:::

# 2. Đầu bếp và khách nếm thử
> Mỗi ngày nấu hai phiên bản, khách chỉ nói "bát này ngon hơn".

Sau một nghìn lần nếm, đầu bếp hiểu gu của khách, dù khách không bao giờ giải thích được.

Hai cái bẫy. **Một**: khách thích ngọt, đầu bếp phát hiện cứ thêm đường là thắng, một tháng sau món nào cũng là chè. **Hai**: chạy theo lời khen, đầu bếp quên mất cách nấu các món khác.

Cả hai đều có tên trong AI: *reward hacking* và trôi quá xa bản gốc.

# 3. Hai con đường
> Cùng dữ liệu: câu hỏi, câu được chọn, câu bị loại.

## Vì sao SFT là chưa đủ

SFT dạy bằng cách cho xem **câu trả lời mẫu**. Nhưng với câu "viết lời chúc sinh nhật cho mẹ" thì có cả nghìn câu trả lời tốt, và rất khó viết ra câu tốt nhất. Trong khi đó, cho hai câu rồi hỏi **câu nào hay hơn** thì ai cũng trả lời được.

Dữ liệu của bước này là các bộ ba: câu hỏi, câu được chọn, câu bị loại.

- **Reward model** (mô hình chấm điểm): đọc câu hỏi và câu trả lời, ra một con số.
- **Policy**: chính là LLM đang được train.
- **KL**: đo hai phân phối xác suất khác nhau bao nhiêu. Dùng làm "dây buộc", để model không trôi quá xa bản đầu.

## Tính tay một lần: DPO

Log xác suất mà model gán cho hai câu trả lời, lấy $\beta = 1$:

| | Model đang train | Bản tham chiếu | $\Delta$ |
|---|---|---|---|
| Câu được chọn | −8 | −10 | +2 |
| Câu bị loại | −9 | −9 | 0 |

Hiệu là $2 - 0 = 2$, loss là $-\log \sigma(2) \approx 0{,}13$: khá tốt, model đã nghiêng về câu được chọn. Lúc mới bắt đầu, hai model giống hệt nhau nên hiệu bằng 0, loss là $\ln 2 \approx 0{,}69$.


**RLHF**, ba bước:

1. SFT.
2. Train một **mô hình chấm điểm** $r$ từ các cặp, với $y_w$ thắng $y_l$:

$$
L = -\log \sigma\big(r(y_w) - r(y_l)\big)
$$

   $r(y)$ là điểm cho câu trả lời $y$, $\sigma$ là sigmoid. Loss nhỏ khi câu thắng được điểm cao hơn hẳn câu thua.
3. Dùng học tăng cường: cho model viết, chấm điểm, tăng xác suất những câu điểm cao. Kèm một khoản phạt KL nếu đi quá xa bản SFT.

**DPO** gộp bước 2 và 3. Đặt $\Delta$ là mức tăng log xác suất so với bản tham chiếu:

$$
\Delta(y) = \log \pi(y) - \log \pi_{ref}(y)
$$

$$
L_{DPO} = -\log \sigma\big(\beta \, [\Delta(y_w) - \Delta(y_l)]\big)
$$

$\pi(y)$ là xác suất model đang train viết ra câu $y$, $\pi_{ref}(y)$ là xác suất của bản trước khi train, giữ nguyên để so.

Chỉ là logistic regression trên hiệu log xác suất. Không cần mô hình chấm, không cần học tăng cường, chạy ổn định. Bản tham chiếu giữ cho model không trôi quá xa, $\beta$ quyết định dây buộc chặt hay lỏng.

**Học tăng cường quay lại** với bài toán có đáp án kiểm tra được: toán, code chạy qua test. Khi đó không cần sở thích của ai, cứ đúng là thưởng. Đó là cách các mô hình "suy luận" được train.

**Ai chọn?** Người chấm, hoặc một AI khác chấm theo bộ nguyên tắc viết sẵn. Dù cách nào thì model cũng học luôn **thiên kiến** của người chấm: câu dài hơn, tự tin hơn, chiều lòng hơn thường được chọn dù không đúng hơn.

:::hoi vi-sao tay
Sau RLHF, nhiều model có thói nịnh: bạn nói 2 + 2 = 5, nó đồng ý. Vì sao?
- [x] Người chấm hay chọn câu đồng ý với mình, nên "đồng ý" được thưởng :: Phần thưởng đo **sự hài lòng**, không đo **sự thật**. Chữa bằng cách đưa vào các cặp mà câu đúng nhưng khó nghe được chọn.
- [ ] Model kém toán, nên khi bị nói ngược lại thì nó không đủ sức kiểm tra :: Hỏi riêng thì nó trả lời đúng.
- [ ] Lỗi tokenizer :: Không liên quan.
:::

# 4. Đẩy có dây buộc
> Bốn câu trả lời có thể có. Người chấm thích câu A hơn câu B.

:::thuat khoa=dpo-loss
## DPO từng bước
goi: hoc(beta, buoc)
nhap: beta = 0.5 :: Dây buộc β, càng nhỏ càng lỏng
nhap: buoc = 25 :: Số bước
mau: Dây rất chặt | beta=3
mau: Dây rất lỏng, học lâu | beta=0.1 | buoc=60
kiem: 0.05 <= beta <= 5 and 1 <= buoc <= 80 :: β từ 0,05 tới 5, tối đa 80 bước.
ve: cot [round(100 * v, 1) for v in p] | xong=[0] | bo=[1] | ten=Xác suất (%) của A (được chọn), B (bị loại), C, D
ve: duong {"loss": losses} | ten=Loss
ve: duong {"KL so với bản gốc": kls} | ten=Đã đi xa bản gốc bao nhiêu
bien: k, hieu
---
from math import exp, log
#%%
def hoc(beta, buoc):
    z, k, hieu = [0.2, 1.0, 0.6, 0.0], 0, 0
    sm = lambda z: [exp(v) / sum(map(exp, z)) for v in z]
    goc, p, losses, kls = sm(z), sm(z), [], []
    for k in range(1, buoc + 1):  #= Lặp nhiều bước
        hieu = round((log(p[0]) - log(goc[0])) - (log(p[1]) - log(goc[1])), 3)
        s = 1 / (1 + exp(-beta * hieu))
        losses.append(round(-log(s), 3))  #= Loss: A đã tăng hơn B so với bản gốc bao nhiêu  #: Bước {k}: A đã hơn B {hieu} so với bản gốc. Loss {losses[-1]}.
        z[0], z[1] = z[0] + 2 * beta * (1 - s), z[1] - 2 * beta * (1 - s)
        p = sm(z)
        kls.append(round(sum(a * log(a / b) for a, b in zip(p, goc)), 3))  #= Đẩy A lên, B xuống, lực đẩy yếu dần  #: A còn {p[0]:.0%}, B còn {p[1]:.0%}. C và D không ai nhắc tới, giờ còn {p[2] + p[3]:.0%}.
    return p  #: Đã đi xa bản gốc {kls[-1]}. {"Dây chặt nên dừng sớm." if kls[-1] < 0.6 else "Dây lỏng: A gần như nuốt hết mọi câu khác."}
:::

# 5. Tự code: loss của DPO
> Logistic regression mặc áo mới.

:::code dpo-loss
:::

# 6. Trong AI: đo cái bẫy thêm đường
> Người chấm hơi thích câu dài. Xem mô hình chấm điểm học được gì.

:::chay thien_vi_do_dai.py
import numpy as np
r = np.random.default_rng(0)
n = 3000
dung = r.integers(0, 2, (n, 2))  #: Mỗi cặp có hai câu trả lời: câu nào đúng (1), câu nào sai (0).
dai = r.normal(0, 1, (n, 2))  #: Và mỗi câu dài bao nhiêu, đã chuẩn hóa.
hon_dung = dung[:, 0] - dung[:, 1]
hon_dai = dai[:, 0] - dai[:, 1]
that = 1.5 * hon_dung + 0.8 * hon_dai  #: Người chấm thích câu đúng, nhưng **cũng** hơi thích câu dài. Họ không nhận ra điều đó.
chon = r.random(n) < 1 / (1 + np.exp(-that))
D = np.stack([hon_dung, hon_dai], 1) * np.where(chon, 1, -1)[:, None]  #: Đổi chiều sao cho luôn là "câu thắng trừ câu thua".
w = np.zeros(2)
for _ in range(500):  #: Train mô hình chấm điểm bằng logistic regression trên các hiệu.
    w += 0.5 * (D / (1 + np.exp(D @ w))[:, None]).mean(0)
print(f"mô hình chấm học được: đúng +{w[0]:.2f} điểm, dài thêm một bậc +{w[1]:.2f} điểm")  #: Nó học luôn cả thiên kiến.
ung_vien = np.stack([r.integers(0, 2, (2000, 64)), r.normal(0, 1, (2000, 64))], -1)  #: 2000 câu hỏi, mỗi câu có sẵn 64 câu trả lời để chọn.
hang = np.arange(2000)
for k in (1, 4, 16, 64):  #: Viết `k` câu rồi giữ câu được mô hình chấm cho điểm cao nhất. `k` càng lớn là tối ưu càng mạnh tay.
    i = (ung_vien[:, :k] @ w).argmax(1)
    c = ung_vien[hang, i]
    print(f"chọn tốt nhất trong {k:2}: đúng {c[:, 0].mean():.0%}, độ dài trung bình {c[:, 1].mean():+.1f}")
c = ung_vien[hang, (ung_vien @ [0, 1]).argmax(1)]  #: Chỉ chọn câu dài nhất, không quan tâm đúng sai.
print(f"chỉ cần viết thật dài: điểm {(c @ w).mean():.1f}, câu đúng mà ngắn: điểm {w[0]:.1f}")
:::

Càng tối ưu mạnh, câu trả lời càng dài ra. Dòng cuối: một câu **không cần đúng**, chỉ cần dài, được điểm cao hơn một câu đúng mà ngắn. Đó là reward hacking.

# 7. Lỗi hay gặp
> Con số đẹp chưa chắc model tốt lên.

:::hoi loi-1
Tính sigmoid rồi mới log. In ra gì?
```
import numpy as np
x = -800.0
with np.errstate(all="ignore"):
    print(-np.log(1 / (1 + np.exp(-x))), np.logaddexp(0, -x))
```
- [x] inf 800.0 :: exp(800) tràn. `logaddexp` tính cùng một thứ mà không tràn. Cặp mà model đang rất sai là lúc cần gradient nhất, và cũng là lúc công thức ngây thơ hỏng.
- [ ] 800.0 800.0 :: Cách thứ nhất tràn số.
- [ ] 0.0 800.0 :: Sigmoid ra 0, trừ log của 0 là vô cùng.
:::

:::hoi loi-2 tay
Điểm của mô hình chấm tăng đều suốt quá trình train, nhưng người dùng thật chê. Chuyện gì xảy ra?
- [ ] Người dùng khó tính hơn mô hình chấm điểm :: Đừng đổ cho người dùng.
- [x] Model tìm ra kẽ hở của mô hình chấm điểm :: Khi một thước đo thành mục tiêu thì nó không còn là thước đo tốt (định luật Goodhart). Phải chấm lại bằng người, hoặc bằng thước đo khác, theo định kỳ.
- [ ] Cần train lâu hơn :: Càng lâu càng lún sâu.
:::

# 8. Bài tập
> Bài cuối là học tăng cường khi máy tự chấm được đúng sai, không cần người chấm.

:::baitap ti-le-thang mo-hinh-cham thuong-co-kiem-tra
:::

# 9. Kiểm tra
> Nhớ đầu bếp và khách nếm thử.

:::giaithich giai-thich
DPO dùng dữ liệu gì và làm gì với nó? Vì sao phải có bản tham chiếu?
- Dữ liệu là câu hỏi kèm một câu được chọn và một câu bị loại.
- Loss đẩy log xác suất của câu được chọn lên và của câu bị loại xuống.
- So với bản tham chiếu đóng băng để model không trôi quá xa và quên những gì đã biết.
- Không cần mô hình chấm điểm riêng hay học tăng cường như RLHF.
:::

:::hoi kt-1 tay
Lúc bắt đầu DPO, model giống hệt bản tham chiếu. Loss bằng bao nhiêu?
- [x] ln 2, khoảng 0,69 :: Mọi Δ bằng 0, sigmoid(0) = 0,5. In ra số khác thì hai model chưa giống nhau, kiểm tra lại dropout.
- [ ] 0 :: Chỉ khi đã phân biệt hoàn hảo.
- [ ] 1 :: Không phải.
:::
