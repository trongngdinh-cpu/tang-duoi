---
title: Chi phí, độ trễ và cache
phase: 8
order: 11
summary: Hóa đơn cuối tháng gấp mười dự tính. Tiền đi đâu, và năm cách giảm theo thứ tự nên làm.
pattern: đo trước, rồi cắt chỗ lớn nhất
needs: [goi-llm, kv-cache, queue]
mainTask: xo-token
lab:
  id: chi-phi-do-tre
  title: Xô token giữ nhịp gọi API
  text: Request tới dồn dập. Xô cho đi qua, hết thì phải chờ nước chảy thêm.
sources:
  - "Claude Docs, Prompt caching | https://platform.claude.com/docs/en/build-with-claude/prompt-caching | Cách cache hoạt động và khi nào mất"
  - "OpenAI Docs, Latency optimization | https://developers.openai.com/api/docs/guides/latency-optimization | Bảy nguyên tắc giảm độ trễ"
---

# 1. Hóa đơn tiền điện
> Tháng này gấp ba tháng trước. Việc đầu tiên bạn làm là gì?

:::hoi doan-1 tay
Hóa đơn API tăng gấp ba. Bước đầu tiên?
- [ ] Đổi sang model rẻ nhất :: Có khi thủ phạm là một vòng lặp gọi nhầm 50 lần.
- [x] Chia tiền theo tính năng, theo token vào và ra, theo người dùng :: Thường một hai chỗ chiếm 80%. Không đo thì sẽ mất công tối ưu chỗ chẳng đáng.
- [ ] Rút ngắn mọi prompt đi một nửa, rồi xem hóa đơn tháng sau :: Tốn công, và có thể làm kém chất lượng.
:::

:::hoi nhac-1 tay
Nhắc bài KV cache. Prompt caching của nhà cung cấp dùng lại cái gì?
- [x] Key và value đã tính cho phần **đầu** giống hệt nhau :: Khác một token ở đầu là mọi thứ phía sau phải tính lại. Vì vậy ngày giờ, tên người dùng phải để cuối.
- [ ] Câu trả lời cũ, nếu câu hỏi mới giống hệt câu hỏi cũ :: Đó là cache câu trả lời, chuyện khác.
- [ ] Trọng số model :: Trọng số luôn có sẵn.
:::

# 2. Vòi nước và cái xô
> Nước chảy vào xô đều đều 1 lít mỗi giây, xô chứa 5 lít. Ai cần thì múc.

Xô đầy thì múc liền 5 gáo được ngay. Múc hết thì phải đợi nước chảy thêm, mỗi giây một gáo. Trung bình dài hạn không bao giờ quá 1 gáo mỗi giây, nhưng vẫn cho **dồn dập một lúc**.

Đó là *token bucket*, cách hầu hết API giới hạn bạn, và cũng là cách bạn nên tự giới hạn mình trước khi bị chặn.

# 3. Công thức tiền và năm cách giảm
> Tiền là tổng của ba thứ, giá mỗi thứ một khác.

## Tính tay một lần

Giá giả định cho 1 triệu token: vào 3 đô, vào từ cache 0,3 đô, ra 15 đô.

Một lượt chat: 4000 token cố định (lời dặn, tài liệu), 100 token câu hỏi mới, 300 token trả lời.

| | Không cache | Có cache |
|---|---|---|
| 4000 token cố định | 0,0120 | 0,0012 |
| 100 token mới | 0,0003 | 0,0003 |
| 300 token ra | 0,0045 | 0,0045 |
| **Một lượt** | **0,0168 đô** | **0,0060 đô** |

100 nghìn lượt mỗi tháng: 1680 đô so với 600 đô. Chỉ nhờ xếp phần không đổi lên đầu.

Để ý dòng cuối: 300 token ra tốn bằng 1500 token vào. Bảo model "trả lời trong hai câu" vừa rẻ vừa nhanh.

**Cache khớp theo phần đầu.** Chèn ngày giờ vào dòng đầu tiên của lời dặn thì mỗi phút phần đầu mỗi khác, và cache không bao giờ trúng. Thứ gì hay đổi thì để xuống cuối.


$$
\text{tiền} = v \cdot p_v + c \cdot p_c + r \cdot p_r
$$

Với $v$ là token vào mới, $c$ là token vào đọc từ cache, $r$ là token ra. Thường $p_r$ gấp vài lần $p_v$, còn $p_c$ chỉ bằng một phần nhỏ $p_v$. Giá cụ thể đổi liên tục, xem trang giá của nhà cung cấp.

Theo thứ tự nên làm:

1. **Gọi ít hơn.** Gộp hai lời gọi thành một. Việc if else làm được thì đừng gọi. Câu hỏi lặp lại thì trả lời cũ.
2. **Prompt caching.** Xếp phần cố định lên đầu. Gần như không đổi code mà giảm rất nhiều.
3. **Ra ngắn hơn.** Token ra vừa đắt vừa chậm. Bảo nó trả về nhãn thay vì cả đoạn giải thích.
4. **Chọn model theo việc.** Việc dễ dùng model nhỏ, việc khó mới gọi model lớn.
5. **Làm theo lô** (batch) cho việc không gấp, thường được giảm giá.

**Độ trễ** thì: tổng = chờ mạng + đọc prompt + (số token ra) / (tốc độ). Các việc không phụ thuộc nhau thì chạy **song song**.

**Luôn nhìn p95**, không chỉ trung bình: 95% request nhanh hơn con số này. Trung bình 1 giây có thể che đi 5% người phải chờ 20 giây.

:::hoi vi-sao tay
Dùng cache theo nghĩa: câu hỏi mới có cosine trên 0,95 với câu cũ thì trả lời cũ. Nguy hiểm ở đâu?
- [ ] Tốn bộ nhớ :: Không đáng kể.
- [x] "Đơn 123 đâu" và "đơn 124 đâu" gần như trùng nghĩa, nhưng câu trả lời khác hẳn :: Tệ hơn: trả nhầm thông tin của người này cho người khác. Chỉ dùng cho câu hỏi chung, và khóa cache phải gồm cả người dùng hoặc quyền xem.
- [ ] Tính cosine với mọi câu cũ rất chậm, nên trả lời từ cache còn lâu hơn là gọi model lại từ đầu :: Vài mili giây.
:::

# 4. Xô token
> Xô đầy lúc đầu. Thử cho mọi request tới cùng một lúc.

:::thuat khoa=xo-token
## Token bucket
goi: chay(toi, suc, toc)
nhap: toi = [0, 0, 0, 0, 1, 5] :: Giây mà từng request tới
nhap: suc = 3 :: Sức chứa của xô
nhap: toc = 1 :: Nước chảy vào mỗi giây
mau: Tới đều đặn | toi=[0, 1, 2, 3, 4, 5]
mau: Dồn dập, xô nhỏ | toi=[0, 0, 0, 0, 0, 0] | suc=1
mau: Chảy chậm | toc=0.5
kiem: 1 <= len(toi) <= 8 and list(toi) == sorted(toi) and all(0 <= t <= 30 for t in toi) and 1 <= suc <= 6 and 0.25 <= toc <= 5 :: Tới 8 request, thời gian không giảm, xô chứa 1 tới 6.
ve: cot [nuoc] + [suc] | sang=[0] if i is not None else [] | ten=Cột 0 là nước trong xô, cột 1 là sức chứa
ve: bang [[k + 1, toi[k], d, round(d - toi[k], 2)] for k, d in enumerate(di)] | cot=["request", "tới lúc", "được đi lúc", "phải chờ"] | tu=[(len(di) - 1, c) for c in range(4)] if di else [] | ten=Lịch đi
---
#%%
def chay(toi, suc, toc):
    nuoc, luc, di, i = float(suc), 0.0, [], None
    for i, t in enumerate(toi):  #= Một request tới
        t = max(t, luc)
        nuoc, luc = round(min(suc, nuoc + (t - luc) * toc), 2), t  #= Tính nước chảy thêm từ lần trước  #: Tới lúc {toi[i]}. Trong xô có {nuoc}.
        if nuoc < 1:  #= Đủ một gáo không  #: || Thiếu {round(1 - nuoc, 2)}, phải chờ {round((1 - nuoc) / toc, 2)} giây. || Đủ, đi ngay.
            luc = round(luc + (1 - nuoc) / toc, 2)
            nuoc = 1.0  #= Chờ cho đủ  #: Tới giây {luc} thì đủ một gáo.
        nuoc = round(nuoc - 1, 2)
        di.append(luc)  #= Múc một gáo và đi  #: Request {i + 1} đi lúc {luc}. Còn {nuoc}.
    i = None
    return di  #: Phải chờ nhiều nhất {round(max(a - b for a, b in zip(di, toi)), 2)} giây.
:::

# 5. Tự code: bộ giữ nhịp
> Gọi trước khi gửi request. Nó cho biết phải chờ bao lâu.

:::code xo-token
:::

# 6. Trong AI: tiền của một chatbot
> Cùng một chatbot, bốn cách tổ chức. Giá là số tròn cho dễ nhìn.

:::chay hoa_don.py
import random
GIA = {"lớn": (3.0, 0.3, 15.0), "nhỏ": (0.5, 0.05, 2.5)}  #: Đô la cho 1 triệu token: vào mới, vào từ cache, ra. Số giả định.
r = random.Random(0)
LUOT = []  #: 20 nghìn lượt chat: đã có bao nhiêu lượt cũ, câu có dễ không, có phải câu ai cũng hỏi không.
for _ in range(20000):
    LUOT.append((r.randint(1, 12), r.random() < 0.7, r.random() < 0.15))
def tien(cache=False, chon=False, nho=False, ra=350):
    tong = 0
    for cu, de, lap in LUOT:
        if nho and lap:  #: Câu lặp lại thì trả lời từ bộ nhớ, không gọi model.
            continue
        v, c, x = GIA["nhỏ" if chon and de else "lớn"]  #: Câu dễ thì dùng model nhỏ.
        dau, moi = 3000 + cu * 400, 80  #: Phần cũ: lời dặn cộng lịch sử. Phần mới: câu hỏi vừa gõ.
        tong += (dau * (c if cache else v) + moi * v + ra * x) / 1e6
    return tong  #: Tổng tiền của cả 20 nghìn lượt.
goc = tien()
cach = [  #: Thử từng cách tiết kiệm một, rồi gộp cả bốn.
    ("ban đầu", {}),
    ("trả lời ngắn lại", dict(ra=150)),
    ("prompt caching", dict(cache=True)),
    ("câu dễ dùng model nhỏ", dict(chon=True)),
    ("nhớ câu hỏi lặp", dict(nho=True)),
    ("cả bốn", dict(cache=True, chon=True, nho=True, ra=150)),
]
for ten, k in cach:
    t = tien(**k)
    print(f"{ten:24} {t:7.1f} đô la mỗi 20 nghìn lượt, còn {t / goc:4.0%}")
:::

# 7. Lỗi hay gặp
> Tiết kiệm sai chỗ còn đắt hơn.

:::hoi loi-1 tay
Bật prompt caching nhưng tỉ lệ trúng là 0%. Prompt bắt đầu bằng "Bây giờ là 08:31:07. Bạn là...". Vì sao?
- [x] Giây thay đổi nên phần đầu không bao giờ giống nhau :: Chuyển ngày giờ xuống cuối, hoặc chỉ ghi ngày. Luôn đọc số token trúng cache trong `usage` thay vì tin là nó chạy.
- [ ] Prompt quá dài :: Càng dài càng có lợi.
- [ ] Model đó không hỗ trợ prompt caching nên không bao giờ trúng :: Có thể, nhưng ở đây lý do nằm ngay chữ đầu.
:::

:::hoi loi-2
p95 và trung bình. In ra gì?
```
t = sorted([1] * 90 + [30] * 10)
print(sum(t) / 100, t[94])
```
- [ ] 3.9 1 :: Vị trí 94 đã nằm trong 10 số cuối.
- [x] 3.9 30 :: Trung bình nghe tạm ổn, nhưng cứ 10 người có một người chờ nửa phút.
- [ ] 30.0 30 :: Trung bình là (90 + 300) / 100.
:::

# 8. Bài tập
> Bài giữa chọn model theo từng câu hỏi.

:::baitap tinh-hoa-don xep-tang cache-tra-loi
:::

# 9. Kiểm tra
> Nhớ xô nước và hóa đơn điện.

:::giaithich giai-thich
Chi phí gọi LLM của sản phẩm tăng vọt. Bạn làm gì, theo thứ tự nào?
- Đo trước: chia tiền theo tính năng, token vào, token ra, để tìm chỗ lớn nhất.
- Bớt số lần gọi: gộp, cache câu trả lời chung, dùng code thường khi được.
- Đặt phần cố định lên đầu để dùng prompt caching, và yêu cầu trả lời ngắn hơn.
- Việc dễ dùng model nhỏ, việc không gấp thì chạy theo lô, rồi đo lại cả chất lượng.
:::

:::hoi kt-1 tay
Ba việc độc lập, mỗi việc gọi LLM mất 2 giây. Cách nhanh nhất?
- [x] Chạy song song bằng asyncio, khoảng 2 giây :: Nhớ giới hạn số request cùng lúc để không bị 429.
- [ ] Chạy lần lượt, 6 giây :: Chờ vô ích.
- [ ] Gộp cả ba vào một prompt, luôn nhanh hơn :: Token ra vẫn phải viết lần lượt, và ba việc dễ lẫn vào nhau.
:::
