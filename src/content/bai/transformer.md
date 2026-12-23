---
title: Khối Transformer
phase: 7
order: 8
summary: Attention, MLP, đường tắt, chuẩn hóa. Ghép bốn món đã học thành khối xây của mọi LLM.
pattern: trao đổi giữa các token, rồi mỗi token tự suy nghĩ
needs: [vi-tri, residual]
mainTask: khoi-transformer
lab:
  id: transformer
  title: Một token đi qua khối
  text: Đường chính chạy thẳng, hai nhánh cộng thêm phần của mình.
videos:
  - "wjZofJX0v4M | Transformers, the tech behind LLMs - Deep Learning Chapter 5 | 3Blue1Brown | Cả video | Bức tranh toàn cảnh từ token tới xác suất. | Vector cuối cùng chứa thông tin gì?"
  - "9-Jl0dxWQs8 | How might LLMs store facts - Deep Learning Chapter 7 | 3Blue1Brown | Cả video | MLP không phải phần phụ, kiến thức nằm ở đó. | Vì sao MLP phình ra gấp 4 rồi thu lại?"
sources:
  - "Attention Is All You Need | https://arxiv.org/abs/1706.03762 | Kiến trúc gốc, encoder và decoder"
  - "Language Models are Unsupervised Multitask Learners | https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf | GPT-2, bản chỉ có decoder"
  - "GLU Variants Improve Transformer | https://arxiv.org/abs/2002.05202 | SwiGLU, MLP trong LLM ngày nay"
---

# 1. Họp rồi làm việc riêng
> Cả ngày chỉ họp thì không ai làm được gì.

:::hoi doan-1 tay
Attention chỉ lấy **trung bình có trọng số** của các vector. Chồng 100 lớp attention, không thêm gì khác, thì được gì?
- [ ] Model rất mạnh, vì mỗi lớp nhìn được xa hơn lớp trước :: Trung bình của trung bình.
- [x] Mọi vector dần giống hệt nhau :: Trộn mãi thì thành một màu. Cần thêm chỗ để **mỗi token tự xử lý** những gì vừa nghe, và đường tắt để không quên mình là ai.
- [ ] Vẫn như một lớp :: Có softmax nên không gộp gọn được, nhưng cũng không khá hơn mấy.
:::

:::hoi nhac-1 tay
Nhắc bài Đường tắt. Pre-norm nghĩa là chuẩn hóa đặt ở đâu?
- [x] Trong nhánh, trước attention và trước MLP :: Đường chính không bị ai đụng vào từ đầu tới cuối.
- [ ] Trên đường chính, sau phép cộng :: Đó là post-norm, bản gốc năm 2017.
- [ ] Chỉ ở lớp cuối :: Có thêm một lần ở cuối, nhưng mỗi khối cũng có hai lần.
:::

# 2. Một ngày ở công ty
> Sáng họp nhóm, chiều về bàn làm việc, tối ghi vào cùng một cuốn sổ.

- **Attention là buổi họp**: các token trao đổi thông tin với nhau.
- **MLP là làm việc riêng**: mỗi token một mình ngẫm lại những gì vừa nghe. Không nói chuyện với ai.
- **Đường tắt là cuốn sổ**: không xé trang cũ, chỉ ghi thêm.
- **Chuẩn hóa** là đọc sổ bằng cỡ chữ vừa mắt, dù bên trong ghi to hay nhỏ.

Hết ngày thứ 32 thì cuốn sổ đủ thông tin để đoán từ tiếp theo.

Xem các tensor đi qua một khối, đoán shape trước khi bấm:

:::khung TensorGPT
:::

# 3. Hai dòng
> Toàn bộ khối Transformer.

## Bạn đã có đủ mảnh ghép

| Mảnh | Bài đã học | Việc của nó trong khối |
|---|---|---|
| Embedding | Phase 6 | Đổi token thành vector |
| RoPE | bài trước | Cho biết ai đứng trước ai |
| Attention nhiều đầu | hai bài trước | Các token trao đổi thông tin |
| MLP | Phase 6 | Từng token tự xử lý |
| Đường tắt | Phase 6 | Giữ bản gốc, cứu gradient |
| Chuẩn hóa | Phase 6 | Giữ tín hiệu đúng cỡ |

Khối Transformer không có gì mới, chỉ là cách ghép.

**Vì sao cần cả attention lẫn MLP?** Attention chỉ **lấy trung bình** các value, là phép tuyến tính theo value. Nó gom thông tin về nhưng không "suy ra" gì từ đó. MLP có hàm kích hoạt nên mới tính được những thứ kiểu "nếu có A và không có B thì C". Người ta cũng thấy nhiều kiến thức sự thật nằm trong trọng số của MLP.

**Shape không bao giờ đổi**: vào khối là $(T, d)$, ra khối vẫn là $(T, d)$. Vì vậy muốn model mạnh hơn thì cứ chồng thêm khối.


$$
x = x + \text{Attention}(\text{norm}(x))
$$

$$
x = x + \text{MLP}(\text{norm}(x)) \qquad \text{MLP}(z) = \phi(z W_1) W_2
$$

Dấu bằng ở đây là gán lại, như trong Python: lấy $x$ cũ cộng thêm phần mới. $T$ là số token, $d$ là số chiều của mỗi vector, $\phi$ là hàm kích hoạt như GELU. $W_1$ và $W_2$ là hai ma trận trọng số của MLP. $W_1$ phình ra gấp 4, $W_2$ thu lại. Vào $(T, d)$, ra $(T, d)$, nên xếp chồng bao nhiêu khối cũng được.

**Tham số của một khối**, bỏ qua số lẻ: attention $4d^2$, MLP $8d^2$. Hai phần ba nằm ở MLP. Cả model có $L$ khối:

$$
\text{tham số} \approx 12 L d^2 + V d
$$

$V$ là số token trong bảng từ. GPT-2 nhỏ: 12 khối, $d = 768$: $12 \cdot 12 \cdot 768^2 \approx 85$ triệu, cộng bảng từ 38,6 triệu, ra khoảng 124 triệu. Khớp với con số thật.

**Encoder và decoder:**

| | Mặt nạ | Dùng để | Ví dụ |
| --- | --- | --- | --- |
| Encoder | không che, nhìn hai phía | hiểu, phân loại, embedding | BERT |
| Decoder | che tương lai | sinh văn bản | GPT, Llama, Claude |
| Cả hai | decoder nhìn sang encoder | dịch | Transformer gốc, T5 |

**So với bản 2017**, một khối trong LLM ngày nay thường đổi: RMSNorm thay LayerNorm, RoPE thay sóng sin, SwiGLU thay ReLU, grouped-query thay multi-head, bỏ độ lệch. Bộ khung thì y nguyên.

:::hoi vi-sao tay
Lớp cuối của GPT dùng lại bảng embedding (weight tying). Vì sao hợp lý?
- [ ] Chỉ để tiết kiệm tham số :: Tiết kiệm là một lợi ích, còn một lý do sâu hơn.
- [x] Đầu vào đổi từ thành vector, đầu ra hỏi "vector này giống từ nào nhất": cùng một không gian :: Dot product với từng hàng của bảng chính là câu hỏi đó. Model lớn thì thường tách riêng hai bảng.
- [ ] Vì hai bảng bắt buộc phải cùng shape, nên dùng lại một bảng thì code ngắn hơn và không bao giờ bị lỗi kích thước :: Cùng shape không có nghĩa là phải dùng chung.
:::

# 4. Một token, hai nhánh
> Token hai chiều đi qua ba khối. Đường tắt giữ lại phần gốc.

:::thuat khoa=khoi-transformer
## Cuốn sổ được ghi thêm
goi: di_qua(x, tat)
nhap: x = [[2, 0], [0, 1], [1, 1]] :: Ba token, mỗi token hai số
nhap: tat = 1 :: Có đường tắt không (1 có, 0 không)
mau: Bỏ đường tắt, mọi token giống nhau dần | tat=0
kiem: 2 <= len(x) <= 4 and all(len(v) == 2 and max(map(abs, v)) <= 3 for v in x) and tat in (0, 1) :: 2 tới 4 token, mỗi token hai số tới 3.
ve: mui [[v[0], v[1], f"token {k}"] for k, v in enumerate(x)] | khung=7 | sang=[i] if i is not None else [] | ten=Vector của các token
ve: duong {"độ giống nhau": giong} | ten=Cosine trung bình giữa các token, 1 là giống hệt
bien: khoi, phan
---
from math import exp, hypot
#%%
def di_qua(x, tat):
    x, khoi, i, phan, T = [list(map(float, v)) for v in x], 0, None, "bắt đầu", len(x)
    cos = lambda: round(sum((x[a][0] * x[b][0] + x[a][1] * x[b][1]) / max(1e-9, hypot(*x[a]) * hypot(*x[b])) for a in range(T) for b in range(a)) / (T * (T - 1) / 2), 3)
    giong = [cos()]
    for khoi in range(1, 4):  #= Qua từng khối
        n = [[c / max(1e-9, hypot(*v)) for c in v] for v in x]
        tron = []
        for i in range(T):
            e = [exp(1.5 * (n[i][0] * n[j][0] + n[i][1] * n[j][1])) for j in range(T)]
            tron.append([sum(w * n[j][c] for j, w in enumerate(e)) / sum(e) for c in (0, 1)])
        phan, i = "attention", None
        x = [[round(tat * a + b, 2) for a, b in zip(v, t)] for v, t in zip(x, tron)]
        giong.append(cos())  #= Họp: mỗi token cộng thêm trung bình có trọng số của các token  #: Khối {khoi}, attention: {"cộng thêm" if tat else "THAY bằng"} phần trộn. Các token giờ giống nhau {giong[-1]}.
        n = [[c / max(1e-9, hypot(*v)) for c in v] for v in x]
        f = [[max(0, 0.9 * a - 0.3 * b), max(0, 0.9 * b - 0.3 * a)] for a, b in n]
        phan = "MLP"
        x = [[round(tat * a + b, 2) for a, b in zip(v, t)] for v, t in zip(x, f)]
        giong.append(cos())  #= Làm việc riêng: mỗi token cộng thêm kết quả của chính nó  #: Khối {khoi}, MLP: mỗi token tự xử lý, không nhìn ai. Độ giống nhau {giong[-1]}.
    return x  #: {"Đường tắt giữ được phần riêng của từng token." if tat else "Không có đường tắt, thông tin ban đầu bị ghi đè."}
:::

# 5. Tự code: một khối hoàn chỉnh
> Ghép những gì bạn đã viết ở ba bài trước.

:::code khoi-transformer
:::

# 6. Trong AI: đếm tham số của LLM thật
> Công thức một dòng, so với con số công bố.

:::chay dem_llm.py
def dem(V, d, L, h, hk, mlp, chung, hai_nhanh):  #: `V` số token, `d` số chiều, `L` số khối, `h` số đầu query, `hk` số đầu key và value.
    dk = d // h
    attn = d * h * dk  #: W_Q
    attn += 2 * d * hk * dk  #: W_K và W_V. Ít đầu hơn thì nhẹ hơn: đó là grouped-query.
    attn += h * dk * d  #: W_O
    m = (3 if hai_nhanh else 2) * d * mlp  #: MLP thường có 2 ma trận. SwiGLU của Llama có 3.
    bang_tu = V * d * (1 if chung else 2)  #: Dùng chung bảng từ cho đầu vào và lớp cuối thì chỉ tính một lần.
    return L * (attn + m) + bang_tu
model = [  #: Tên, cấu hình lấy từ bài báo, và số tham số được công bố.
    ("GPT-2 nhỏ", dict(V=50257, d=768, L=12, h=12, hk=12, mlp=3072, chung=True, hai_nhanh=False), 124e6),
    ("GPT-2 XL", dict(V=50257, d=1600, L=48, h=25, hk=25, mlp=6400, chung=True, hai_nhanh=False), 1.558e9),
    ("Llama 2 7B", dict(V=32000, d=4096, L=32, h=32, hk=32, mlp=11008, chung=False, hai_nhanh=True), 6.74e9),
    ("Llama 3 8B", dict(V=128256, d=4096, L=32, h=32, hk=8, mlp=14336, chung=False, hai_nhanh=True), 8.03e9),
]
for ten, cau_hinh, that in model:
    n = dem(**cau_hinh)
    print(f"{ten:11} tính ra {n / 1e9:6.3f} tỉ, công bố {that / 1e9:6.3f} tỉ, lệch {abs(n / that - 1):.1%}")  #: Lệch chút ít vì bỏ qua độ lệch, chuẩn hóa và bảng vị trí.
:::

# 7. Lỗi hay gặp
> Ghép sai thứ tự thì vẫn chạy.

:::hoi loi-1 tay
Quên chuẩn hóa cuối cùng trước lớp ra. Triệu chứng?
- [ ] Báo lỗi shape ở lớp ra, vì lớp đó chỉ nhận vector đã chuẩn hóa về độ dài 1 :: Shape không đổi.
- [x] Loss lúc đầu rất cao và train kém ổn định, nhất là khi nhiều khối :: Đường chính được cộng dồn qua mọi khối nên độ lớn tăng dần. Lớp ra cần một đầu vào cỡ chuẩn.
- [ ] Không khác gì :: Với 1, 2 khối thì khó thấy, với 32 khối thì thấy ngay.
:::

:::hoi loi-2
Tái sử dụng cùng một khối thay vì tạo L khối. In ra gì?
```
class Khoi:
    def __init__(self): self.w = 0
ds = [Khoi()] * 3
ds[0].w = 5
print([k.w for k in ds], len({id(k) for k in ds}))
```
- [ ] [5, 0, 0] 3 :: `[x] * 3` lặp lại **cùng một** đối tượng.
- [x] [5, 5, 5] 1 :: Ba khối dùng chung trọng số, model 3 khối mà chỉ có tham số của một. Phải viết `[Khoi() for _ in range(3)]`.
- [ ] [5, 5, 5] 3 :: Chỉ có một id.
:::

# 8. Bài tập
> Bài cuối là SwiGLU, loại MLP trong hầu hết LLM mở.

:::baitap mlp-tung-token dem-tham-so-gpt swiglu
:::

## Làm thêm trên máy: PyTorch thật

Trình duyệt không chạy được PyTorch, nên bài này làm trên máy bạn hoặc trên Colab, không cần GPU. Bạn viết khối Transformer kiểu GPT, có test phát hiện nhìn trộm tương lai.

1. Tải repo về: `git clone https://github.com/trongngdinh-cpu/tang-duoi`, rồi vào thư mục `bai-tap-pytorch`.
2. Cài: `pip install torch pytest numpy`.
3. Mở [bt05_transformer.py](https://github.com/trongngdinh-cpu/tang-duoi/blob/main/bai-tap-pytorch/bt05_transformer.py), thay từng chỗ `raise NotImplementedError`.
4. Chấm: `pytest tests/test_bt05.py -q`. Test đỏ sẽ nói sai ở đâu bằng tiếng Việt.

Lời giải nằm ở thư mục `loi_giai`. Thử thật ít nhất hai lần rồi hãy mở.

# 9. Kiểm tra
> Nhớ một ngày ở công ty.

:::giaithich giai-thich
Một khối Transformer gồm những gì? Mỗi phần làm nhiệm vụ gì?
- Attention cho các token trao đổi thông tin với nhau.
- MLP xử lý từng token riêng lẻ, chiếm phần lớn tham số.
- Đường tắt cộng kết quả vào vector cũ nên không mất thông tin và gradient đi thông suốt.
- Chuẩn hóa trước mỗi phần để con số luôn ở cỡ vừa phải.
- Đầu ra cùng shape với đầu vào nên xếp chồng được nhiều khối.
:::

:::hoi kt-1 tay
Tăng d gấp đôi, giữ số khối. Tham số tăng khoảng mấy lần?
- [ ] 2 :: Mỗi ma trận có hai chiều đều tăng.
- [x] 4 :: 12 L d². Muốn tăng tuyến tính thì thêm khối.
- [ ] 8 :: Chỉ bậc hai theo d.
:::
