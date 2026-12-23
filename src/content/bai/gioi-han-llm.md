---
title: LLM sai ở đâu, và làm sao biết
phase: 7
order: 17
summary: Ảo giác, quên giữa chừng, kiến thức cũ, nịnh. Mỗi giới hạn đều có lý do từ cách nó được train, và có cách đo.
pattern: đừng hỏi nó có giỏi không, hãy đo nó sai khi nào
needs: [rlhf-dpo, sampling]
mainTask: biet-khi-nao-khong-biet
lab:
  id: gioi-han-llm
  title: Tự tin tới đâu, đúng tới đâu
  text: Gom câu trả lời theo độ tự tin, so với tỉ lệ đúng thật.
videos:
  - "7xTGNNLPyMI | Deep Dive into LLMs like ChatGPT | Andrej Karpathy | Đoạn về ảo giác và \"tâm lý học của LLM\", khoảng phút 80 tới 130 | Vì sao nó bịa, và các hãng chữa thế nào. | Vì sao cho nó dùng công cụ tìm kiếm lại đỡ bịa?"
sources:
  - "Why Language Models Hallucinate | https://arxiv.org/abs/2509.04664 | Cách chấm điểm hiện nay thưởng cho việc đoán bừa"
  - "Lost in the Middle | https://arxiv.org/abs/2307.03172 | Thông tin ở giữa context dễ bị bỏ sót"
  - "Language Models (Mostly) Know What They Know | https://arxiv.org/abs/2207.05221 | Đo độ tự tin của mô hình"
---

# 1. Bài thi trắc nghiệm không trừ điểm
> Không biết câu 17. Bỏ trống hay đánh bừa?

:::hoi doan-1 tay
Sai không bị trừ điểm. Học sinh khôn ngoan làm gì?
- [ ] Bỏ trống cho trung thực :: Chắc chắn 0 điểm.
- [x] Đánh bừa, vì 25% còn hơn 0% :: LLM được train và chấm đúng theo luật này: "tôi không biết" được 0 điểm, đoán bừa thỉnh thoảng được 1. Nó học cách luôn tỏ ra tự tin.
- [ ] Hỏi giám thị :: LLM không có giám thị.
:::

:::hoi nhac-1 tay
Nhắc bài Sampling. Model gán xác suất 40% cho token đúng, 35% cho một token sai. Nhiệt độ 1 thì sao?
- [ ] Luôn chọn token đúng, vì 40% là xác suất cao nhất trong tất cả các token đang có :: Chỉ khi nhiệt độ bằng 0.
- [x] Khoảng một phần ba số lần nó nói sai, với giọng y hệt lúc nói đúng :: Chữ viết ra không mang theo con số 35%. Người đọc không thấy được sự phân vân.
- [ ] Nó sẽ nói "tôi không chắc" :: Chỉ khi được dạy làm vậy.
:::

# 2. Người bạn nhớ dai mà nhớ nhầm
> Đọc rất nhiều, kể lại rất hay, nhưng không nhớ mình đọc ở đâu.

Hỏi chuyện nổi tiếng thì gần như luôn đúng, vì đã đọc cả nghìn lần. Hỏi ngày sinh của một người ít ai biết, bạn ấy **vẫn trả lời ngay**, bằng một ngày nghe rất hợp lý.

Bạn ấy không nói dối. Não bạn ấy lưu lại **ấn tượng**, không lưu trang sách. LLM cũng vậy: hàng nghìn tỉ chữ nén vào vài tỉ con số. Phần hay gặp còn rõ, phần hiếm gặp thì mờ và được "vẽ thêm".

# 3. Năm giới hạn, năm lý do
> Biết lý do thì biết cách phòng.

## Ảo giác không phải là lỗi phần mềm

**Ảo giác** (*hallucination*) là khi model nói sai mà giọng vẫn chắc nịch. Nhớ lại cách nó được train: đoán token **nghe hợp lý nhất**. Không có dòng nào trong hàm loss nói "chỉ nói khi biết chắc".

Hỏi ngày sinh của một người ít tên tuổi: mọi câu trả lời dạng "ngày 12 tháng 3 năm 1954" đều nghe hợp lý như nhau. Còn "tôi không biết" thì hiếm khi xuất hiện sau câu hỏi kiểu đó trên internet. Lúc chấm điểm benchmark cũng vậy: đoán bừa còn có cơ trúng, nói không biết thì chắc chắn 0 điểm.

## Tính tay calibration

Model trả lời 10 câu với độ tự tin 90%, đúng 6 câu. Trả lời 10 câu với độ tự tin 60%, đúng 6 câu.

- Nhóm 90%: đúng thật 60%, lệch 30 điểm. Tự tin **quá mức**.
- Nhóm 60%: đúng thật 60%, lệch 0. Rất trung thực.

$\text{ECE} = 0{,}5 \times 0{,}3 + 0{,}5 \times 0 = 0{,}15$. Hai nhóm có cùng tỉ lệ đúng, nhưng con số tự tin chỉ dùng được ở nhóm thứ hai.


| Giới hạn | Vì sao | Phòng bằng |
| --- | --- | --- |
| Bịa chi tiết | được thưởng khi đoán, không lưu nguồn | đưa tài liệu vào prompt, bắt trích dẫn |
| Kiến thức cũ | trọng số đứng yên từ ngày train xong | công cụ tìm kiếm |
| Bỏ sót ở giữa câu dài | attention chia mỏng, ít được dạy | đặt điều quan trọng ở đầu và cuối |
| Tính nhẩm sai | mỗi token chỉ có số lớp cố định để nghĩ | cho viết từng bước, hoặc dùng máy tính |
| Nịnh | người chấm thích được đồng ý | hỏi trung lập, đừng nói trước ý mình |

**Vì sao viết từng bước lại giỏi hơn?** Mỗi token chỉ được tính qua $L$ khối. Bài toán cần 20 bước suy luận không nhét vừa một token. Viết ra là mượn **các token sau** để nghĩ tiếp, và mỗi bước đọc lại được những gì đã viết.

**Đo độ tin cậy**: trong những lần nó nói "chắc 80%", có đúng 80% không? Gọi là *calibration*.

$$
\text{ECE} = \sum_{k} \frac{n_k}{n} \, \big| \text{đúng}_k - \text{tự tin}_k \big|
$$

Chia các câu theo độ tự tin thành nhóm, so tỉ lệ đúng thật của mỗi nhóm với độ tự tin của nhóm đó. $n_k$ là số câu trong nhóm thứ $k$, $n$ là tổng số câu, nên nhóm đông thì tính nặng hơn. ECE bằng 0 là nói chắc bao nhiêu đúng bấy nhiêu.

:::hoi vi-sao tay
Vì sao hỏi thẳng model "bạn có chắc không?" không phải cách kiểm tra tốt?
- [ ] Nó sẽ giận :: Nó không giận.
- [x] Câu trả lời đó cũng do nó **viết ra** theo thói quen, và nhiều model đổi ý chỉ vì bị hỏi lại :: Nó hay xin lỗi rồi đổi đáp án đúng thành sai. Kiểm tra bằng nguồn bên ngoài, bằng cách hỏi nhiều lần độc lập, hoặc nhìn xác suất.
- [ ] Vì nó luôn nói "có" trong mọi trường hợp, nên câu trả lời lúc nào cũng giống nhau và không cho thêm thông tin :: Thường thì ngược lại.
:::

# 4. Vẽ biểu đồ tin cậy
> Mỗi câu trả lời có độ tự tin và kết quả đúng sai.

:::thuat
## Calibration
goi: do(tu_tin, dung)
nhap: tu_tin = [95, 90, 92, 97, 75, 70, 78, 55, 52, 58] :: Độ tự tin (%) của từng câu
nhap: dung = [1, 0, 1, 0, 1, 0, 0, 1, 0, 0] :: Đúng (1) hay sai (0)
mau: Biết mình biết gì | tu_tin=[95, 92, 98, 91, 72, 75, 78, 71, 52, 55] | dung=[1, 1, 1, 1, 1, 1, 1, 0, 1, 0]
kiem: 1 <= len(tu_tin) == len(dung) <= 14 and all(50 <= t <= 100 for t in tu_tin) and set(dung) <= {0, 1} :: Hai list cùng độ dài tới 14, tự tin từ 50 tới 100.
ve: day tu_tin | sang=[i] if i is not None else [] | bo=[k for k in range(len(dung)) if not dung[k]] | ten=Các câu trả lời, ô mờ là trả lời sai
ve: bang [[t, n, f"{a}%" if n else "", f"{b}%" if n else ""] for t, n, a, b in bang] | cot=["nhóm", "số câu", "tự tin", "đúng thật"] | ten=Từng nhóm
bien: ece
---
#%%
def do(tu_tin, dung):
    bang, i, ece = [[f"{a}-{a + 10}", 0, 0, 0] for a in range(50, 100, 10)], None, 0
    nhom = [[] for _ in bang]
    for i, t in enumerate(tu_tin):  #= Xếp mỗi câu vào nhóm theo độ tự tin
        k = min(4, (t - 50) // 10)
        nhom[k].append(i)
        c = nhom[k]
        bang[k] = [bang[k][0], len(c), round(sum(tu_tin[j] for j in c) / len(c)), round(100 * sum(dung[j] for j in c) / len(c))]  #= Tính lại tự tin trung bình và tỉ lệ đúng của nhóm  #: Câu {i} tự tin {t}%, {"đúng" if dung[i] else "SAI"}. Nhóm {bang[k][0]}: tự tin {bang[k][2]}%, đúng thật {bang[k][3]}%.
    i = None
    ece = round(sum(n * abs(a - b) for _, n, a, b in bang) / len(tu_tin), 1)  #= Lệch trung bình giữa tự tin và sự thật  #: ECE = {ece} điểm phần trăm. {"Con số tự tin này dùng được." if ece < 15 else "Nó tự tin hơn nhiều so với những gì nó làm được."}
    return ece
:::

# 5. Tự code: biết khi nào nên im lặng
> Hệ thống tốt là hệ thống biết nói "tôi không chắc" đúng lúc.

:::code biet-khi-nao-khong-biet
:::

# 6. Trong AI: hỏi nhiều lần rồi bỏ phiếu
> Mô phỏng một model đúng 60% mỗi lần.

:::chay bo_phieu.py
import numpy as np
r = np.random.default_rng(0)
n = 20000
def mo_phong(p_dung, so_sai, k, doc_lap=1.0):  #: Hỏi `k` lần cùng một câu. Đáp án 0 là đúng, 1 tới `so_sai` là các kiểu sai.
    def tra_loi(shape):
        return np.where(r.random(shape) < p_dung, 0, r.integers(1, so_sai + 1, shape))
    chung = tra_loi((n, 1))  #: Lỗi có hệ thống: một câu trả lời dùng chung cho mọi lần hỏi.
    rieng = tra_loi((n, k))  #: Lỗi ngẫu nhiên: mỗi lần hỏi một khác.
    phieu = np.where(r.random((n, k)) < doc_lap, rieng, chung)  #: `doc_lap` là tỉ lệ số lần mang tính ngẫu nhiên.
    dem = np.stack([(phieu == a).sum(1) for a in range(so_sai + 1)], 1)
    chon = dem.argmax(1)  #: Đáp án nhiều phiếu nhất.
    return (chon == 0).mean(), dem.max(1) / k, chon == 0
for k in (1, 5, 15, 41):
    a = mo_phong(0.6, 5, k)[0]
    b = mo_phong(0.6, 5, k, 0.3)[0]
    print(f"hỏi {k:2} lần: các lần độc lập đúng {a:.0%}, hay sai giống nhau đúng {b:.0%}")  #: Cột sau hầu như không tăng: hỏi nhiều không chữa được lỗi có hệ thống.
_, dong_thuan, dung = mo_phong(0.6, 5, 15, 0.5)  #: Đồng thuận là phần trăm phiếu của đáp án thắng.
for a, b in ((0, 0.5), (0.5, 0.8), (0.8, 1.01)):
    m = (dong_thuan >= a) & (dong_thuan < b)
    print(f"đồng thuận {a:.0%} tới {min(b, 1):.0%}: đúng {dung[m].mean():.0%} ({m.mean():.0%} số câu)")
:::

Bỏ phiếu giúp nhiều khi các lần sai **khác nhau**. Lỗi có hệ thống thì hỏi trăm lần vẫn sai như cũ. Nhưng mức độ đồng thuận là một thước đo tự tin khá tốt, và không cần hỏi "bạn có chắc không".

# 7. Lỗi hay gặp
> Lỗi của người dùng LLM, không phải của LLM.

:::hoi loi-1 tay
LLM trả lời kèm link bài báo trông rất thật. Nên làm gì?
- [ ] Tin, vì có nguồn :: Link cũng do nó viết ra từng token.
- [x] Mở link ra xem có tồn tại và có nói đúng điều đó không :: Tên tác giả, tên tạp chí, mã số đều có thể bịa rất khớp. Chỉ tin nguồn do **công cụ tìm kiếm** trả về, và vẫn nên mở ra.
- [ ] Bảo nó tự kiểm tra lại link đó thêm một lần nữa cho chắc :: Không có công cụ thì nó không mở được link nào.
:::

:::hoi loi-2
Model đúng 95% mỗi bước. Một việc cần 20 bước đều đúng. In ra gì?
```
print(round(0.95 ** 20, 2))
```
- [ ] 0.95 :: Mỗi bước đều có thể hỏng.
- [x] 0.36 :: Đây là lý do agent nhiều bước hay thất bại, và vì sao Phase 9 dành nhiều công sức cho việc kiểm tra giữa chừng và thử lại.
- [ ] 0.0 :: Nhỏ nhưng chưa tới 0.
:::

# 8. Bài tập
> Bài cuối bắt quả tang trích dẫn bịa.

:::baitap bo-phieu kim-trong-rom kiem-trich-dan
:::

# 9. Kiểm tra
> Hết phase quan trọng nhất. Trả lời như đang phỏng vấn xin việc.

:::giaithich giai-thich
Vì sao LLM bịa ra thông tin nghe rất thật? Bạn sẽ làm gì để hệ thống của mình ít bị như vậy?
- Nó được train để viết tiếp cho hợp lý, và cách chấm thường thưởng cho việc đoán hơn là nói không biết.
- Kiến thức hiếm gặp được lưu mờ nhạt trong trọng số, không kèm nguồn.
- Giọng văn lúc đúng và lúc sai giống hệt nhau.
- Đưa tài liệu vào prompt và bắt trích dẫn, kiểm tra trích dẫn, cho phép nói không biết, đo độ tin cậy trên dữ liệu thật.
:::

:::hoi kt-1 tay
Trong 200 câu model nói chắc 90%, có 130 câu đúng. Nhận xét?
- [ ] Rất tốt, đúng hơn một nửa số câu mà vẫn giữ được giọng chắc chắn :: 130/200 là 65%.
- [x] Tự tin quá mức: nói 90% nhưng chỉ đúng 65% :: Con số tự tin của nó phải được hiệu chỉnh trước khi dùng để quyết định.
- [ ] Quá khiêm tốn :: Khiêm tốn là khi đúng nhiều hơn mức nó nói.
:::
