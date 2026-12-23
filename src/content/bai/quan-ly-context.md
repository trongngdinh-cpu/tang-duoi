---
title: Quản lý context và trí nhớ
phase: 8
order: 6
summary: Context window lớn không có nghĩa là nên nhét đầy. Cắt gì, tóm tắt gì, ghi gì ra ngoài.
pattern: mỗi token phải đáng chỗ nó chiếm
needs: [goi-llm, gioi-han-llm]
mainTask: xay-context
lab:
  id: quan-ly-context
  title: Hội thoại dài dần, ngân sách không đổi
  text: Thêm từng tin nhắn, xem khi nào phải tóm tắt và cái gì bị mất.
sources:
  - "Anthropic, Effective context engineering for AI agents | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents | Vì sao context là tài nguyên có hạn"
  - "MemGPT, Towards LLMs as Operating Systems | https://arxiv.org/abs/2310.08560 | Trí nhớ nhiều tầng như bộ nhớ máy tính"
---

# 1. Mang cả thư viện vào phòng thi
> Thi mở sách. Bạn mang 200 quyển hay một tờ A4 tự viết?

:::hoi doan-1 tay
Model có context 200 nghìn token. Dán cả 200 nghìn token tài liệu vào thì sao?
- [ ] Càng nhiều thông tin càng trả lời đúng :: Nhiều thứ không liên quan làm loãng thứ cần thiết.
- [x] Chậm, đắt, và thường kém đi :: Thông tin ở giữa dễ bị bỏ sót, tài liệu gần giống nhau làm nó lẫn. Tờ A4 viết đúng thứ cần thì hơn.
- [ ] Báo lỗi :: Vừa đúng giới hạn thì vẫn chạy.
:::

:::hoi nhac-1 tay
Nhắc bài Gọi LLM. Hội thoại 50 lượt, mỗi lượt 500 token. Lượt thứ 50 gửi đi bao nhiêu token?
- [ ] 500 :: API không nhớ các lượt trước.
- [x] Khoảng 25 nghìn :: Và tổng cả hội thoại là hơn 600 nghìn. Phải có chỗ dừng.
- [ ] 50 :: Đó là số lượt.
:::

# 2. Bàn làm việc và tủ hồ sơ
> Bàn nhỏ, tủ lớn. Người làm việc giỏi chỉ để trên bàn thứ đang dùng.

- **Trên bàn** là context: thấy ngay, nhưng có hạn.
- **Tờ giấy nhớ** dán ở góc bàn: vài sự thật luôn cần ("khách dị ứng tôm").
- **Tủ hồ sơ** là cơ sở dữ liệu: mọi thứ đã xảy ra, cần thì đi lấy đúng tập.

Cuối ngày bàn bừa bộn. Bạn không vứt hết, cũng không giữ hết. Bạn **viết lại một tờ tóm tắt**, cất phần còn lại vào tủ.

# 3. Bốn kỹ thuật
> Dùng theo thứ tự từ rẻ tới đắt.

## Vì sao không cứ gửi hết

Context window ngày nay chứa được vài trăm nghìn token, nên dễ nghĩ rằng cứ nhét hết vào. Ba lý do không nên:

1. **Tiền**: mỗi lượt trả tiền cho toàn bộ đầu vào.
2. **Chậm**: đọc 100 nghìn token mất vài chục giây trước khi ra chữ đầu tiên.
3. **Kém đi**: chi tiết quan trọng nằm lọt giữa một biển chữ thì dễ bị bỏ sót.

## Tính tay một ngân sách

Hạn mức 8000 token cho một lượt:

| Phần | Token | Ghi chú |
|---|---|---|
| Lời dặn hệ thống | 800 | bắt buộc |
| Ghi nhớ về người dùng | 200 | |
| Tài liệu tìm được | 3000 | 6 đoạn, mỗi đoạn 500 |
| Chừa cho câu trả lời | 1500 | **đừng quên** |
| Còn lại cho lịch sử | 2500 | khoảng 10 lượt gần nhất |

Lịch sử là phần co giãn. Lượt nào không vừa 2500 token thì phải cắt, dọn, hoặc tóm tắt.


**1. Cắt.** Bỏ các lượt cũ nhất. Đơn giản, nhưng quên luôn cái tên khách nói ở câu đầu.

**2. Dọn.** Kết quả gọi hàm dài 5 nghìn token, model đã đọc và trả lời rồi, thì thay bằng một dòng "đã đọc bảng giá, 40 dòng". Tiết kiệm nhiều nhất mà mất ít nhất.

**3. Tóm tắt.** Nhờ model viết lại phần cũ thành vài câu. Dặn rõ phải giữ gì: quyết định, con số, tên, việc còn dở.

**4. Ghi ra ngoài.** Rút sự thật bền thành bản ghi có cấu trúc, lưu vào cơ sở dữ liệu, lần sau tìm lại bằng embedding.

**Sắp xếp**: phần không đổi lên **đầu** (để dùng prompt cache), tài liệu ở giữa, câu hỏi và lời dặn quan trọng nhất ở **cuối**.

Ngân sách cho một lượt gọi:

$$
\text{hệ thống} + \text{ghi nhớ} + \text{tài liệu} + \text{lịch sử} + \text{chừa cho câu trả lời} \le C
$$

Quên phần cuối là lỗi hay gặp: nhét đầy đầu vào thì model không còn chỗ để trả lời.

:::hoi vi-sao tay
Tóm tắt mãi có hại gì?
- [ ] Không có hại gì, tóm tắt càng nhiều lần thì phần thừa càng bớt đi, chỉ còn lại đúng những ý quan trọng nhất :: Mỗi lần tóm tắt lại mất thêm một ít.
- [x] Tóm tắt của tóm tắt của tóm tắt: chi tiết rơi dần, và một lỗi nhỏ được chép lại mãi thành sự thật :: Giữ bản gốc ở ngoài để tra lại, và ghi các con số quan trọng thành trường riêng, đừng để trong văn xuôi.
- [ ] Tốn tiền hơn là giữ nguyên :: Thường thì rẻ hơn.
:::

# 4. Khi bàn đầy
> Ngân sách tính bằng số từ cho dễ nhìn.

:::thuat khoa=xay-context
## Giữ gần, tóm tắt xa
goi: chat(tin, C)
nhap: tin = ["tôi tên Lan", "chào Lan", "tôi dị ứng tôm", "đã ghi nhớ nhé", "gợi ý món trưa đi", "thử bún chả xem sao", "món đó có tôm không"] :: Các tin nhắn
nhap: C = 16 :: Ngân sách, tính bằng số từ
mau: Ngân sách rộng | C=60
mau: Ngân sách rất hẹp | C=9
kiem: 1 <= len(tin) <= 9 and all(isinstance(t, str) and 0 < len(t.split()) <= 8 for t in tin) and 8 <= C <= 80 :: Tới 9 tin, mỗi tin tới 8 từ, ngân sách từ 8.
ve: tu {"tóm tắt": tom or "chưa có"} | ten=Tờ giấy nhớ
ve: hang ban | sang=[len(ban) - 1] if ban else [] | ten=Lịch sử còn trên bàn
ve: tu {"đang dùng": dung, "ngân sách": C} | ten=Số từ
---
#%%
def chat(tin, C):
    tom, ban, dung = "", [], 0
    dem = lambda: len(tom.split()) + sum(len(t.split()) for t in ban)
    for t in tin:  #= Có tin nhắn mới
        ban.append(t)
        dung = dem()  #= Đặt lên bàn  #: Thêm "{t}". Đang dùng {dung}/{C} từ.
        while dem() > C and len(ban) > 1:  #= Quá ngân sách?  #: || Quá {dung - C} từ, phải dọn tin cũ nhất. || Còn chỗ.
            cu = ban.pop(0)
            giu = [w for w in cu.split() if w[0].isupper() or w in ("dị", "ứng", "tôm")]
            tom = " ".join(dict.fromkeys([*tom.split(), *giu]))
            dung = dem()  #= Rút sự thật quan trọng vào tờ tóm tắt, cất tin cũ đi  #: Cất "{cu}". Giữ lại: {", ".join(giu) if giu else "không có gì đáng giữ"}.
    return tom, ban  #: Model vẫn biết "{tom}" dù các tin đó đã rời bàn.
:::

# 5. Tự code: lắp context theo ngân sách
> Mỗi phần có độ ưu tiên. Hết chỗ thì ai nhường?

:::code xay-context
:::

# 6. Trong AI: cắt, tóm tắt, hay tìm lại
> Mô phỏng 200 hội thoại dài, hỏi lại một điều đã nói từ lâu.

:::chay ba_kieu_nho.py
import random
r = random.Random(0)
NGAN_SACH = 400  #: Mỗi lượt chỉ được gửi 400 token lịch sử, tức là 40 tin, mỗi tin 10 token.
VUA = NGAN_SACH // 10
def mot_lan(kieu):
    su_that = [(f"k{i}", r.randrange(1000)) for i in range(30)]  #: 30 điều quan trọng được nói ra trong cuộc trò chuyện.
    hoi_thoai = [su_that[i // 10] if i % 10 == 0 else None for i in range(300)]  #: 300 tin, cứ 10 tin có một tin chứa điều quan trọng.
    can = r.choice(su_that)  #: Cuối cùng người dùng hỏi lại một điều bất kỳ.
    if kieu == "cắt":
        return can in hoi_thoai[-VUA:], NGAN_SACH  #: Chỉ nhớ nếu nó nằm trong 40 tin cuối.
    if kieu == "tóm tắt":
        so_lan = (300 - hoi_thoai.index(can)) // VUA  #: Điều này đã bị tóm tắt lại bao nhiêu lần.
        return r.random() < 0.95 ** so_lan, NGAN_SACH + 90  #: Mỗi lần tóm tắt có 5% bị rơi mất. Bản tóm tắt tốn thêm 90 token.
    return r.random() < 0.93, 160  #: Ghi ra kho rồi tìm lại: đúng 93%, chỉ phải gửi vài đoạn.
for k in ("cắt", "tóm tắt", "ghi ra ngoài rồi tìm"):
    kq = [mot_lan(k) for _ in range(4000)]
    dung = sum(a for a, _ in kq) / 4000
    print(f"{k:22} nhớ đúng {dung:.0%}, mỗi lượt gửi khoảng {kq[0][1]} token")
:::

Các tỉ lệ 5% và 93% là giả định của mô phỏng, trong dự án của bạn phải tự đo. Điều đáng học: ba cách có thể dùng **cùng lúc**, mỗi cách cho một loại thông tin.

# 7. Lỗi hay gặp
> Trí nhớ sai còn tệ hơn không nhớ.

:::hoi loi-1 tay
Người dùng nói "tôi ăn chay", ba tháng sau nói "giờ tôi ăn thịt lại rồi". Kho ghi nhớ có cả hai. Model gợi ý gì?
- [ ] Luôn đúng theo câu mới, vì câu nào ghi sau thì được ưu tiên :: Nó không biết câu nào mới hơn nếu bạn không ghi thời gian.
- [x] Lúc đúng lúc sai, tùy câu nào được tìm ra :: Ghi nhớ phải có **cập nhật và xóa**, không chỉ thêm vào. Lưu theo khóa ("chế độ ăn") kèm thời gian, giá trị mới thay giá trị cũ.
- [ ] Từ chối trả lời :: Hiếm khi.
:::

:::hoi loi-2
Cắt lịch sử làm mất tin gọi hàm. In ra gì?
```
tin = ["user", "tool_use", "tool_result", "assistant", "user"]
con = tin[-3:]
print(con[0])
```
- [x] tool_result :: Kết quả còn mà lời gọi đã mất: API từ chối request. Lời gọi và kết quả phải đi **theo cặp**, và phần còn lại nên bắt đầu bằng tin user.
- [ ] user :: Đếm lại từ cuối.
- [ ] tool_use :: Nó vừa bị cắt.
:::

# 8. Bài tập
> Bài cuối là bộ nhớ dài hạn có cập nhật.

:::baitap cat-theo-cap don-ket-qua kho-ghi-nho
:::

# 9. Kiểm tra
> Nhớ bàn làm việc, giấy nhớ và tủ hồ sơ.

:::giaithich giai-thich
Ứng dụng chat của bạn có hội thoại hàng trăm lượt. Bạn quản lý context thế nào?
- Giữ nguyên các lượt gần nhất, tóm tắt hoặc dọn các lượt cũ khi gần hết ngân sách.
- Thay kết quả gọi hàm dài đã dùng xong bằng một dòng ngắn.
- Ghi sự thật quan trọng ra kho ngoài, cần thì tìm lại và đưa vào.
- Luôn chừa chỗ cho câu trả lời, để phần cố định ở đầu và câu hỏi ở cuối.
:::

:::hoi kt-1 tay
Context 32 nghìn, muốn câu trả lời tới 4 nghìn. Đầu vào tối đa?
- [ ] 32 nghìn, vì câu trả lời được tính riêng, không nằm chung với đầu vào :: Không còn chỗ trả lời.
- [x] 28 nghìn, và nên chừa thêm chút vì đếm token chỉ là ước lượng :: Đếm lệch vài phần trăm là chuyện thường.
- [ ] 4 nghìn :: Đó là phần trả lời.
:::
