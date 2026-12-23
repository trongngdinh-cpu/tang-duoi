---
title: Agent là gì
phase: 9
order: 1
summary: Một vòng lặp, một model quyết định bước kế tiếp, vài hàm để hành động. Phần khó là biết khi nào dừng.
pattern: quan sát, quyết định, hành động, lặp lại tới khi xong hoặc hết phép
needs: [tool-calling, quan-ly-context]
mainTask: vong-agent
lab:
  id: agent-la-gi
  title: Robot tìm kính trong nhà
  text: Mỗi bước nó chỉ thấy căn phòng đang đứng. Xem nó quyết định đi đâu và khi nào chịu thua.
videos:
  - "zjkBMFhNj_g | [1hr Talk] Intro to Large Language Models | Andrej Karpathy | Phần LLM OS ở nửa sau | Cách nhìn LLM như bộ não của một hệ điều hành có công cụ | Những phần nào của máy tính tương ứng với context, công cụ và trí nhớ?"
sources:
  - "Building effective agents | https://www.anthropic.com/engineering/building-effective-agents | Phân biệt workflow với agent, khi nào cần agent"
  - "ReAct | https://arxiv.org/abs/2210.03629 | Bài báo ghép suy nghĩ với hành động"
---

# 1. Công thức nấu ăn và người nấu ăn
> Cùng làm ra một nồi canh chua. Khác nhau ở chỗ nào?

:::hoi doan-1 tay
Công thức ghi "cho 2 thìa đường". Hôm nay me chua hơn mọi khi. Ai xử lý được?
- [ ] Công thức, vì nó đã được thử nhiều lần nên lúc nào cũng đúng :: Nó không nếm được.
- [x] Người nấu: nếm, thấy chua, thêm đường, nếm lại :: Quan sát kết quả rồi mới quyết định bước kế. Đó là agent. Công thức là một *workflow*: các bước định sẵn.
- [ ] Như nhau :: Chỉ như nhau khi nguyên liệu luôn giống hệt.
:::

:::hoi nhac-1 tay
Nhắc bài Gọi hàm. Trong vòng lặp gọi hàm, ai thật sự chạy hàm?
- [ ] Model :: Model chỉ viết ra tên hàm và đối số.
- [x] Code của bạn :: Nên code của bạn có quyền từ chối, giới hạn, ghi lại. Mọi thứ hôm nay dựa vào điều này.
- [ ] Máy chủ của nhà cung cấp :: Với hàm bạn tự định nghĩa thì không.
:::

# 2. Thực tập sinh ngày đầu
> Bạn giao: "Đặt phòng họp cho 8 người chiều thứ Năm".

Bạn không đưa từng bước. Bạn đưa **mục tiêu**, **công cụ** (lịch phòng, email) và **giới hạn** (đừng đặt phòng giám đốc, quá 30 phút không xong thì quay lại hỏi).

Bạn ấy mở lịch, thấy phòng A kín, thử phòng B, hỏi người đang giữ phòng, rồi báo lại. Mỗi bước phụ thuộc vào kết quả bước trước. Không ai viết trước được kịch bản đó.

Bỏ phần giới hạn đi, bạn có một người cặm cụi gửi email tới nửa đêm.

# 3. Workflow, agent, và luật nhân
> Ai quyết định bước kế tiếp?

- **Workflow**: code của bạn quyết định. Gọi model ở vài chỗ cố định.
- **Agent**: model quyết định, dựa trên những gì vừa thấy.

Một agent gồm đúng bốn thứ:

```
lich_su = [nhiem_vu]
while chưa hết phép:
    buoc = model(lich_su, cong_cu)      # quyết định
    if buoc.xong: return buoc.tra_loi
    ket_qua = chay(buoc.goi)            # hành động
    lich_su += [buoc, ket_qua]          # quan sát
```

**Vì sao không dùng agent cho mọi thứ?** Vì sai số nhân lên. Mỗi bước đúng với xác suất $p$ thì $n$ bước liền đều đúng với xác suất

$$
p^n
$$

95% mỗi bước nghe rất tốt. 20 bước thì chỉ còn 36%.

Ba cách kéo con số đó lên: **ít bước hơn**, **kiểm tra được giữa chừng** (test, compiler, đọc lại kết quả) để sửa trước khi đi tiếp, và **việc có thể làm lại** mà không gây hại.

**Bốn lý do dừng**, thiếu cái nào cũng sẽ có ngày trả giá: xong, hết số bước, hết ngân sách, và mắc kẹt (lặp lại cùng một hành động).

:::hoi vi-sao tay
Việc: nhận email, phân loại, trả lời theo mẫu. Agent hay workflow?
- [x] Workflow: ba bước cố định, mỗi bước một lần gọi :: Dễ test, rẻ, nhanh, đoán trước được. Luôn chọn thứ đơn giản nhất làm được việc.
- [ ] Agent, vì nó tự quyết định được nên trả lời thông minh hơn :: Thêm tự do là thêm chỗ sai.
- [ ] Không dùng LLM được :: Phân loại và viết là việc LLM làm tốt.
:::

## Tính tay: 20 bước, mỗi bước đúng 95%

$0{,}95^{20}$: tính nhanh bằng cách nhân đôi. $0{,}95^2 = 0{,}90$, mũ 4 là 0,81, mũ 8 là 0,66, mũ 16 là 0,44. Nhân thêm mũ 4: $0{,}44 \times 0{,}81 \approx 0{,}36$.

Mỗi bước gần như hoàn hảo, mà cả việc thì **hỏng nhiều hơn xong**. Muốn cả việc đạt 90% với 20 bước thì mỗi bước phải đúng 99,5%.

## Nhìn một lần chạy

```
nhiệm vụ:   "Khách Lan muốn đổi địa chỉ giao hàng, nếu còn kịp"
bước 1      model → gọi tim_don(khach="Lan")
            kết quả: "đơn A17, đang đóng gói"
bước 2      model → gọi doi_dia_chi(don="A17", moi="...")
            kết quả: "lỗi: thiếu số nhà"
bước 3      model → hỏi lại khách số nhà
```

Bước 3 không có trong kịch bản nào. Model chọn nó **vì đã đọc** kết quả của bước 2. Đó là điểm khác nhau giữa agent và workflow: đường đi được quyết định lúc đang chạy.

# 4. Robot tìm kính
> Nó chỉ biết phòng đang đứng có cửa sang đâu.

:::thuat khoa=vong-agent
## Vòng lặp agent
goi: tim(kinh, phep, kieu)
nhap: kinh = "bếp" :: Kính để ở đâu
nhap: phep = 8 :: Số bước tối đa
nhap: kieu = "nhớ" :: Model kiểu "nhớ" hay "quên"
mau: Model không đọc lịch sử | kieu="quên"
mau: Kính không có trong nhà | kinh="ngoài sân"
mau: Ít phép quá | phep=2
kiem: isinstance(kinh, str) and 1 <= phep <= 15 and kieu in ("nhớ", "quên") :: Số bước từ 1 tới 15, kiểu là nhớ hoặc quên.
ve: dt NHA | huong=khong | dang=o | da=da_vao | vt={"phòng ngủ": (0, 0), "hành lang": (1, 0), "phòng khách": (1, 1), "bếp": (2, 0), "ban công": (2, 1)} | ten=Ngôi nhà, cam là chỗ đang đứng
ve: hang vet | sang=[len(vet) - 1] if vet else [] | ten=Lịch sử, thứ duy nhất model được đọc
---
NHA = {"phòng ngủ": ["hành lang"], "hành lang": ["phòng ngủ", "bếp", "phòng khách"], "phòng khách": ["hành lang", "ban công"], "bếp": ["hành lang"], "ban công": ["phòng khách"]}

def quyet_dinh(o, vet, kieu):
    chua = [p for p in NHA[o] if p not in vet] if kieu == "nhớ" else [p for p in NHA[o] if p != o][:1]
    if chua: return chua[0]
    if kieu == "nhớ" and set(NHA) <= set(vet): return None
    i = vet.index(o)
    return vet[i - 1] if i else None
#%%
def tim(kinh, phep, kieu):
    o, vet, da_vao = "phòng ngủ", ["phòng ngủ"], []
    for buoc in range(1, phep + 1):  #= Còn phép thì làm tiếp
        da_vao = list(dict.fromkeys(vet))
        thay = kinh == o  #= Quan sát: có kính ở đây không  #: Bước {buoc}, đang ở {o}. {'Thấy kính!' if thay else 'Không có kính.'}
        if thay:  #= Đạt mục tiêu?  #: || Xong việc, dừng. || Chưa, hỏi model đi đâu tiếp.
            return f"thấy kính ở {o}"  #= Trả lời
        ke = quyet_dinh(o, vet, kieu)  #= Quyết định: model đọc lịch sử, chọn phòng kế  #: Model chọn: {ke or 'chịu thua, đã xem hết nhà'}.
        if ke is None:
            return "không có trong nhà"  #= Biết nói không tìm thấy  #: Đây là một kết quả tốt. Agent dở sẽ bịa ra một chỗ.
        vet.append(ke)
        o = ke  #= Hành động: đi sang phòng đó, ghi vào lịch sử
    return "hết phép"  #: Hết {phep} bước. {'Nó đi qua đi lại hai phòng vì không nhớ đã vào đâu.' if kieu == 'quên' else 'Việc còn dở, phải báo rõ chứ không giả vờ xong.'}
:::

# 5. Tự code: vòng lặp có phanh
> Bốn lý do dừng, và một vết để xem lại.

:::code vong-agent
:::

# 6. Trong AI: luật nhân và cách chống
> Mô phỏng nhiệm vụ 15 bước.

:::chay luat_nhan.py
import random
r = random.Random(0)
def chay(p, n, kiem=0.0, lai=2):  #: `p` là xác suất đúng mỗi bước, `n` số bước, `kiem` là khả năng phát hiện khi làm sai, `lai` là số lần được làm lại.
    goi = 0
    for _ in range(n):
        for lan in range(lai + 1):
            goi += 1
            if r.random() < p:  #: Bước này đúng, sang bước sau.
                break
            if r.random() >= kiem:  #: Sai mà không ai biết. Các bước sau xây trên nền sai, coi như hỏng cả việc.
                return False, goi
        else:  #: `else` của vòng `for` chạy khi đã hết lượt mà không gặp `break`: làm lại mãi vẫn sai.
            return False, goi
    return True, goi
truong_hop = [  #: So năm cách: chính xác hơn, kiểm nhiều hơn, hoặc ít bước hơn.
    ("95% mỗi bước, không kiểm tra", (0.95, 15)),
    ("99% mỗi bước, không kiểm tra", (0.99, 15)),
    ("95%, bắt được 80% lỗi và làm lại", (0.95, 15, 0.8)),
    ("95%, bắt được 98% lỗi và làm lại", (0.95, 15, 0.98)),
    ("95%, nhưng chỉ 5 bước", (0.95, 5)),
]
for ten, a in truong_hop:
    kq = [chay(*a) for _ in range(20000)]  #: Chạy thử 20 nghìn lần rồi đếm.
    xong = sum(x for x, _ in kq) / 20000
    goi = sum(g for _, g in kq) / 20000
    print(f"{ten:36} xong đúng {xong:.0%}, trung bình {goi:.1f} lần gọi")
:::

Kiểm tra được giữa chừng đáng giá hơn model giỏi hơn một chút. Đó là lý do agent viết code tiến bộ nhanh nhất: có compiler và test để biết mình sai.

:::notebook llm-agent
:::

Kết quả chạy sẵn, cùng một model 3 tỉ tham số: đưa bộ hàm thô kiểu API thì đúng 0%, đưa một hàm thiết kế theo việc thì đúng 45%. Vẫn còn xa mới dùng được, và chỉ một phần tư số việc đúng cả 5 lần chạy. Model nhỏ thì vậy. Điều đáng nhớ là không đổi model, chỉ đổi công cụ, mà khác nhau tới thế. Hai bài sau nói về công cụ.

# 7. Lỗi hay gặp
> Hầu hết agent hỏng vì vòng lặp, không phải vì model.

:::hoi loi-1 tay
Agent gọi `tim("giá vàng")` 14 lần liền, lần nào cũng nhận "không có kết quả". Vì sao và sửa thế nào?
- [x] Kết quả không cho nó biết phải làm gì khác. Trả về gợi ý, và phát hiện lặp để dừng hoặc nhắc :: Ví dụ "không có kết quả, thử từ khóa ngắn hơn hoặc dùng hàm tra_gia". Kèm phanh cứng sau 3 lần giống hệt.
- [ ] Nó chưa đủ bước để tìm ra. Tăng số bước tối đa lên 50 thì tới lần nào đó sẽ có kết quả :: Thành 50 lần gọi giống nhau.
- [ ] Hạ nhiệt độ xuống 0 :: Càng dễ lặp y hệt.
:::

:::hoi loi-2
Xác suất cả chuỗi. In ra gì?
```
print(round(0.95 ** 20, 2), round(0.99 ** 20, 2))
```
- [ ] 0.95 0.99 :: Đó là một bước.
- [x] 0.36 0.82 :: Chênh 4 điểm ở mỗi bước thành chênh 46 điểm ở cuối đường.
- [ ] 0.0 0.8 :: Không tụt nhanh tới vậy.
:::

# 8. Bài tập
> Bài cuối cho người dùng nói chen vào lúc agent đang chạy.

:::baitap do-tin-chuoi phat-hien-lap vong-su-kien
:::

# 9. Kiểm tra
> Nhớ thực tập sinh ngày đầu.

:::giaithich giai-thich
Agent khác workflow ở đâu? Kể lại từng bước trong một vòng của agent và các cách nó dừng.
- Workflow có các bước do code định sẵn, agent để model chọn bước kế tiếp dựa trên kết quả vừa thấy.
- Mỗi vòng: gửi lịch sử và danh sách công cụ, model chọn hàm, code chạy, kết quả thêm vào lịch sử.
- Dừng khi model nói xong, hết số bước, hết ngân sách, hoặc phát hiện lặp.
- Sai số nhân lên theo số bước nên chỉ dùng agent khi việc thật sự không đoán trước được đường đi.
:::

:::hoi kt-1 tay
Việc nào hợp với agent nhất?
- [ ] Đổi 1 000 file CSV sang JSON theo cùng một khuôn :: Viết một vòng for.
- [x] Tìm và sửa lỗi trong một repo lạ, có bộ test :: Không biết trước phải mở file nào, và có test để tự kiểm tra.
- [ ] Trả lời câu hỏi từ một trang nội quy :: Một lần gọi là đủ.
:::
