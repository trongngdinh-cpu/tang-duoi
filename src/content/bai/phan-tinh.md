---
title: Tự soát lỗi và rút kinh nghiệm
phase: 9
order: 4
summary: Làm, kiểm tra, ghi lại bài học, làm lại. Khi nào tự phê bình có ích, khi nào chỉ là nói vòng quanh.
pattern: sinh, chấm bằng tín hiệu thật, ghi bài học, giữ bản tốt nhất
needs: [agent-la-gi, quan-ly-context]
mainTask: vong-phan-tinh
lab:
  id: phan-tinh
  title: Cùng một lỗi mắc mấy lần
  text: Agent thử lại nhiều lần. Bật và tắt cuốn sổ kinh nghiệm để so.
videos:
  - "sal78ACtGTc | What's next for AI agentic workflows ft. Andrew Ng of AI Fund | Sequoia Capital | Cả video | Bốn mẫu hay gặp, trong đó có tự soát lại. | Tự soát mà không có gì bên ngoài để kiểm thì đáng tin tới đâu?"
sources:
  - "Reflexion | https://arxiv.org/abs/2303.11366 | Ghi bài học bằng lời sau mỗi lần hỏng"
  - "Voyager | https://arxiv.org/abs/2305.16291 | Thư viện kỹ năng tích lũy dần"
  - "Large Language Models Cannot Self-Correct Reasoning Yet | https://arxiv.org/abs/2310.01798 | Vì sao tự soát mà không có tín hiệu ngoài thì yếu"
---

# 1. Hai kiểu kiểm bài
> Làm xong bài toán. Cách 1: đọc lại xem có thuận mắt không. Cách 2: thế đáp số vào đề.

:::hoi doan-1 tay
Cách nào bắt được nhiều lỗi hơn?
- [ ] Đọc lại cẩn thận :: Bạn sẽ gật gù với chính cái sai vừa viết.
- [x] Thế số vào đề :: Đề bài nói đúng sai, không phải cảm giác của bạn. LLM cũng vậy: hỏi "em chắc chưa?" thường vô ích, chạy test thì có ích.
- [ ] Như nhau :: Khác nhau rất xa.
:::

:::hoi nhac-1 tay
Nhắc bài Agent là gì. Mỗi bước 95% đúng, bắt được 98% lỗi và cho làm lại thì 15 bước xong đúng bao nhiêu?
- [ ] 46% :: Đó là khi không kiểm tra gì.
- [x] Khoảng 98% :: Tín hiệu kiểm tra tốt là thứ biến một model tạm ổn thành một agent dùng được.
- [ ] 100% :: Vẫn còn những lỗi lọt qua.
:::

# 2. Cuốn sổ tay của thợ
> "Máy số 3 phải làm nóng 5 phút, không là kẹt." Người thợ mới đọc dòng này, đỡ được một buổi sáng.

Con người không phải làm lại mọi sai lầm vì chúng ta **ghi ra**. Agent thì sau mỗi phiên là quên sạch. Cho nó một cuốn sổ: hỏng ở đâu, vì sao, lần sau làm khác thế nào. Phiên sau đọc trước khi bắt đầu.

Sổ phải ngắn. Sổ 200 trang thì không ai đọc, kể cả model.

# 3. Vòng làm, chấm, ghi, làm lại
> Bốn vai, có thể cùng một model đóng.

## Tự soát chỉ có ích khi có người chấm đáng tin

Hỏi model "bạn chắc chưa?" thì nó hay đổi ý, kể cả khi đang đúng. Vì câu hỏi đó, trong dữ liệu train, thường xuất hiện khi có gì đó sai.

Người chấm tốt nhất là thứ **không biết nói dối**:

| Việc | Chấm bằng |
|---|---|
| Viết code | Chạy test, trình kiểm kiểu |
| Trích dữ liệu | Schema, tổng các dòng có bằng dòng tổng không |
| Viết SQL | Chạy thử trên dữ liệu mẫu |
| Viết văn | Không có. Phải dùng model khác chấm theo tiêu chí, kém chắc hơn |

Đây là lý do agent viết code tiến bộ nhanh hơn agent viết báo cáo: thế giới của nó có sẵn người chấm.


1. **Làm**: tạo ra bản nháp.
2. **Chấm**: chạy test, kiểm schema, so với yêu cầu. Càng nhiều phần chấm bằng **code** càng tốt.
3. **Rút kinh nghiệm**: viết một câu về nguyên nhân, không phải về triệu chứng. "Quên rằng danh sách có thể rỗng", không phải "test 3 đỏ".
4. **Làm lại**, với các bài học ở ngay trong prompt.

**Giữ bản tốt nhất, không phải bản cuối.** Sửa quá tay thường làm hỏng chỗ đang đúng.

**Khi nào dừng?** Khi đạt, khi hết số lần, hoặc khi hai lần liền không khá hơn.

**Thư viện kỹ năng.** Đi xa hơn bài học bằng lời: khi một đoạn code giải được việc và **đã qua test**, cất nó lại thành một hàm có tên. Lần sau gọi luôn. Agent chơi Minecraft tên Voyager lớn lên bằng cách này.

:::hoi vi-sao tay
Để chính model chấm bài mình bằng câu "bản này tốt chưa, thang 10?". Vấn đề?
- [x] Nó thường dễ dãi với bài của mình, và điểm dao động :: Dùng tiêu chí cụ thể có thể trả lời có hoặc không, tốt nhất là để code hoặc một model khác chấm. Phase 11 có bài riêng về việc này.
- [ ] Không có vấn đề gì, vì nó hiểu bài đó rõ hơn bất cứ ai :: Đây là lỗi phổ biến nhất.
- [ ] Model không cho điểm được :: Nó cho điểm rất vui vẻ, đó mới là vấn đề.
:::

# 4. Có sổ và không có sổ
> Đề: viết một mật khẩu hợp lệ. Luật ẩn chỉ lộ ra khi bị từ chối.

:::thuat khoa=vong-phan-tinh
## Thử, chấm, ghi sổ
goi: lam(ghi_so, max_lan)
nhap: ghi_so = True :: Có ghi sổ kinh nghiệm không
nhap: max_lan = 7 :: Số lần được thử
mau: Không ghi sổ, chỉ nhớ lỗi vừa rồi | ghi_so=False
mau: Bị dừng sớm | max_lan=3
kiem: isinstance(ghi_so, bool) and 1 <= max_lan <= 10 :: ghi_so là True hoặc False, tối đa 10 lần.
ve: tu {"bản nháp": nhap_, "điểm": diem, "tốt nhất": tot} | sang=["bản nháp"] | ten=Lần này
ve: hang so_tay | sang=[len(so_tay) - 1] if so_tay else [] | ten=Sổ, đưa vào prompt lần sau
ve: bang [[l, n, d] for l, n, d in lich] | cot=["lần", "bản nháp", "đạt mấy luật"] | o=(len(lich) - 1, 2) if lich else None | ten=Các lần đã thử
---
LUAT = [("dài từ 8", lambda m: len(m) >= 8), ("có số", lambda m: any(c.isdigit() for c in m)), ("có chữ hoa", lambda m: m != m.lower()), ("có dấu !", lambda m: "!" in m)]
SUA = {"dài từ 8": lambda m: m + "abcd", "có số": lambda m: m + "7", "có chữ hoa": lambda m: m.capitalize(), "có dấu !": lambda m: m + "!"}
#%%
def lam(ghi_so, max_lan):
    so_tay, lich, tot, nhap_, diem = [], [], 0, "", 0
    for lan in range(1, max_lan + 1):
        nhap_ = "bimat"
        for bai in so_tay:
            nhap_ = SUA[bai](nhap_)  #= Viết bản nháp, áp dụng từng bài học trong sổ  #: Áp dụng "{bai}": {nhap_}.
        sai = [t for t, f in LUAT if not f(nhap_)]
        diem = len(LUAT) - len(sai)
        tot = max(tot, diem)
        lich.append((lan, nhap_, f"{diem}/4"))  #= Chấm bằng luật thật  #: Lần {lan}: "{nhap_}" đạt {diem}/4 luật.
        if not sai:  #= Đạt hết chưa  #: || Đạt cả bốn, dừng. || Bị từ chối vì: {sai[0]}.
            return nhap_  #= Xong  #: Xong sau {lan} lần.
        so_tay = so_tay + [sai[0]] if ghi_so else [sai[0]]  #= Ghi bài học  #: {'Thêm "' + sai[0] + '" vào sổ, giờ có ' + str(len(so_tay)) + ' bài học.' if ghi_so else 'Chỉ nhớ lỗi vừa rồi: "' + sai[0] + '". Những lỗi trước đã quên.'}
    return None  #: Hết {max_lan} lần, tốt nhất đạt {tot}/4. {'Sửa lỗi này lại mắc lỗi kia, đi vòng tròn.' if not ghi_so else ''}
:::

# 5. Tự code: vòng tự cải thiện
> Biết dừng, và biết giữ bản tốt nhất.

:::code vong-phan-tinh
:::

# 6. Trong AI: tự soát có giúp không
> Phụ thuộc hoàn toàn vào chất lượng người chấm.

:::chay chat_luong_nguoi_cham.py
import random
r = random.Random(0)
def chay(bat, oan, lan=3, p_dung=0.6, p_sua=0.5, p_hong=0.4):  #: `bat`: khả năng thấy được bài sai. `oan`: khả năng chê nhầm bài đúng.
    dung = r.random() < p_dung  #: Bản nháp đầu đúng 60%.
    for _ in range(lan):
        bi_che = r.random() < (oan if dung else bat)
        if not bi_che:  #: Người chấm cho qua thì dừng.
            break
        if dung:
            dung = r.random() > p_hong  #: Sửa một bài **đang đúng** thì có 40% làm hỏng nó.
        else:
            dung = r.random() < p_sua  #: Sửa một bài sai thì 50% thành đúng.
    return dung
def ti_le(bat, oan):  #: Chạy 20 nghìn lần rồi lấy tỉ lệ đúng.
    return sum(chay(bat, oan) for _ in range(20000)) / 20000
print(f"không soát lại: {ti_le(0, 0):.0%} đúng")
nguoi_cham = [  #: Mỗi người chấm có hai con số: bắt được bài sai, và chê oan bài đúng.
    ("chạy test thật", 0.95, 0.02),
    ("model khác chấm theo tiêu chí", 0.7, 0.15),
    ("tự hỏi mình 'chắc chưa?'", 0.3, 0.3),
    ("người chấm khó tính, chê mọi thứ", 0.9, 0.7),
]
for ten, b, o in nguoi_cham:
    print(f"{ten:36} {ti_le(b, o):.0%} đúng")
:::

Tự hỏi mình "chắc chưa?" không hơn gì không soát. Người chấm chê mọi thứ chỉ khá hơn chút ít, vì nó bắt sửa luôn cả những bài đang đúng. Đáng tiền nhất là khả năng **phân biệt** đúng sai.

# 7. Lỗi hay gặp
> Sổ tay cũng có thể thành rác.

:::hoi loi-1 tay
Sau hai tháng, sổ kinh nghiệm có 400 dòng, nhiều dòng trái ngược nhau. Agent kém đi. Làm gì?
- [x] Gộp, bỏ dòng cũ và dòng không ai dùng, giữ vài chục dòng, ghi ngày :: Coi sổ như code: có dọn dẹp, có xem lại. Tốt nhất là đo: thêm một dòng thì tỉ lệ xong việc có tăng không.
- [ ] Mua model có context lớn hơn để đọc được hết cả 400 dòng, càng nhiều kinh nghiệm càng tốt :: Vẫn đọc phải lời khuyên mâu thuẫn.
- [ ] Xóa sạch :: Mất cả những dòng quý.
:::

:::hoi loi-2
Trả về bản cuối. In ra gì?
```
diem = {"v1": 6, "v2": 9, "v3": 7}
cuoi = list(diem)[-1]
tot = max(diem, key=diem.get)
print(cuoi, tot)
```
- [ ] v3 v3 :: 7 không phải điểm cao nhất.
- [x] v3 v2 :: Lần sửa thứ ba làm hỏng. Luôn lưu bản tốt nhất kèm điểm của nó.
- [ ] v2 v2 :: Phần tử cuối là v3.
:::

# 8. Bài tập
> Bài cuối là thư viện kỹ năng biết tự kiểm tra trước khi cất.

:::baitap so-tay-agent hop-nhat-bai-hoc kho-ky-nang
:::

# 9. Kiểm tra
> Nhớ cuốn sổ của người thợ.

:::giaithich giai-thich
Vòng tự cải thiện của một agent gồm những gì? Vì sao cần tín hiệu từ bên ngoài?
- Làm bản nháp, chấm, ghi lại nguyên nhân hỏng thành một câu, làm lại với bài học đó.
- Chấm bằng test, schema hay kết quả thật vì model dễ dãi và không nhất quán khi tự chấm mình.
- Giữ bản tốt nhất chứ không phải bản cuối, dừng khi đạt, hết lượt hoặc không khá hơn.
- Bài học và kỹ năng đã kiểm chứng được cất lại cho phiên sau, và phải dọn dẹp định kỳ.
:::

:::hoi kt-1 tay
Việc nào hợp với vòng tự sửa nhất?
- [x] Viết hàm có bộ test :: Tín hiệu rõ, rẻ, lặp lại được.
- [ ] Đoán giá cổ phiếu ngày mai :: Không có gì để chấm ngay bây giờ.
- [ ] Viết thơ hay hơn :: "Hay hơn" thì ai chấm?
:::
