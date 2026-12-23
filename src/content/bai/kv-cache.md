---
title: KV cache và chạy LLM cho nhanh
phase: 7
order: 12
summary: Vì sao chữ đầu tiên chờ lâu còn các chữ sau chảy đều. Nhớ lại K và V, gộp người dùng, và đoán trước rồi kiểm tra.
pattern: đừng tính lại thứ đã tính
needs: [sampling, multi-head]
mainTask: kv-cache
lab:
  id: kv-cache
  title: Có cache và không cache
  text: Đếm số ô phải tính khi câu dài dần ra.
videos:
  - "80bIUggRJf4 | The KV Cache: Memory Usage in Transformers | Efficient NLP | Cả video | Vì sao cache nhanh, và nó ngốn bao nhiêu bộ nhớ. | Câu dài gấp đôi thì cache to gấp mấy?"
sources:
  - "Efficient Memory Management for LLM Serving with PagedAttention | https://arxiv.org/abs/2309.06180 | Bài báo vLLM"
  - "Fast Inference from Transformers via Speculative Decoding | https://arxiv.org/abs/2211.17192 | Giải mã suy đoán"
---

# 1. Chờ lâu rồi chảy đều
> Bạn dán một file dài, im lặng vài giây, rồi chữ tuôn ra liên tục.

:::hoi doan-1 tay
Trong vài giây im lặng đó, model làm gì?
- [ ] Suy nghĩ câu trả lời hoàn chỉnh rồi mới in ra :: Nó chưa biết từ thứ hai sẽ là gì.
- [x] Đọc cả prompt một lượt, tính K và V cho mọi token :: Gọi là *prefill*. Xong thì mỗi chữ mới chỉ cần tính cho **một** token. Prompt càng dài, chờ chữ đầu càng lâu.
- [ ] Chờ mạng :: Mạng chỉ mất vài chục mili giây.
:::

:::hoi nhac-1 tay
Nhắc bài Self-attention. Thêm một token vào cuối câu, K và V của các token cũ có đổi không (có mặt nạ nhân quả)?
- [x] Không đổi, ở mọi lớp :: Token cũ không nhìn thấy token mới. Vì vậy có thể cất đi dùng lại.
- [ ] Đổi hết :: Chỉ khi không có mặt nạ, như BERT.
- [ ] Chỉ đổi ở lớp cuối :: Lớp nào cũng nhân quả nên lớp nào cũng giữ nguyên.
:::

# 2. Đọc truyện dài kỳ
> Ra tập mới, bạn không đọc lại từ tập 1. Bạn nhớ những gì đã đọc.

Không có cache: mỗi lần viết thêm một chữ, đọc lại cả cuốn. Viết 1 000 chữ là đọc 1 000 lần.

Có cache: giữ một cuốn sổ ghi tóm tắt của từng chữ (K và V). Chữ mới chỉ việc hỏi (Q) và tra sổ.

Cái giá: cuốn sổ chiếm chỗ. Và nó dài ra theo từng chữ, cho từng người dùng.

# 3. Con số
> Đổi tính toán lấy bộ nhớ.

## Vì sao tính lại là phí

Đang có "tôi đi", sinh thêm "học". Muốn đoán từ kế tiếp phải tính attention cho "học", cần key và value của cả ba từ.

Nhưng key của "tôi" chỉ phụ thuộc vào "tôi" và **những từ đứng trước nó** (nhờ mặt nạ nhân quả). Thêm "học" vào cuối không làm key đó thay đổi. Vậy đã tính một lần ở bước trước thì cứ cất đi mà dùng lại.

| Bước | Không cache, phải tính | Có cache, phải tính |
|---|---|---|
| 1 | tôi | tôi |
| 2 | tôi, đi | đi |
| 3 | tôi, đi, học | học |
| Tổng | 6 | 3 |

100 token: 5050 so với 100. Model không có mặt nạ nhân quả thì không dùng được mẹo này.

Vì vậy phục vụ LLM có **hai pha** khác hẳn nhau: đọc prompt (*prefill*), xử lý mọi token cùng lúc nên nhanh, và sinh chữ (*decode*), từng token một nên chậm. Token đầu tiên ra lâu là do pha một, chữ chạy đều đều là pha hai.


Sinh $n$ token, không cache phải chạy qua $1 + 2 + \dots + n \approx n^2 / 2$ token. Có cache: $n$ token.

**Bộ nhớ** cho một người dùng, câu dài $T$:

$$
2 \cdot L \cdot h_k \cdot d_k \cdot T \cdot \text{byte}
$$

Số 2 vì có cả K và V, $h_k$ là số đầu key. Model 8 tỉ tham số ($L = 32$, $h_k = 8$, $d_k = 128$, 16 bit), câu 8 000 token: khoảng 1 GB **mỗi người**. Vì vậy mới có grouped-query attention.

**Ba kỹ thuật phục vụ nhiều người:**

1. **Continuous batching.** Người xong trước thì nhường chỗ ngay, không chờ cả nhóm.
2. **Prompt caching.** Nhiều yêu cầu chung phần đầu (system prompt, tài liệu) thì giữ lại K, V của phần đó. Nên để phần **không đổi ở đầu** prompt.
3. **Speculative decoding.** Model nhỏ đoán nhanh 5 chữ, model lớn kiểm tra cả 5 trong **một** lượt. Đúng tới đâu nhận tới đó. Kết quả có cùng phân phối như model lớn tự viết.

**Vì sao sinh chữ lại chậm?** Mỗi token phải đọc **toàn bộ** trọng số từ bộ nhớ GPU một lần. Model 16 GB, bộ nhớ đọc được 2 000 GB mỗi giây: tối đa 125 token mỗi giây cho một người, dù GPU tính nhanh cỡ nào. Nghẽn ở **băng thông bộ nhớ**, không phải ở phép tính. Gộp nhiều người vào một lượt đọc thì mới tận dụng được.

:::hoi vi-sao tay
Đặt ngày giờ hiện tại ở **đầu** system prompt làm chi phí tăng. Vì sao?
- [ ] Ngày giờ tốn nhiều token :: Chỉ vài token.
- [x] Phần đầu thay đổi mỗi phút nên mọi thứ phía sau không dùng lại cache được :: Cache chỉ khớp theo **tiền tố giống hệt**. Đặt ngày giờ xuống cuối thì phần dài phía trước được dùng lại.
- [ ] Model phải tính toán với ngày giờ ở mỗi token, nên câu càng dài thì càng tốn thêm nhiều phép tính :: Không khác gì chữ thường.
:::

# 4. Đếm ô phải tính
> Mỗi hàng là một bước sinh. Ô sáng là phải tính, ô mờ là lấy từ cache.

:::thuat khoa=kv-cache
## Sinh từng token
goi: sinh(n, cache)
nhap: n = 6 :: Số token
nhap: cache = 0 :: Có cache không (1 có, 0 không)
mau: Có cache | cache=1
kiem: 1 <= n <= 8 and cache in (0, 1) :: 1 tới 8 token.
do: n, cache = n, 0 | 1,2,3,4,5,6,7,8
ve: bang o | hang=[f"bước {k + 1}" for k in range(n)] | cot=[f"t{k}" for k in range(n)] | tu=moi | ten=K, V của từng token: T là tính, c là lấy lại
---
#%%
def sinh(n, cache):
    o, moi, tong = [["" for _ in range(n)] for _ in range(n)], [], 0
    for b in range(n):  #= Mỗi bước sinh thêm một token
        moi = []
        for t in range(b + 1):
            if cache and t < b:
                o[b][t] = "c"
            else:
                o[b][t] = "T"
                tong += 1  #+ token phải tính
                moi.append((b, t))
        moi = list(moi)  #= Tính K, V cho các token chưa có trong cache  #: Bước {b + 1}: tính {len(moi)} token, lấy lại {b + 1 - len(moi)}. Tổng tới giờ {tong}.
    return tong  #: {n} bước tốn {tong} lần tính. {"Tăng thẳng theo độ dài." if cache else f"Có cache thì chỉ {n}."}
:::

# 5. Tự code: attention có cache
> Phải ra đúng từng con số như khi tính cả câu.

:::code kv-cache
:::

# 6. Trong AI: đo tốc độ thật
> Một lớp attention, sinh 300 token, hai cách.

:::chay do_toc_do.py
import time
import numpy as np
r = np.random.default_rng(0)
d, n = 64, 300
W = r.normal(size=(3, d, d)) / d ** 0.5  #: Ba ma trận W_Q, W_K, W_V của một lớp attention.
X = r.normal(size=(n, d))  #: 300 token.
def sm(s):
    e = np.exp(s - s.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)
t = time.perf_counter()
a = []
for i in range(1, n + 1):  #: Không cache: mỗi bước tính lại Q, K, V cho **cả câu**.
    q, k, v = (X[:i] @ w for w in W)
    s = q @ k.T / 8
    s[np.triu_indices(i, 1)] = -np.inf
    a.append((sm(s) @ v)[-1])  #: Rồi chỉ dùng hàng cuối, vứt hết phần còn lại.
t1 = time.perf_counter() - t
t = time.perf_counter()
b = []
K, V = np.empty((n, d)), np.empty((n, d))  #: Cuốn sổ để ghi key và value.
for i in range(n):  #: Có cache: chỉ tính cho token mới.
    q, K[i], V[i] = (X[i] @ w for w in W)
    b.append(sm(K[:i + 1] @ q / 8) @ V[:i + 1])  #: Query mới so với mọi key đã ghi. Không cần mặt nạ, vì trong sổ chưa có tương lai.
t2 = time.perf_counter() - t
print(f"không cache {t1 * 1000:.0f} ms, có cache {t2 * 1000:.0f} ms, nhanh gấp {t1 / t2:.0f} lần, kết quả giống nhau: {np.allclose(a, b)}")
for ten, L, h, dk, T in (("GPT-2 nhỏ, 1 024", 12, 12, 64, 1024), ("8 tỉ, 8 nghìn", 32, 8, 128, 8192), ("70 tỉ, 128 nghìn", 80, 8, 128, 131072)):
    print(f"cache của {ten:17}: {2 * L * h * dk * T * 2 / 1e9:6.2f} GB mỗi người dùng")  #: Cái giá: bộ nhớ tăng đều theo độ dài câu.
:::

# 7. Lỗi hay gặp
> Cache sai thì chữ vẫn ra, chỉ là ngớ ngẩn dần.

:::hoi loi-1 tay
Dùng cache với RoPE. Chữ đầu đúng, các chữ sau càng lúc càng lạ. Nguyên nhân thường gặp?
- [x] Token mới bị đánh số vị trí 0 thay vì vị trí thật :: Mỗi lần chỉ đưa vào một token nên code tưởng nó là token đầu. Phải truyền `bat_dau` bằng độ dài cache, như bài RoPE.
- [ ] Cache hết chỗ :: Khi đó sẽ báo lỗi bộ nhớ.
- [ ] Nhiệt độ quá cao nên càng về sau càng chọn phải token lạ :: Nhiệt độ không tăng dần theo độ dài.
:::

:::hoi loi-2
Hai người dùng chung một cache. In ra gì?
```
mau = {"K": []}
a, b = dict(mau), dict(mau)
a["K"].append("bí mật của A")
print(b["K"])
```
- [ ] [] :: `dict(mau)` chỉ chép lớp ngoài, list bên trong vẫn là một.
- [x] ['bí mật của A'] :: Chép nông. Trong hệ thống phục vụ thật, lỗi kiểu này làm lộ nội dung của người này cho người kia.
- [ ] Báo lỗi :: Chạy bình thường.
:::

# 8. Bài tập
> Bài giữa là speculative decoding, đúng thuật toán trong bài báo.

:::baitap bo-nho-cache giai-ma-suy-doan continuous-batching
:::

# 9. Kiểm tra
> Nhớ cách bạn đọc truyện dài kỳ.

:::giaithich giai-thich
KV cache là gì? Vì sao dùng được, tiết kiệm gì và phải trả giá gì?
- Lưu lại key và value của mọi token đã xử lý ở mỗi lớp.
- Dùng được vì mặt nạ nhân quả: token cũ không bị token mới ảnh hưởng.
- Mỗi chữ mới chỉ phải tính cho một token thay vì cả câu.
- Tốn bộ nhớ tăng theo độ dài câu và số người dùng.
:::

:::hoi kt-1 tay
Sinh 100 token từ prompt 1 token. Không cache phải xử lý bao nhiêu lượt token?
- [ ] 100 :: Đó là có cache.
- [x] Khoảng 5 000 :: 1 + 2 + ... + 100 = 5 050.
- [ ] 10 000 :: Đó là 100², chưa chia đôi.
:::
