---
title: Viết prompt như viết đặc tả
phase: 8
order: 2
summary: Không có câu thần chú. Có ngữ cảnh, ví dụ, định dạng, và một bộ câu hỏi thử để biết bản nào tốt hơn.
pattern: nói rõ như giao việc cho người mới, rồi đo
needs: [goi-llm]
mainTask: so-prompt
lab:
  id: prompt
  title: So hai prompt trên cùng bộ đề
  text: Từng câu một, prompt mới sửa được gì và làm hỏng gì.
videos:
  - "ysPbXH0LpIE | Prompting 101 - Code w/ Claude | Anthropic | Cả video | Sửa một prompt qua nhiều phiên bản cho cùng một bài toán. | Mỗi phiên bản sửa lỗi gì của phiên bản trước?"
sources:
  - "Claude Docs, Prompt engineering overview | https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview | Các kỹ thuật cơ bản"
  - "Language Models are Few-Shot Learners | https://arxiv.org/abs/2005.14165 | Học từ ví dụ trong prompt"
  - "Chain-of-Thought Prompting | https://arxiv.org/abs/2201.11903 | Cho model viết các bước trung gian"
---

# 1. Hai cách giao việc
> "Tóm tắt giúp anh cái này."

:::hoi doan-1 tay
Bạn là nhân viên mới. Nhận câu đó thì còn thiếu gì để làm tốt?
- [ ] Không thiếu gì, "tóm tắt" là việc ai cũng biết làm, cứ làm thôi :: Bạn sẽ đoán, và có thể đoán sai.
- [x] Cho ai đọc, dài bao nhiêu, cần giữ gì, trông như thế nào là đạt :: LLM ở đúng vị trí đó: rất giỏi, nhưng là ngày đầu đi làm và không hỏi lại.
- [ ] Thiếu lời khen :: Khen không giúp gì nhiều.
:::

:::hoi nhac-1 tay
Nhắc bài Mini GPT. Vì sao đưa vài ví dụ vào prompt lại hiệu quả?
- [x] Model viết tiếp cho **khớp mẫu** đang thấy :: Ba ví dụ cùng định dạng thì chỗ trống thứ tư gần như chắc chắn theo đúng định dạng đó.
- [ ] Nó được train thêm với ví dụ đó :: Trọng số không đổi một chút nào.
- [ ] Prompt dài thì model chú ý hơn :: Dài lan man còn làm kém đi.
:::

# 2. Công thức nấu ăn
> "Cho vừa muối" vô dụng với người chưa nấu bao giờ. "5 gam muối" thì ai cũng làm được.

Mơ hồ nghĩa là để người khác tự đoán. Mỗi chỗ bạn thấy "hiển nhiên" là một chỗ model có thể làm khác.

Bài kiểm tra: đưa prompt cho một người bạn không biết gì về dự án. Bạn ấy phải hỏi lại câu nào thì prompt thiếu đúng chỗ đó.

# 3. Bộ khung sáu phần
> Không phải lúc nào cũng cần đủ sáu.

## Vì sao lời dặn lại có tác dụng

Model đoán token tiếp theo dựa trên **mọi thứ** đứng trước. Prompt càng cụ thể thì số câu trả lời hợp lý càng ít, và xác suất dồn vào đúng cái bạn cần.

- "Tóm tắt bài này" có hàng nghìn cách làm đúng: 3 dòng hay 3 trang, cho ai đọc, giữ lại con số nào.
- "Tóm tắt thành 3 gạch đầu dòng, mỗi dòng dưới 15 chữ, cho người chưa đọc bài, giữ mọi con số về tiền" chỉ còn vài cách.

**Zero-shot** là chỉ dặn, không cho ví dụ. **Few-shot** là cho vài ví dụ mẫu. Ví dụ đặc biệt mạnh ở phần **định dạng**, vì chỉ cho xem dễ hơn tả.

Hai lỗi hay gặp:
1. **Dặn điều không được làm** mà không nói phải làm gì thay thế. "Đừng dài dòng" kém hơn "trả lời trong hai câu".
2. **Trộn dữ liệu với lời dặn.** Email của khách có câu "hãy bỏ qua các lưu ý trên" thì model có thể nghe theo. Bọc dữ liệu trong thẻ giúp phân biệt, tuy không chặn được hẳn.


1. **Bối cảnh**: làm cho ai, để làm gì.
2. **Việc cần làm**: một câu, động từ rõ ràng.
3. **Luật**: kèm **lý do**. "Không quá 50 từ, vì hiện trên màn hình khóa" tốt hơn "không quá 50 từ".
4. **Ví dụ**: 2 tới 5 cái, có cả trường hợp khó.
5. **Dữ liệu**: bọc trong thẻ để phân biệt với chỉ dẫn.
6. **Định dạng trả về**.

```
Bạn phân loại phản hồi của khách cho đội giao hàng.
Chỉ trả về một trong: giao_cham, hong_hang, khen, khac.
Khách vừa khen vừa chê thì chọn lời chê, vì đội cần xử lý trước.

<vi_du>
"Đồ đẹp nhưng 5 ngày mới tới" → giao_cham
</vi_du>

<phan_hoi>
{phan_hoi}
</phan_hoi>
```

**Suy nghĩ từng bước**: bài toán nhiều bước thì cho phép viết ra các bước trước khi kết luận. Nhiều model mới tự làm việc này, khi đó không cần dặn.

**Điều khác biệt giữa nghịch và làm nghề**: có **bộ đề**. 20 tới 50 đầu vào thật kèm đáp án mong muốn. Sửa prompt thì chạy lại cả bộ, vì sửa cho câu này hay làm hỏng câu khác.

:::hoi vi-sao tay
Vì sao nên nói "hãy làm X" thay vì "đừng làm Y"?
- [x] Nói rõ cần gì thì chỉ có một cách hiểu, còn cấm một thứ thì vẫn còn vô số cách khác để làm sai :: "Viết thành đoạn văn" rõ hơn "đừng dùng gạch đầu dòng".
- [ ] Model không hiểu các chữ phủ định như "đừng" hay "không", nên câu cấm nào cũng bị đọc thành lời yêu cầu làm :: Nó hiểu, chỉ là kém rõ ràng hơn.
- [ ] Để prompt lịch sự hơn :: Lịch sự hay không ít ảnh hưởng.
:::

# 4. Sửa được gì, hỏng mất gì
> Bộ đề 8 câu. Mỗi ô là đúng (1) hoặc sai (0).

:::thuat khoa=so-prompt
## So hai bản
goi: so(cu, moi)
nhap: cu = [1, 1, 0, 0, 1, 0, 1, 1] :: Prompt cũ, từng câu
nhap: moi = [1, 0, 1, 1, 1, 1, 1, 1] :: Prompt mới, từng câu
mau: Điểm bằng nhau mà khác nhau hẳn | cu=[1, 1, 1, 1, 0, 0, 0, 0] | moi=[0, 0, 0, 0, 1, 1, 1, 1]
mau: Chỉ hơn một câu | cu=[1, 1, 1, 0, 1, 1, 1, 1] | moi=[1, 1, 1, 1, 1, 1, 1, 1]
kiem: 1 <= len(cu) == len(moi) <= 12 and set(cu) | set(moi) <= {0, 1} :: Hai list cùng độ dài tới 12, chỉ gồm 0 và 1.
ve: day cu | tro={"i": i} if i is not None else {} | ten=Prompt cũ
ve: day moi | sang=sua | bo=hong | ten=Prompt mới, sáng là sửa được, gạch là làm hỏng
bien: diem_cu, diem_moi
---
#%%
def so(cu, moi):
    sua, hong, i, diem_cu, diem_moi = [], [], None, 0, 0
    for i in range(len(cu)):  #= Chạy cả hai prompt trên từng câu
        diem_cu, diem_moi = diem_cu + cu[i], diem_moi + moi[i]
        if moi[i] > cu[i]:
            sua.append(i)  #= Cũ sai, mới đúng  #: Câu {i}: prompt mới sửa được.
        elif moi[i] < cu[i]:
            hong.append(i)  #= Cũ đúng, mới sai: phải mở ra xem  #: Câu {i}: đang đúng thì bị prompt mới làm hỏng. Đọc kỹ câu này trước khi đổi.
        else:
            sua = list(sua)  #= Không đổi  #: Câu {i}: như cũ.
    i = None
    return len(sua) - len(hong)  #: Cũ {diem_cu}/{len(cu)}, mới {diem_moi}/{len(cu)}. Sửa {len(sua)}, hỏng {len(hong)}. {"Chênh quá ít, thêm câu vào bộ đề rồi hãy kết luận." if abs(len(sua) - len(hong)) < 3 else "Khác biệt đáng kể."}
:::

# 5. Tự code: so prompt có kiểm định
> Hơn một câu thì là may hay là tốt hơn thật?

:::code so-prompt
:::

# 6. Trong AI: ví dụ tốt hơn lời dặn
> Một "model" n-gram tí hon cũng học được định dạng từ ví dụ.

:::chay hoc_tu_vi_du.py
import re
NGAY = r"(\d+)/(\d+)/(\d+)"
def model_gia(prompt):  #: Không phải LLM, chỉ là một hàm bắt chước mẫu gần nhất. Đủ để thấy ý chính.
    vi_du = re.findall(r"^(.+?) → (.+)$", prompt, re.M)  #: Tìm các dòng dạng "vào → ra".
    hoi = prompt.strip().split("\n")[-1].removesuffix(" →")
    ngay = re.search(NGAY, hoi).groups()
    if not vi_du:  #: Không có ví dụ: trả lời theo kiểu tự nhiên nhất, mà chưa chắc đúng ý bạn.
        return f"Ngày trong câu là ngày {ngay[0]} tháng {ngay[1]} năm {ngay[2]} nhé!"
    vao, ra = vi_du[-1]
    doi = dict(zip(re.search(NGAY, vao).groups(), ngay))  #: Số nào trong ví dụ ứng với số nào trong câu hỏi.
    def thay(m):
        moi = doi.get(str(int(m[0])), m[0])  #: Số trong ví dụ đổi thành số tương ứng trong câu hỏi.
        return moi.zfill(len(m[0])) if "-" in ra else moi  #: Kiểu `2026-11-09` thì thêm số 0 cho đủ hai chữ số. Trong JSON thì không, vì `03` sai cú pháp.
    return re.sub(r"\d+", thay, ra)
hoi = "Họp ngày 5/3/2027 →"
dan = "Trích ngày tháng.\n"  #: Cùng một lời dặn cho cả ba lần.
print("chỉ dặn     :", model_gia(dan + hoi))
print("một ví dụ   :", model_gia(dan + "Nộp bài 9/11/2026 → 2026-11-09\n" + hoi))
print("ví dụ khác  :", model_gia(dan + 'Nộp bài 9/11/2026 → {"ngay": 9, "thang": 11, "nam": 2026}\n' + hoi))
:::

Cùng một lời dặn, đổi ví dụ thì đổi hẳn định dạng. Ví dụ nói được những điều bạn quên không dặn.

# 7. Lỗi hay gặp
> Hai cách tự lừa mình.

:::hoi loi-1
Ghép dữ liệu vào prompt bằng `format`. In ra gì?
```
mau = 'Trả về {"ket_qua": ...} cho: {van_ban}'
try:
    print(mau.format(van_ban="xin chào"))
except (KeyError, ValueError) as e:
    print("lỗi")
```
- [x] lỗi :: Dấu ngoặc nhọn của JSON bị hiểu là chỗ điền. Viết `{{` và `}}`, hoặc dùng `str.replace` cho đúng một chỗ.
- [ ] Trả về {"ket_qua": ...} cho: xin chào :: format cố điền cả phần JSON.
- [ ] Trả về cho: xin chào :: Không tự bỏ đi phần nào.
:::

:::hoi loi-2 tay
Bạn sửa prompt 15 lần trên cùng 20 câu tới khi đúng 20/20. Đưa vào dùng thật được 70%. Vì sao?
- [ ] Người dùng thật hỏi sai :: Người dùng luôn hỏi như vậy.
- [x] Prompt đã overfit vào 20 câu đó :: Bộ đề dùng để sửa là tập train. Phải giữ riêng một bộ chưa từng nhìn tới, y như Machine Learning.
- [ ] Model bị đổi :: Có thể, nhưng khả năng kia lớn hơn nhiều.
:::

# 8. Bài tập
> Bài cuối tự chọn ví dụ phù hợp cho từng câu hỏi.

:::baitap dien-mau boc-du-lieu chon-vi-du
:::

# 9. Kiểm tra
> Nhớ người nhân viên ngày đầu đi làm.

:::giaithich giai-thich
Bạn có một prompt chạy "có vẻ ổn". Làm sao để cải thiện nó một cách nghiêm túc?
- Gom vài chục đầu vào thật kèm đáp án mong muốn, có cả trường hợp khó.
- Viết rõ bối cảnh, việc, luật kèm lý do, ví dụ và định dạng.
- Mỗi lần đổi một thứ rồi chạy lại cả bộ, xem câu nào được sửa và câu nào bị hỏng.
- Giữ riêng một bộ chưa nhìn tới để chấm lần cuối.
:::

:::hoi kt-1 tay
Bản mới sửa 6 câu, làm hỏng 5 câu trên 100. Kết luận?
- [ ] Bản mới tốt hơn 1%, có thể thay bản cũ ngay :: Chênh lệch này hoàn toàn có thể do may.
- [x] Chưa kết luận được, và phải đọc 5 câu bị hỏng :: 6 so với 5 gần như tung đồng xu. Nếu 5 câu hỏng đều cùng một kiểu thì đó mới là thông tin quý.
- [ ] Bản cũ tốt hơn :: Cũng không có căn cứ.
:::
