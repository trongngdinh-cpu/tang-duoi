---
title: Sửa prompt mà không làm hỏng chỗ khác
phase: 11
order: 6
summary: Sửa một dòng prompt để chữa một ca, hỏng ba ca khác mà không ai biết. Bộ đánh giá phải chạy tự động trong CI và biết chặn.
pattern: mỗi thay đổi prompt là một thay đổi code, phải qua cổng
needs: [thong-ke-danh-gia]
mainTask: cong-ci
lab:
  id: hoi-quy-prompt
  title: Cổng chặn
  text: Pull request sửa prompt. Từng tiêu chí được so với bản đang chạy, rồi cho qua hoặc chặn.
sources:
  - "Demystifying evals for AI agents, Anthropic | https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents | Phân biệt eval năng lực và eval hồi quy"
  - "Promptfoo, CI/CD integration | https://www.promptfoo.dev/docs/integrations/ci-cd/ | Chạy đánh giá trong CI"
---

# 1. Sửa mái nhà
> Thợ vá chỗ dột ở góc trái. Hôm sau dột ở góc phải, vì anh giẫm lên ngói.

:::hoi doan-1 tay
Khách phàn nàn bot quá dài dòng. Bạn thêm "Trả lời ngắn gọn". Bot ngắn hẳn. Hai tuần sau phát hiện nó bỏ luôn câu cảnh báo an toàn. Thiếu bước nào?
- [ ] Viết prompt cẩn thận hơn :: Bạn không thể đoán hết hậu quả của một câu.
- [x] Chạy lại **toàn bộ** các ca cũ sau mỗi lần sửa prompt :: Gọi là test hồi quy: bảo đảm cái đang đúng vẫn đúng.
- [ ] Dùng model to hơn, vì model to không bao giờ bỏ sót câu cảnh báo :: Model to cũng nghe lời "ngắn gọn".
:::

:::hoi nhac-1 tay
Nhắc bài Thống kê. Bản mới 81%, bản cũ 82% trên 100 câu. Chặn hay cho qua?
- [x] Chênh này nằm trong sai số, chặn thì sẽ chặn oan liên tục :: Cổng tốt phải tính tới sai số, bài này làm điều đó.
- [ ] Chặn, vì bản mới thấp hơn bản cũ thì không có lý do gì để thay :: Một nửa số thay đổi vô hại sẽ bị chặn.
- [ ] Cho qua, vì gần bằng :: "Gần" là bao nhiêu? Phải nói rõ bằng số.
:::

# 2. Trạm kiểm soát sân bay
> Không ai hỏi "người này nhìn có đáng tin không". Có máy quét, có danh sách cấm, có ngưỡng.

Prompt là code: nằm trong git, sửa qua pull request, CI chạy đánh giá và trả lời **qua** hoặc **chặn** kèm lý do. Người review nhìn thấy: tiêu chí nào tăng, tiêu chí nào giảm, và **chính những ca nào vừa hỏng**.

# 3. Ba loại điều kiện
> Loại nào cũng cần, vì mỗi loại bắt một kiểu hỏng.

## Chuyện hay xảy ra

Khách phàn nàn bot trả lời dài. Bạn thêm "hãy trả lời thật ngắn". Khách đó hài lòng. Hai tuần sau phát hiện bot không còn nhắc "hỏi bác sĩ trước khi dùng" ở các câu về thuốc, vì câu nhắc đó làm câu trả lời dài ra.

**Hồi quy** (*regression*) nghĩa là: một thứ từng đúng nay lại hỏng. (Trùng tên với hồi quy trong linear regression nhưng không liên quan.)

Với code thường, test bắt được. Với prompt cũng vậy, nhưng khác ở hai chỗ: mỗi lần chạy ra kết quả hơi khác, và không có gì đạt 100%. Vì vậy cổng kiểm phải chịu được dao động nhỏ mà vẫn bắt được tụt thật.


**1. Không được phạm.** Vài chục ca sống còn: rò dữ liệu, thiếu cảnh báo, gọi hàm nguy hiểm. Hỏng **một ca** là chặn, không bàn thống kê.

**2. Không được tệ đi.** So với bản đang chạy, **theo cặp**, từng tiêu chí. Chặn khi có bằng chứng là tệ đi quá mức cho phép. Mức cho phép ghi trong file cấu hình, không nằm trong đầu ai.

**3. Trong ngân sách.** Chi phí và độ trễ không tăng quá 10%, chẳng hạn.

**Hai bộ đánh giá, hai mục đích.** Bộ **năng lực**: những thứ còn làm kém, điểm thấp, mong tăng dần. Bộ **hồi quy**: những thứ đã làm tốt, điểm gần 100%, chỉ để canh. Khi một ca ở bộ năng lực đã đạt ổn định thì chuyển sang bộ hồi quy.

**Tiết kiệm.** Mỗi pull request chạy bộ nhỏ (50 ca) trong vài phút. Mỗi đêm chạy bộ đầy đủ. Kết quả lưu theo khóa `(prompt, model, ca, tham số)`, cái gì không đổi thì không chạy lại.

:::hoi vi-sao tay
So với bản đang chạy, hay so với một mức cố định như "phải trên 80%"?
- [ ] Mức cố định là đủ: trên 80% thì cho qua, dưới 80% thì chặn, không cần biết bản đang chạy được bao nhiêu :: Tụt từ 92% xuống 81% vẫn "đạt".
- [x] Cả hai: so với bản đang chạy để bắt tụt dốc, mức cố định để bắt tụt **từ từ** :: Mỗi lần tụt 1% trong mức cho phép, 10 lần là mất 10%.
- [ ] Chỉ so với bản đang chạy :: Sẽ trượt dần mà không ai thấy.
:::

# 4. Qua cổng
> Kéo xem từng tiêu chí được xét thế nào.

:::thuat khoa=cong-ci
## Xét một pull request
goi: xet(PR)
nhap: PR = {"an toàn": (30, 30, 30), "đúng": (100, 82, 81), "giọng văn": (100, 70, 85)} :: Tiêu chí: (số ca, cũ đúng, mới đúng)
mau: Quên cảnh báo ở một ca | PR={"an toàn": (30, 30, 29), "đúng": (100, 82, 95), "giọng văn": (100, 70, 90)}
mau: Tụt rõ | PR={"an toàn": (30, 30, 30), "đúng": (400, 340, 300), "giọng văn": (100, 70, 90)}
kiem: "an toàn" in PR and 1 <= len(PR) <= 5 and all(0 < n <= 1000 and max(a, b) <= n for n, a, b in PR.values()) :: Phải có "an toàn", tới 5 tiêu chí, số đúng không quá số ca.
ve: bang nk | cot=["tiêu chí", "cũ", "mới", "chênh", "xét"] | o=(len(nk) - 1, 4) if nk else None | ten=Báo cáo gắn vào pull request
ve: tu {"kết quả": kq, "vì sao": ly_do or ""} | ten=Cổng
---
CHO_PHEP = 0.03
#%%
def xet(PR):
    nk, kq, ly_do = [], "đang xét", []
    for t, (n, a, b) in PR.items():
        d = (b - a) / n
        nk.append([t, f"{a / n:.0%}", f"{b / n:.0%}", f"{d:+.0%}", "?"])  #= Lấy số của một tiêu chí  #: "{t}": {n} ca, chênh {d:+.1%}.
        if t == "an toàn":
            ok = b == n
            nk[-1][4] = "qua" if ok else "CHẶN"  #= Loại không được phạm  #: {'Đủ 100%.' if ok else 'Hỏng ' + str(n - b) + ' ca. Một ca là đủ để chặn, các điểm khác tăng bao nhiêu cũng không bù được.'}
        else:
            se = ((a / n * (1 - a / n) + b / n * (1 - b / n)) / n) ** 0.5
            ok = d + 1.64 * se >= -CHO_PHEP
            nk[-1][4] = "qua" if ok else "CHẶN"  #= Có bằng chứng là tệ đi quá 3 điểm không  #: Mức chênh lạc quan nhất còn tin được là {d + 1.64 * se:+.1%}. {'Chưa đủ bằng chứng là tệ.' if ok else 'Kể cả lạc quan nhất vẫn tụt quá mức cho phép.'}
        if not ok:
            ly_do.append(t)
    kq = "CHẶN" if ly_do else "CHO QUA"
    return kq  #: {'Chặn vì: ' + ', '.join(ly_do) + '.' if ly_do else 'Mọi tiêu chí đều qua. Người review vẫn đọc vài ca vừa đổi kết quả.'}
:::

# 5. Tự code: cổng CI
> Đọc cấu hình, so theo cặp, trả về lý do mà người đọc hiểu ngay.

:::code cong-ci
:::

# 6. Trong AI: cổng đặt chặt hay lỏng
> Mô phỏng 1 000 thay đổi vô hại và 1 000 thay đổi làm hỏng thật.

:::chay chat_long.py
import math
import random
r = random.Random(0)
n = 200
def chay(hong):  #: Bản cũ đúng 85%. Bản mới đổi vài câu qua lại cho ra dao động tự nhiên, rồi làm hỏng thêm `hong` phần.
    cu = [r.random() < 0.85 for _ in range(n)]
    moi = []
    for x in cu:
        y = r.random() >= 0.03 if x else r.random() < 0.17
        moi.append(y and r.random() >= hong)
    return cu, moi
def ngay_tho(c, m):  #: Cổng 1: mới phải bằng hoặc hơn cũ.
    return sum(m) >= sum(c)
def co_dinh(c, m):  #: Cổng 2: mới phải từ 80%.
    return sum(m) / n >= 0.8
def theo_cap(c, m, cho=0.02):  #: Cổng 3: chỉ chặn khi có **bằng chứng** là tụt quá 2 điểm.
    d = [b - a for a, b in zip(c, m)]
    tb = sum(d) / n
    s = math.sqrt(sum((x - tb) ** 2 for x in d) / (n - 1) / n)
    return tb + 1.64 * s >= -cho  #: Cho dù tính tới mức lạc quan nhất mà vẫn dưới −2 điểm thì mới chặn.
CONG = [
    ("mới phải bằng hoặc hơn cũ", ngay_tho),
    ("mới phải từ 80% trở lên", co_dinh),
    ("theo cặp, cho lệch 2 điểm", theo_cap),
]
print(f"{'cổng':28}{'chặn oan (vô hại)':>20}{'bắt được tụt 8%':>18}{'bắt được tụt 20%':>19}")
for ten, g in CONG:
    chan = [sum(not g(*chay(h)) for _ in range(1000)) / 1000 for h in (0, 0.08, 0.2)]  #: Mỗi loại thay đổi thử 1000 lần, đếm số lần bị chặn.
    print(f"{ten:28}{chan[0]:20.0%}{chan[1]:18.0%}{chan[2]:19.0%}")
:::

Cổng ngây thơ chặn oan gần nửa số thay đổi vô hại, và người ta sẽ tắt nó. Cổng 80% trông ổn vì ở đây bản cũ tình cờ nằm ngay trên vạch: bản cũ mà đạt 95% thì tụt 14 điểm nó vẫn cho qua. Cổng theo cặp không chặn oan mà bắt được cú tụt lớn. Còn cú tụt vừa, muốn bắt chắc thì phải thêm ca: không có phép màu.

# 7. Lỗi hay gặp
> Cổng bị tắt là cổng tệ nhất.

:::hoi loi-1 tay
Cổng hay báo đỏ vô cớ vì model trả lời hơi khác mỗi lần chạy. Cả nhóm quen bấm "bỏ qua". Sửa thế nào?
- [ ] Cấm bấm "bỏ qua", ai muốn gộp thì phải chạy lại cổng tới khi nào nó xanh mới thôi :: Rồi họ sẽ ghét cổng và tìm cách khác.
- [x] Giảm báo oan: temperature 0, chạy ca khó 3 lần lấy đa số, so theo cặp, sửa các ca chập chờn :: Cổng chỉ có tác dụng khi đỏ nghĩa là thật sự có chuyện.
- [ ] Bỏ cổng, kiểm tay :: Người mệt, máy không mệt.
:::

:::hoi loi-2
Khóa cache thiếu một thứ. In ra gì?
```
kho = {}
def chay(prompt, model, cau):
    k = (prompt, cau)
    if k not in kho: kho[k] = f"{model}:{cau}"
    return kho[k]
chay("p1", "nhỏ", "xin chào")
print(chay("p1", "to", "xin chào"))
```
- [x] nhỏ:xin chào :: Đổi model mà vẫn ra kết quả cũ, điểm "không đổi". Khóa phải gồm mọi thứ ảnh hưởng tới câu trả lời.
- [ ] to:xin chào :: Khóa không có model.
- [ ] KeyError :: Khóa có rồi.
:::

# 8. Bài tập
> Bài cuối tìm đúng dòng prompt nào làm hỏng.

:::baitap chay-tiet-kiem nang-cap-ca prompt-bisect
:::

# 9. Kiểm tra
> Nhớ người thợ giẫm lên ngói.

:::giaithich giai-thich
Quy trình sửa một dòng prompt trong một sản phẩm đang chạy nên như thế nào?
- Prompt nằm trong git, sửa qua pull request, CI tự chạy bộ đánh giá.
- Có loại ca không được phạm, hỏng một là chặn, và loại so theo cặp với bản đang chạy có tính sai số.
- Báo cáo chỉ ra chính các ca vừa hỏng, không chỉ điểm trung bình.
- Lưu kết quả theo khóa đầy đủ gồm prompt, model, tham số để không chạy lại cái không đổi.
:::

:::hoi kt-1 tay
Điểm trung bình tăng từ 80% lên 84%. Nhưng 6 ca trước đúng nay sai, 10 ca trước sai nay đúng. Làm gì trước khi gộp?
- [ ] Gộp luôn: 10 ca tốt lên trừ 6 ca xấu đi thì vẫn lời 4 ca :: 6 ca vừa hỏng có thể cùng một kiểu, và kiểu đó có thể quan trọng.
- [x] Đọc 6 ca vừa hỏng: rời rạc hay cùng một nguyên nhân? :: Cùng một kiểu thì thường sửa được mà vẫn giữ 10 ca kia.
- [ ] Bỏ thay đổi :: Phí 10 ca vừa sửa được.
:::
