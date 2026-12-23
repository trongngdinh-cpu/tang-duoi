---
title: LoRA, fine-tune trên một GPU nhỏ
phase: 7
order: 14
summary: Đóng băng cả mô hình, chỉ học một phần cộng thêm bé xíu. Vì sao vài phần trăm tham số lại đủ.
pattern: sửa bằng một ma trận hạng thấp
needs: [instruct, giam-chieu]
mainTask: lora
lab:
  id: lora
  title: Hạng thấp gần đúng tới đâu
  text: Dựng lại một ma trận từ vài cặp vector, xem sai số giảm dần.
videos:
  - "PXWYUTMt-AU | LoRA: Low-Rank Adaptation of Large Language Models - Explained visually + PyTorch code from scratch | Umar Jamil | Cả video | Từ hạng của ma trận tới code LoRA tự viết. | Vì sao ma trận B khởi tạo bằng 0?"
sources:
  - "LoRA, Low-Rank Adaptation of Large Language Models | https://arxiv.org/abs/2106.09685 | Bài báo gốc"
  - "QLoRA, Efficient Finetuning of Quantized LLMs | https://arxiv.org/abs/2305.14314 | LoRA trên mô hình đã nén 4 bit"
---

# 1. Bài toán chỗ chứa
> Model 7 tỉ tham số. GPU của bạn 24 GB.

:::hoi doan-1 tay
Nhắc bài Train nhanh. Fine-tune toàn bộ bằng Adam (trọng số 16 bit) cần bao nhiêu?
- [ ] 14 GB, vừa đẹp :: Đó là chỉ để chạy.
- [x] Hơn 100 GB :: Trọng số, gradient, hai trung bình của Adam. Nhưng nếu 99% trọng số **đứng yên** thì chúng không cần gradient, không cần Adam.
- [ ] 28 GB :: Còn thiếu phần của Adam.
:::

:::hoi nhac-1 tay
Nhắc bài Giảm chiều. Ma trận 1 000 × 1 000 hạng 8 viết được bằng bao nhiêu con số?
- [ ] 1 triệu :: Đó là khi viết đủ từng ô.
- [x] 16 nghìn :: Một ma trận 1 000 × 8 nhân một ma trận 8 × 1 000.
- [ ] 64 :: Đó là 8 × 8.
:::

# 2. Dán giấy ghi chú lên sách
> Sách giáo khoa 1 000 trang. Thầy không in lại, chỉ phát thêm một tờ đính chính.

Muốn dạy môn khác? Gỡ tờ này, dán tờ khác. Quyển sách gốc còn nguyên. Mười lớp học dùng chung một quyển sách, mỗi lớp một tờ giấy nhỏ.

Vì sao một tờ giấy là đủ? Vì model **đã biết** gần hết. Việc mới chỉ cần đổi vài thói quen, không cần học lại cách đọc.

# 3. Một phép cộng
> Trọng số gốc đứng yên, chỉ học A và B.

## Vấn đề

Fine-tune toàn bộ model 7 tỉ tham số thì phải giữ trọng số, gradient, và hai con số của Adam cho mỗi tham số. Khoảng 16 byte mỗi tham số, tức là **112 GB**. GPU cá nhân có 8 tới 24 GB.

LoRA đóng băng toàn bộ trọng số gốc, chỉ học một phần sửa rất nhỏ đặt bên cạnh.

## Hạng thấp là gì, tính tay một lần

**Hạng** (*rank*) của ma trận là số hướng thật sự độc lập trong nó. Ma trận sau có 9 số nhưng chỉ có hạng 1, vì mọi hàng đều là bội của $(1, 2, 3)$:

$$
\begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 3 & 6 & 9 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix} \begin{bmatrix} 1 & 2 & 3 \end{bmatrix}
$$

Cất 6 số thay vì 9. Với ma trận 4096 × 4096 mà hạng chỉ 16 thì cất 131 nghìn số thay vì 16,8 triệu.

:::chay hang_thap.py
import numpy as np
r = np.random.default_rng(0)
B, A = r.normal(size=(1000, 8)), r.normal(size=(8, 1000))  #: Hai ma trận mỏng.
D = B @ A  #: Nhân lại thành ma trận to 1000 × 1000.
print("số ô:", D.size, "| số phải cất:", A.size + B.size, "| hạng:", np.linalg.matrix_rank(D))  #: Một triệu ô, cất 16 nghìn số.
x = r.normal(size=(1, 1000))
print("hai đường ra như nhau:", np.allclose(x @ D, (x @ B) @ A))  #: Không cần dựng ma trận to: nhân lần lượt với hai ma trận mỏng rẻ hơn nhiều.
:::


$$
y = x W + \frac{\alpha}{r} \, x A^\top B^\top
$$

$W$ là trọng số gốc, bị đóng băng. $A$ và $B$ là hai ma trận mỏng, chỉ chúng được train. $r$ là hạng, $\alpha$ là một con số tự chọn để chỉnh phần thêm vào mạnh hay nhẹ. $W$ là $(d, d)$, $A$ là $(r, d)$, $B$ là $(d, r)$, với $r$ thường từ 8 tới 64.

- Tham số học: $2 d r$ thay vì $d^2$. Với $d = 4096$, $r = 16$: 131 nghìn thay vì 16,8 triệu.
- **B bắt đầu bằng 0**, nên lúc đầu model y hệt bản gốc. A ngẫu nhiên, vì nếu cả hai bằng 0 thì gradient cũng bằng 0 mãi mãi.
- $\alpha / r$ giữ cho độ lớn không đổi khi thử các $r$ khác nhau.

**Gộp lại khi dùng**: tính $W + \frac{\alpha}{r} (BA)^\top$ một lần rồi bỏ A, B đi. Chạy nhanh y như model gốc.

**QLoRA**: trọng số gốc nén còn 4 bit (bài sau), chỉ A và B giữ độ chính xác cao. Model 7 tỉ tham số khi đó còn khoảng 4 GB, fine-tune được trên GPU miễn phí của Colab.

**Chọn cách nào?**

| Tình huống | Nên |
| --- | --- |
| Cần kiến thức mới, hay thay đổi | RAG, Phase 10. Đừng fine-tune |
| Cần giọng văn, định dạng ổn định | LoRA |
| Prompt tốt đã đủ | Không làm gì thêm |
| Ngôn ngữ mới, lĩnh vực rất lạ | Fine-tune toàn bộ, nhiều dữ liệu |

:::hoi vi-sao tay
Fine-tune để model "nhớ" nội quy công ty. Vì sao thường là ý tồi?
- [x] Nó học được giọng văn của nội quy, còn chi tiết thì nhớ lẫn lộn mà vẫn nói rất tự tin. Nội quy đổi thì phải train lại :: Kiến thức cần chính xác và hay đổi thì đưa vào prompt lúc hỏi. Fine-tune hợp với **cách làm**, không hợp với **dữ kiện**.
- [ ] LoRA không học được chữ :: Học được, nhưng không đáng tin về chi tiết.
- [ ] Nội quy quá ngắn. Phải viết thêm cho đủ vài nghìn trang thì LoRA mới có đủ dữ liệu để nhớ, còn ít hơn thế thì loss không giảm được :: Ngắn thì càng nên để thẳng vào prompt.
:::

# 4. Bao nhiêu cặp vector là đủ
> Phần cần sửa ΔW là một ma trận 6 × 6. Dựng lại nó từ từng hạng một.

:::thuat
## Xấp xỉ hạng thấp
goi: dung_lai(loai)
nhap: loai = "có quy luật" :: Loại ma trận: có quy luật, hoặc ngẫu nhiên
mau: Ngẫu nhiên hoàn toàn | loai="ngẫu nhiên"
kiem: loai in ("có quy luật", "ngẫu nhiên") :: Gõ đúng một trong hai: có quy luật, ngẫu nhiên.
ve: nhiet [[round(float(v), 1) for v in h] for h in dW] | ten=ΔW cần học
ve: nhiet [[round(float(v), 1) for v in h] for h in gan] | ten=Dựng lại từ r cặp vector
ve: duong {"sai số còn lại (%)": sai} | ten=Theo số hạng r
bien: r, so_tham_so
---
import numpy as np
#%%
def dung_lai(loai):
    rng = np.random.default_rng(1)
    dW = np.outer([3, 2, 1, 0, -1, -2], [1, 1, 0, 0, -1, -1]) + np.outer([1, -1, 1, -1, 1, -1], [2, 0, 1, 0, 2, 0]) + rng.normal(0, .15, (6, 6))
    if loai == "ngẫu nhiên":
        dW = rng.normal(0, 2, (6, 6))
    gan, sai, r, so_tham_so = np.zeros((6, 6)), [100], 0, 0
    U, S, Vt = np.linalg.svd(dW)
    for r in range(1, 6):  #= Thêm từng hạng một, quan trọng nhất trước
        gan = gan + S[r - 1] * np.outer(U[:, r - 1], Vt[r - 1])  #= Cộng thêm một cặp vector  #: Hạng {r}: cộng thêm một tích ngoài, trọng số {S[r - 1]:.1f}.
        so_tham_so = 12 * r
        sai.append(round(float(100 * np.linalg.norm(dW - gan) / np.linalg.norm(dW)), 1))  #= Đo phần còn thiếu  #: {so_tham_so} con số thay cho 36, sai số còn {sai[-1]}%.
    return sai[2]  #: Với hạng 2, sai số {sai[2]}%. {"Thay đổi có quy luật thì vài hạng là đủ." if sai[2] < 15 else "Ngẫu nhiên thì phải gần đủ hạng mới dựng lại được."}
:::

LoRA đặt cược rằng phần cần sửa thuộc loại thứ nhất. Thực tế cho thấy với đa số việc fine-tune, cược này thắng.

# 5. Tự code: lớp LoRA
> Xuôi, ngược, gộp, tháo.

:::code lora
:::

# 6. Trong AI: dạy mini GPT viết ngược
> Mô hình nền học thơ Kiều. Dạy nó viết các tiếng theo thứ tự ngược, so bốn cách.

:::notebook lora
:::

Kết quả đã chạy, 300 bước mỗi cách:

| Cách | Tham số học | Loss việc mới | Loss việc cũ |
| --- | --- | --- | --- |
| Không làm gì | 0 | 2,01 | 1,62 |
| LoRA hạng 2 | 6 144 | 1,70 | 1,86 |
| LoRA hạng 8 | 24 576 | 1,65 | 1,89 |
| Toàn bộ | 239 136 | 1,61 | 2,06 |

Hạng 2 với 2,6% số tham số đã đi được hơn ba phần tư quãng đường. Cột cuối là cái giá: học việc mới thì quên việc cũ, và fine-tune toàn bộ quên nhiều nhất.

# 7. Lỗi hay gặp
> Lỗi im lặng, như thường lệ.

:::hoi loi-1
Khởi tạo cả A và B bằng 0. In ra gì?
```
import numpy as np
A, B = np.zeros((2, 4)), np.zeros((4, 2))
x, G = np.ones((3, 4)), np.ones((3, 4))      # đầu vào và gradient theo đầu ra
dB, dA = G.T @ (x @ A.T), (G @ B).T @ x
print(np.abs(dA).sum(), np.abs(dB).sum())
```
- [x] 0.0 0.0 :: Gradient của mỗi bên nhân với bên kia. Cả hai bằng 0 thì không bao giờ nhúc nhích. Chỉ một bên được bằng 0.
- [ ] 24.0 24.0 :: Có nhân với A và B đang bằng 0.
- [ ] 0.0 24.0 :: Đó là khi A ngẫu nhiên, B bằng 0.
:::

:::hoi loi-2 tay
Train LoRA mà loss không giảm chút nào. Kiểm tra gì trước?
- [ ] Tăng hạng lên 256, vì hạng nhỏ quá thì hai ma trận gầy không đủ sức học được gì :: Hạng 2 cũng phải giảm được chút ít.
- [x] In số tham số có `requires_grad`, và optimizer có nhận đúng chúng không :: Hay gặp: đóng băng **sau khi** gắn LoRA nên đóng băng luôn A và B.
- [ ] Đổi dữ liệu :: Chưa vội.
:::

# 8. Bài tập
> Bài cuối phục vụ nhiều khách hàng trên một mô hình.

:::baitap tham-so-lora hang-can-thiet nhieu-lora
:::

## Làm thêm trên máy: PyTorch thật

Trình duyệt không chạy được PyTorch, nên bài này làm trên máy bạn hoặc trên Colab, không cần GPU. Bạn viết LoRA bọc quanh `nn.Linear`, gắn vào model có sẵn và gộp lại.

1. Tải repo về: `git clone https://github.com/trongngdinh-cpu/tang-duoi`, rồi vào thư mục `bai-tap-pytorch`.
2. Cài: `pip install torch pytest numpy`.
3. Mở [bt06_lora.py](https://github.com/trongngdinh-cpu/tang-duoi/blob/main/bai-tap-pytorch/bt06_lora.py), thay từng chỗ `raise NotImplementedError`.
4. Chấm: `pytest tests/test_bt06.py -q`. Test đỏ sẽ nói sai ở đâu bằng tiếng Việt.

Lời giải nằm ở thư mục `loi_giai`. Thử thật ít nhất hai lần rồi hãy mở.

# 9. Kiểm tra
> Nhớ tờ đính chính dán trên sách.

:::giaithich giai-thich
LoRA fine-tune mô hình lớn bằng cách nào mà tốn ít bộ nhớ vậy?
- Trọng số gốc bị đóng băng nên không cần gradient và trạng thái Adam.
- Mỗi lớp thêm hai ma trận nhỏ A và B, tích của chúng là phần sửa hạng thấp.
- B bắt đầu bằng 0 nên lúc đầu mô hình giữ nguyên hành vi.
- Train xong có thể gộp vào trọng số gốc, hoặc tháo ra thay tờ khác.
:::

:::hoi kt-1 tay
Lớp 1 024 × 1 024, LoRA hạng 4. Bao nhiêu tham số học?
- [x] 8 192 :: 2 × 1 024 × 4.
- [ ] 4 096 :: Còn thiếu một trong hai ma trận.
- [ ] 1 048 576 :: Đó là cả lớp gốc.
:::
