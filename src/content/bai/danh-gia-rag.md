---
title: Đánh giá RAG từng khâu
phase: 10
order: 10
summary: Một con số chung không nói phải sửa gì. Đo khâu tìm, đo độ bám nguồn, đo câu trả lời, rồi bỏ thử từng thứ.
pattern: đo riêng từng khâu, đổi một thứ mỗi lần
needs: [rerank, cha-con, danh-gia-agent]
mainTask: bo-do-rag
lab:
  id: danh-gia-rag
  title: Bốn con số cho một câu trả lời
  text: Tách câu trả lời thành từng ý rồi đối chiếu với tài liệu và với đáp án.
sources:
  - "RAGAS | https://arxiv.org/abs/2309.15217 | Bộ thước đo faithfulness, answer relevance, context relevance"
  - "ARES | https://arxiv.org/abs/2311.09476 | Đánh giá RAG với ít nhãn của người"
---

# 1. Quán ăn bị chê
> "Đồ ăn dở." Bếp trưởng cần biết gì để sửa?

:::hoi doan-1 tay
RAG của bạn đúng 64%. Bước tiếp theo?
- [ ] Đổi sang model lớn hơn, vì 64% nghĩa là model hiện tại không đủ sức :: Nếu lỗi ở khâu tìm thì vô ích.
- [x] Tách 36% câu sai xem hỏng ở khâu nào: tìm thiếu, đọc sai, hay kho không có :: Mỗi loại sửa một cách khác hẳn. "Đồ ăn dở" phải thành "canh mặn" thì mới sửa được.
- [ ] Viết lại prompt :: Có thể đúng, có thể vô ích, chưa biết.
:::

:::hoi nhac-1 tay
Nhắc bài Metric cho phân loại. Precision và recall của khâu tìm nghĩa là gì?
- [x] Precision: trong các đoạn lấy ra, bao nhiêu đoạn có ích. Recall: trong các đoạn cần thiết, lấy được bao nhiêu :: Với RAG, recall thường quan trọng hơn: thiếu thì không cứu được, thừa thì chỉ tốn.
- [ ] Precision là tốc độ tìm, còn recall là số lần phải tìm lại cho tới khi ra được đoạn đúng :: Không phải.
- [ ] Hai thứ như nhau :: Lấy cả kho thì recall 100%, precision gần 0.
:::

# 2. Chấm bài thi mở sách
> Thầy chấm ba thứ: mở đúng trang chưa, có chép đúng sách không, và có trả lời đúng câu hỏi không.

- Mở đúng trang nhưng chép sai: lỗi **bám nguồn**.
- Chép rất đúng, nhưng từ trang sai: lỗi **tìm**.
- Mở đúng, chép đúng, nhưng nói chuyện khác với câu hỏi: lỗi **trả lời**.

# 3. Năm con số
> Hai số cho khâu tìm, ba số cho khâu viết.

## Vì sao phải chấm từng khâu

Chatbot trả lời sai. Sửa gì? Có người đổi model, có người đổi cỡ đoạn, có người viết lại prompt. Không đo từng khâu thì tất cả chỉ là đoán.

## Tính tay một câu

Câu hỏi: "Nghỉ bao nhiêu buổi thì bị cấm thi, có ngoại lệ không?"

**Đáp án chuẩn** có 2 ý: (a) quá 20% số buổi, (b) trừ khi có giấy bệnh viện.

**Các đoạn lấy ra** chỉ chứa ý (a).

**Câu trả lời**: "Nghỉ quá 20% số buổi thì bị cấm thi. Có thể xin thi bù vào tuần sau." Gồm 2 ý: (a), và (c) thi bù.

- Context recall: đoạn lấy ra ủng hộ 1 trong 2 ý của đáp án: **0,5**. Khâu tìm bỏ sót.
- Faithfulness: 1 trong 2 ý đã nói có trong tài liệu: **0,5**. Ý (c) là bịa.
- Correctness: trả lời được 1 trong 2 ý: **0,5**.

Hai việc phải sửa, ở hai khâu khác nhau: làm sao để tìm ra cả đoạn ngoại lệ, và làm sao để model đừng thêm chuyện thi bù.


Tách câu trả lời thành các **ý** nhỏ, mỗi ý kiểm được đúng hay sai.

**Khâu tìm** (cần biết đoạn nào là đúng):

- *Context recall*: phần đáp án chuẩn được các đoạn lấy ra ủng hộ.
- *Context precision*: đoạn có ích có nằm trên đầu không.

**Khâu viết:**

- *Faithfulness* (bám nguồn): số ý trong câu trả lời được tài liệu ủng hộ, chia tổng số ý.

$$
\text{faithfulness} = \frac{\text{số ý có trong tài liệu}}{\text{số ý đã nói}}
$$

- *Answer relevance*: có trả lời đúng cái được hỏi không.
- *Correctness*: so với đáp án chuẩn.

Đọc **theo cặp** thì mới biết phải sửa gì:

| Recall khâu tìm | Bám nguồn | Kết luận |
| --- | --- | --- |
| Thấp | Cao | Sửa khâu tìm. Model ngoan, chỉ là không được đưa đúng thứ |
| Cao | Thấp | Model bịa. Sửa prompt, hoặc bỏ bớt đoạn thừa |
| Thấp | Thấp | Sửa khâu tìm trước, rồi đo lại |
| Cao | Cao mà vẫn sai | Tài liệu sai hoặc cũ, hoặc đáp án chuẩn sai |

**Bỏ thử từng thứ** (*ablation*): bật đủ mọi thành phần, rồi tắt **từng cái một** và đo lại. Tắt mà điểm không đổi thì bỏ hẳn nó đi: đỡ tiền, đỡ chậm, đỡ chỗ hỏng.

**Câu hỏi không có đáp án** phải chiếm một phần của bộ thử, 10 tới 20%.

:::hoi vi-sao tay
Faithfulness 100% có nghĩa là câu trả lời đúng?
- [ ] Đúng, vì mọi ý trong câu trả lời đều có nguồn trong tài liệu :: Nguồn cũng có thể sai, cũ, hoặc lạc đề.
- [x] Không, chỉ nghĩa là nó không thêm thắt gì so với tài liệu được đưa :: Đưa nhầm quy chế 2019, nó chép lại rất trung thành. Trung thành và đúng là hai chuyện.
- [ ] Đúng, nếu dùng model lớn :: Không liên quan tới cỡ model.
:::

# 4. Chấm một câu trả lời
> Các ý viết bằng chữ cái cho gọn.

:::thuat khoa=bo-do-rag
## Đối chiếu từng ý
goi: cham(tra_loi, tai_lieu, dap_an)
nhap: tra_loi = ["A", "B", "X"] :: Các ý trong câu trả lời
nhap: tai_lieu = ["A", "B", "C", "D"] :: Các ý trong tài liệu được đưa
nhap: dap_an = ["A", "B", "E"] :: Các ý của đáp án chuẩn
mau: Ngoan nhưng thiếu tài liệu | tra_loi=["A"] | tai_lieu=["A", "D"]
mau: Tài liệu đủ mà vẫn bịa | tra_loi=["X", "Y"] | tai_lieu=["A", "B", "E"]
mau: Chép tài liệu sai | tra_loi=["Z"] | tai_lieu=["Z"]
kiem: all(isinstance(d, list) and 1 <= len(d) <= 6 for d in (tra_loi, tai_lieu, dap_an)) :: Mỗi bên 1 tới 6 ý.
ve: hang tra_loi | sang=[i] if ben == "tl" else [] | ten=Câu trả lời
ve: hang tai_lieu | sang=[k for k, y in enumerate(tai_lieu) if y == nay] | ten=Tài liệu được đưa
ve: hang dap_an | sang=[i] if ben == "da" else [] | ten=Đáp án chuẩn
ve: tu so | ten=Điểm
---
#%%
def cham(tra_loi, tai_lieu, dap_an):
    so, nay, ben, i, bam, phu = {}, None, "", None, 0, 0
    for i, nay in enumerate(tra_loi):
        ben = "tl"
        bam += nay in tai_lieu  #= Ý này có trong tài liệu không  #: "{nay}" {'có trong tài liệu.' if nay in tai_lieu else 'KHÔNG có trong tài liệu: model tự thêm' + (', tình cờ đúng.' if nay in dap_an else '.')}
    so["bám nguồn"] = round(bam / len(tra_loi), 2)
    for i, nay in enumerate(dap_an):
        ben = "da"
        phu += nay in tai_lieu  #= Đáp án cần ý này, tài liệu có không  #: Cần "{nay}": {'khâu tìm đã đưa tới.' if nay in tai_lieu else 'khâu tìm bỏ sót.'}
    so["recall khâu tìm"] = round(phu / len(dap_an), 2)
    ben, nay, i = "", None, None
    dung = len(set(tra_loi) & set(dap_an))
    so["đúng so với đáp án"] = round(2 * dung / (len(set(tra_loi)) + len(set(dap_an))), 2)
    b, r, d = so.values()
    return so  #: {'Trung thành với tài liệu, mà tài liệu không có đáp án. Sửa khâu tìm.' if b == 1 and r < .5 else 'Có đủ tài liệu mà vẫn bịa. Sửa khâu viết.' if r >= .8 and b < .5 else 'Cả hai khâu đều có chỗ sửa: ' + ('khâu tìm yếu hơn.' if r < b else 'khâu viết yếu hơn.' if b < r else 'ngang nhau.')}
:::

# 5. Tự code: bộ đo và chẩn đoán
> Người phán xét từng ý được đưa vào từ ngoài: LLM, NLI hay người.

:::code bo-do-rag
:::

# 6. Trong AI: bỏ thử từng thành phần
> Notebook dựng RAG trên kho bài học này, có hybrid, ngữ cảnh đề mục, và đo thật khi tắt từng thứ.

:::notebook llm-rag-danh-gia
:::

Đọc kết quả chạy sẵn trên 40 câu: tắt tìm theo nghĩa mất 0,10 MRR, tắt tìm theo chữ mất 0,12, cả hai đáng giữ. Ghép tiêu đề vào đoạn trông có ích (0,06) nhưng khoảng tin cậy còn chứa số 0, nên chưa dám nói chắc.

Và một cái bẫy: giám khảo cho qua câu "KV cache tiết kiệm bộ nhớ". Câu đó **sai**, KV cache tốn thêm bộ nhớ để đổi lấy thời gian. Vì vậy con số bám nguồn 81% chưa đáng tin bằng nó trông. Phase 11 có hẳn một bài về việc chấm giám khảo.

# 7. Lỗi hay gặp
> Tự chấm mình rất cao.

:::hoi loi-1 tay
Bộ câu hỏi thử được LLM sinh ra từ chính các đoạn văn trong kho. Recall 97%. Ra thật còn 60%. Vì sao?
- [x] Câu hỏi sinh ra dùng lại đúng từ ngữ của đoạn văn, dễ hơn câu hỏi của người thật nhiều :: Dùng để khởi động thì được. Rồi phải thay dần bằng câu hỏi thật từ log, nhất là những câu đã trả lời sai.
- [ ] Người dùng thật hỏi dở, hỏi thiếu chữ, nên phải hướng dẫn họ cách đặt câu hỏi cho đúng :: Họ hỏi như họ vẫn hỏi.
- [ ] Máy chủ thật chậm hơn :: Không ảnh hưởng tới recall.
:::

:::hoi loi-2
Chia trung bình khi có câu không có đáp án. In ra gì?
```
ket = [1.0, 0.5, None, None]
co = [k for k in ket if k is not None]
print(sum(co) / len(co), sum(k or 0 for k in ket) / len(ket))
```
- [x] 0.75 0.375 :: Hai cách tính ra hai câu chuyện khác nhau. Câu không có đáp án phải báo cáo **riêng**: tỉ lệ từ chối đúng.
- [ ] 0.75 0.75 :: Mẫu số khác nhau.
- [ ] Báo lỗi :: `None or 0` là 0.
:::

# 8. Bài tập
> Bài cuối dựng bảng bỏ thử, thứ thuyết phục nhất trong một báo cáo.

:::baitap ndcg loc-cau-sinh cat-bo-tung-khau
:::

# 9. Kiểm tra
> Nhớ thầy chấm bài thi mở sách.

:::giaithich giai-thich
RAG của bạn trả lời sai 30% câu hỏi. Bạn đo những gì để biết phải sửa ở đâu?
- Recall của khâu tìm: đoạn cần thiết có được đưa vào prompt không.
- Độ bám nguồn: bao nhiêu ý trong câu trả lời thật sự có trong tài liệu được đưa.
- Đọc hai số theo cặp để phân biệt lỗi tìm, lỗi bịa, và lỗi do tài liệu sai hoặc cũ.
- Bỏ thử từng thành phần để biết cái nào đáng giữ, và có cả câu hỏi không có đáp án trong bộ thử.
:::

:::hoi kt-1 tay
Tắt rerank: đúng 78% xuống 77% (trên 300 câu), nhanh hơn 0,8 giây. Quyết định?
- [ ] Giữ rerank, vì 78 lớn hơn 77 và chất lượng luôn quan trọng hơn tốc độ :: Ba câu trên 300, nằm trong nhiễu.
- [x] Bỏ rerank, trừ khi đo với nhiều câu hơn cho thấy khác :: Nhanh hơn, rẻ hơn, ít chỗ hỏng hơn. Đó là kết quả tốt của một phép bỏ thử.
- [ ] Tắt hết mọi thứ :: Mới chỉ thử một thứ.
:::
