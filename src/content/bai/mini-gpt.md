---
title: Mini GPT từ đầu tới cuối
phase: 7
order: 9
summary: Ghép mọi thứ thành một GPT biết làm thơ. Mô hình thật, train trên Truyện Kiều, chạy ngay trong trang này.
pattern: tokenizer, embedding, L khối, logits, rút một token, lặp lại
needs: [transformer, bpe, training-loop]
mainTask: gpt-xuoi
lab:
  id: mini-gpt
  title: Vòng lặp sinh chữ
  text: Đưa cả câu vào, lấy phân phối ở vị trí cuối, rút một token, nối vào, lặp lại.
videos:
  - "kCc8FmEb1nY | Let's build GPT - from scratch, in code, spelled out. | Andrej Karpathy | Xem sau khi nộp bài 5. Dài 2 giờ, chia làm hai buổi | Xây đúng thứ bạn vừa xây, gõ từng dòng và giải thích. | Vì sao một câu dài T cho ra T bài tập?"
  - "l8pRSuU81PU | Let's reproduce GPT-2 (124M) | Andrej Karpathy | Khi đã xong cả phase, dành một ngày cuối tuần | Từ mini GPT tới GPT-2 thật, có đủ các mẹo tăng tốc. | Phần nào làm train nhanh lên nhiều nhất?"
sources:
  - "nanoGPT | https://github.com/karpathy/nanoGPT | Bản GPT gọn, đọc được trong một buổi tối"
  - "Truyện Kiều, bản số hóa | https://github.com/duyet/truyenkieu-word2vec | Dữ liệu train của minh họa"
---

# 1. Một câu, bao nhiêu bài tập
> Cho model một câu 6 từ. Nó học được mấy lần đoán?

:::hoi doan-1 tay
"trăm năm trong cõi người ta" cho ra bao nhiêu bài tập "đoán từ tiếp theo"?
- [ ] 1, đoán từ cuối :: Ở mỗi vị trí model đều đoán được.
- [x] 5, một bài cho mỗi vị trí, tính trong cùng một lượt :: Nhờ mặt nạ nhân quả, vị trí nào cũng chỉ thấy phần trước nó. Một câu 1 000 token là 999 bài tập chỉ với một lượt xuôi. Đây là một lý do Transformer train hiệu quả.
- [ ] 15, vì ghép mọi cặp từ trong câu với nhau thì ra 15 cặp :: Mỗi vị trí chỉ đoán một từ kế tiếp.
:::

:::hoi nhac-1 tay
Nhắc bài N-gram. Bảng 95 ký tự, model chưa học gì. Loss phải khoảng bao nhiêu?
- [x] 4,55 :: ln 95. In ra số khác xa thì khởi tạo có vấn đề.
- [ ] 0,01 :: Đó là 1/95.
- [ ] 95 :: Đó là perplexity.
:::

# 2. Gặp nó trước đã
> Mô hình dưới đây có 350 nghìn tham số, nhỏ hơn các LLM lớn hàng triệu lần. Cùng một thuật toán.

:::khung KieuSinh
:::

Thử: xóa hết rồi gõ một chữ `t`. Nhìn cột xác suất: nó biết sau `t` hay là `h`, `r`, nguyên âm. Rồi gõ một dòng 6 tiếng, xuống dòng, cho nó viết tiếp. Đo trên 40 câu mở đầu, 28 lần nó tự viết đúng dòng 8 tiếng.

Không ai dạy nó tiếng Việt, luật thơ hay chính tả. Nó chỉ được bảo một việc: **đoán ký tự tiếp theo**.

# 3. Toàn bộ GPT trong sáu dòng
> Mỗi dòng là một bài bạn đã học.

## Từ vựng

- **Logits**: điểm thô cho từng token trong bảng từ, trước khi qua softmax.
- **Context window**: số token tối đa mà model nhìn được một lúc.
- **Autoregressive**: tự lấy đầu ra của mình làm đầu vào cho bước sau.

## Một câu cho nhiều bài học

Train với câu "tôi đi học" không phải là một ví dụ mà là **nhiều** ví dụ cùng lúc:

| Model thấy | Phải đoán |
|---|---|
| tôi | đi |
| tôi đi | học |
| tôi đi học | (hết câu) |

Nhờ mặt nạ nhân quả, cả ba dòng được tính trong **một** lượt xuôi. Vì vậy đáp án chỉ là chính câu đó dời đi một chỗ:

:::chay doi_mot_cho.py
chu = "tôi đi học nhé".split()
vao, dap = chu[:-1], chu[1:]  #: Đầu vào bỏ token cuối, đáp án bỏ token đầu.
for i in range(len(vao)):
    print(vao[:i + 1], "→", dap[i])  #: Mỗi vị trí là một ví dụ. Câu 1000 token cho 999 ví dụ.
:::

Đây là lý do LLM học được từ văn bản thường, không cần ai dán nhãn: đáp án nằm sẵn trong câu. Người ta gọi là *self-supervised learning*.


```python
x = bang_tu[ids] + bang_vi_tri[:T]     # embedding và vị trí
for khoi in cac_khoi:
    x = x + chu_y(norm(x))             # trao đổi
    x = x + mlp(norm(x))               # tự suy nghĩ
logits = norm(x) @ bang_tu.T           # giống từ nào nhất
p = softmax(logits[-1] / nhiet_do)     # phân phối cho token kế tiếp
```

**Lúc train**: dùng logits ở **mọi** vị trí, so với chính câu đó dời đi một chỗ.

$$
L = -\frac{1}{T} \sum_{t=1}^{T} \log p(w_{t+1} \mid w_1 \dots w_t)
$$

**Lúc sinh chữ**: chỉ dùng logits ở vị trí **cuối**. Rút một token, nối vào câu, chạy lại từ đầu.

Khác biệt giữa mini GPT này và GPT-2 chỉ là các con số:

| | Mini | GPT-2 nhỏ | GPT-3 |
| --- | --- | --- | --- |
| Bảng từ | 95 ký tự | 50 257 | 50 257 |
| Chiều $d$ | 96 | 768 | 12 288 |
| Số khối | 3 | 12 | 96 |
| Context | 96 | 1 024 | 2 048 |
| Tham số | 350 nghìn | 124 triệu | 175 tỉ |
| Dữ liệu train | 104 nghìn ký tự | 40 GB | 300 tỉ token |

:::hoi vi-sao tay
Mini GPT này có 350 nghìn tham số mà chỉ có 96 nghìn ký tự để học. Nguy cơ lớn nhất?
- [ ] Underfit, vì 350 nghìn tham số là quá ít để hiểu được thơ :: Nó thừa sức.
- [x] Học thuộc lòng Truyện Kiều thay vì học tiếng Việt :: Nên cần dropout, weight decay, và giữ bản có loss val thấp nhất. LLM thật thì ngược lại: dữ liệu nhiều hơn tham số rất nhiều.
- [ ] Gradient nổ :: Có chuẩn hóa và đường tắt nên ít khi.
:::

# 4. Vòng lặp sinh chữ
> Thay GPT bằng một bảng nhỏ để nhìn rõ vòng lặp.

:::thuat
## Sinh từng token
goi: sinh(mo_dau, dai, T)
nhap: mo_dau = ["trăm"] :: Câu mở đầu
nhap: dai = 6 :: Số token muốn sinh
nhap: T = 3 :: Context tối đa của model
mau: Context chỉ có 1 | T=1
mau: Mở đầu khác | mo_dau=["chữ", "tài"]
kiem: 1 <= len(mo_dau) <= 5 and all(isinstance(t, str) for t in mo_dau) and 1 <= dai <= 10 and 1 <= T <= 6 :: Mở đầu tới 5 từ, sinh tối đa 10, context tới 6.
ve: hang cau | sang=list(range(max(0, len(cau) - T), len(cau))) | ten=Câu, phần sáng là những gì model còn nhìn thấy
ve: tu {t: f"{x:.0%}" for t, x in p} | sang=[moi] if moi else [] | ten=Phân phối ở vị trí cuối
bien: buoc, moi
---
import random
#%%
BANG = {("năm",): "trong", ("năm", "trong"): "cõi", ("trong",): "cõi lòng", ("trong", "cõi"): "người", ("cõi",): "người đời", ("người",): "ta xưa", ("ta",): "chữ trăm", ("chữ",): "tài mệnh", ("tài",): "chữ hoa", ("tài", "chữ"): "mệnh", ("mệnh",): "khéo", ("khéo",): "là", ("là",): "ghét", ("trăm",): "năm hoa"}
def model(canh):
    for n in range(len(canh)):
        if tuple(canh[n:]) in BANG:
            ds = BANG[tuple(canh[n:])].split()
            return [(t, w / sum(range(1, len(ds) + 1))) for t, w in zip(ds, range(len(ds), 0, -1))]
    return [("ta", 0.5), ("chữ", 0.5)]
def sinh(mo_dau, dai, T):
    cau, p, moi, buoc, r = list(mo_dau), [], None, 0, random.Random(7)
    for buoc in range(1, dai + 1):  #= Lặp cho tới khi đủ dài
        canh, moi = cau[-T:], None  #= Cắt lấy T token cuối  #: Bước {buoc}: đưa vào {canh}.{" Phần đầu câu đã bị quên." if len(cau) > T else ""}
        p = model(canh)  #= Chạy model, chỉ lấy phân phối ở vị trí cuối  #: Model trả về {len(p)} lựa chọn có xác suất khác 0.
        moi = r.choices([t for t, _ in p], [x for _, x in p])[0]  #= Rút một token  #: Rút được "{moi}".
        cau.append(moi)  #= Nối vào câu, rồi quay lại từ đầu  #: Câu giờ là "{" ".join(cau)}".
    return " ".join(cau)
:::

# 5. Tự code: chạy GPT bằng NumPy
> Trọng số thật cho sẵn, bạn viết lượt xuôi. Ra đúng logits là bạn đã hiểu GPT.

:::code gpt-xuoi
:::

# 6. Trong AI: train nó
> Đủ từ tokenizer tới làm thơ, khoảng 100 dòng PyTorch.

:::notebook mini-gpt
:::

# 7. Lỗi hay gặp
> Lỗi kinh điển của người tự viết GPT lần đầu.

:::hoi loi-1
Tạo bài tập từ một câu. In ra gì?
```
ids = [5, 8, 2, 9]
x, y = ids[:-1], ids[1:]
print(list(zip(x, y)))
```
- [x] [(5, 8), (8, 2), (2, 9)] :: Đáp án ở mỗi vị trí là token kế tiếp. Quên dời một chỗ (`y = x`) thì model học chép lại, loss về 0 mà không sinh được chữ nào.
- [ ] [(5, 5), (8, 8), (2, 2)] :: Đó là khi quên dời.
- [ ] [(8, 5), (2, 8), (9, 2)] :: Đó là đoán ngược về trước.
:::

:::hoi loi-2 tay
Sinh chữ thì cứ lặp "ta ta ta ta ta" mãi. Loss val vẫn tốt. Nguyên nhân thường gặp?
- [ ] Model hỏng hẳn, phải train lại từ đầu với dữ liệu khác :: Loss val tốt nên model không hỏng.
- [x] Luôn lấy token có xác suất cao nhất :: Lặp lại một lần thì xác suất lặp tiếp càng cao, thành vòng luẩn quẩn. Rút ngẫu nhiên có kiểm soát thì hết, đó là bài sau nữa.
- [ ] Context quá dài :: Context dài giúp tránh lặp thì có.
:::

# 8. Bài tập
> Bài cuối đo xem máy có thuộc luật thơ không.

:::baitap cua-so-train loss-lm luat-luc-bat
:::

# 9. Kiểm tra
> Giải thích cho người chưa biết gì về AI.

:::giaithich giai-thich
Từ lúc bạn gõ "trăm năm" tới lúc mini GPT hiện ra chữ tiếp theo, những gì đã xảy ra?
- Chữ được đổi thành số hiệu, mỗi số hiệu lấy ra một vector, cộng thông tin vị trí.
- Đi qua các khối: attention cho các token nhìn nhau, MLP xử lý từng token.
- Vector ở vị trí cuối so với mọi token trong bảng, softmax ra phân phối xác suất.
- Rút một token theo phân phối đó, nối vào câu và lặp lại từ đầu.
:::

:::hoi kt-1 tay
Batch 48 đoạn, mỗi đoạn 96 token, bảng 95 ký tự. Shape của logits?
- [x] (48, 96, 95) :: Mỗi đoạn, mỗi vị trí, một điểm cho mỗi ký tự.
- [ ] (48, 95) :: Đó là khi chỉ lấy vị trí cuối.
- [ ] (48, 96, 96) :: Đó là shape của bảng chú ý.
:::
