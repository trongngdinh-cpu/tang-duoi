---
title: Viết lại câu hỏi trước khi tìm
phase: 10
order: 6
summary: Người dùng hỏi "thế còn cái kia thì sao?". Biến nó thành câu tìm được, hỏi nhiều kiểu, và đi nhiều chặng khi cần.
pattern: sửa câu hỏi rẻ hơn sửa cả kho
needs: [hybrid, research-agent]
mainTask: nhieu-cau
lab:
  id: viet-lai-cau-hoi
  title: Câu hỏi nhiều chặng
  text: Câu trả lời của chặng này là từ khóa của chặng sau.
videos:
  - "77qELPbNgxA | RAG from scratch: Part 6 (Query Translation -- RAG Fusion) | LangChain | Cả video | Ngắn, ghép nhiều câu hỏi bằng đúng công thức RRF bạn đã viết. | Viết ra 5 câu hỏi thì tiền và độ trễ tăng ở đâu?"
sources:
  - "HyDE | https://arxiv.org/abs/2212.10496 | Viết câu trả lời giả rồi tìm bằng nó"
  - "Self-Ask | https://arxiv.org/abs/2210.03350 | Tách câu hỏi nhiều chặng thành các câu nhỏ"
  - "Adaptive-RAG | https://arxiv.org/abs/2403.14403 | Chọn cách tìm theo độ khó của câu hỏi"
---

# 1. Hỏi thủ thư
> "Cho em quyển hôm trước ấy, bìa xanh, nói về mấy cái mạng."

:::hoi doan-1 tay
Trong chat: "Học phí ngành CNTT bao nhiêu?" rồi "Thế còn Kinh tế?". Đưa nguyên câu thứ hai đi tìm thì sao?
- [ ] Ra đúng học phí Kinh tế, vì hệ thống tìm kiếm nhớ câu trước :: Câu đó không có chữ "học phí".
- [x] Ra mọi thứ có chữ Kinh tế: giới thiệu khoa, lịch thi, tin tuyển sinh :: Máy tìm không đọc lịch sử chat. Phải viết lại thành "Học phí ngành Kinh tế bao nhiêu?".
- [ ] Không ra gì :: Ra rất nhiều, và sai.
:::

:::hoi nhac-1 tay
Nhắc bài Hybrid. Có ba danh sách kết quả từ ba cách hỏi khác nhau, ghép thế nào?
- [x] RRF :: Đoạn nào xuất hiện ở nhiều danh sách thì nổi lên. Hàm bạn viết nhận bao nhiêu danh sách cũng được.
- [ ] Lấy danh sách đầu tiên :: Phí hai danh sách kia.
- [ ] Cộng điểm cosine :: Các câu hỏi khác nhau cho thang điểm khác nhau.
:::

# 2. Thủ thư giỏi
> Nghe câu hỏi lủng củng, hỏi lại một câu, rồi đi thẳng tới đúng kệ.

Họ làm bốn việc trong đầu: **hiểu bạn đang nói tiếp chuyện gì**, **đổi sang từ mà sách dùng** ("mấy cái mạng" thành "mạng máy tính" hay "mạng nơ-ron"?), **nghĩ ra vài cách gọi khác**, và **tách** câu hỏi lớn thành vài câu nhỏ.

Tất cả đều là việc LLM làm tốt, với một lần gọi ngắn và rẻ.

# 3. Năm kỹ thuật
> Dùng từng cái khi có lý do, không phải dùng hết.

## Vấn đề, nhìn qua một cuộc trò chuyện

```
Người dùng:  Học phí ngành CNTT bao nhiêu?
Trợ lý:      1.250 nghìn mỗi tín chỉ.
Người dùng:  Thế còn kế toán?
```

Lấy nguyên câu "Thế còn kế toán?" đem đi tìm thì ra bài giới thiệu ngành kế toán, tuyển dụng kế toán, đủ thứ trừ học phí. Câu hỏi thật nằm ở **lượt trước**.

Viết lại: "Học phí ngành kế toán là bao nhiêu mỗi tín chỉ?". Câu này đứng một mình được, và tìm trúng ngay.

Prompt để viết lại chỉ cần vài dòng:

```
Dưới đây là cuộc trò chuyện. Viết lại câu cuối của người dùng thành một câu hỏi
đứng một mình được: thay "nó", "cái đó", "thế còn" bằng tên cụ thể.
Câu đã rõ thì giữ nguyên. Chỉ trả về câu hỏi, không giải thích.
```

Câu "đã rõ thì giữ nguyên" quan trọng: không có nó, model hay thêm thắt chi tiết mà người dùng không hề hỏi.


**1. Viết lại theo lịch sử.** Bắt buộc với mọi chatbot. Đưa vài lượt gần nhất, yêu cầu một câu hỏi **đứng một mình được**.

**2. Nhiều cách hỏi.** Sinh 3 cách diễn đạt, tìm song song, ghép bằng RRF. Tăng recall, đổi lại thêm một lần gọi model.

**3. HyDE.** Bảo model viết một **câu trả lời giả**, rồi tìm bằng nó. Câu trả lời giả giống đoạn văn trong kho hơn là câu hỏi, dù nội dung có thể sai.

**4. Rút bộ lọc.** "Thông báo học phí tháng 9 năm ngoái" gồm phần nghĩa ("thông báo học phí") và phần lọc (từ 1/9 tới 30/9 năm 2025). Phần lọc phải thành điều kiện SQL, đừng giao cho embedding.

**5. Nhiều chặng.** "Trưởng khoa của ngành có học phí cao nhất là ai?". Không đoạn nào chứa cả hai. Phải tìm ngành trước, rồi mới tìm trưởng khoa.

**Có cần tìm không?** "Cảm ơn nhé" thì không. Một bộ phân loại nhỏ ở cửa vào tiết kiệm nhiều tiền và tránh được những câu trả lời kỳ quặc.

Khi để model **tự quyết** lúc nào tìm, tìm gì, tìm thêm không, bạn có *agentic RAG*: chính là agent của Phase 9 với một công cụ tên là `tim`.

:::hoi vi-sao tay
HyDE nguy hiểm ở đâu?
- [ ] Câu trả lời giả có thể bị in thẳng ra cho người dùng :: Chỉ khi bạn viết code sai. Nó chỉ dùng để tìm.
- [x] Model bịa sai hướng thì kéo cả khâu tìm đi sai theo :: Hỏi về một sản phẩm nội bộ nó chưa từng nghe, nó tưởng là phần mềm trong khi đó là tên một tòa nhà. Nên ghép với cả câu hỏi gốc.
- [ ] Tốn bộ nhớ :: Không đáng kể.
:::

# 4. Đi từng chặng
> Kho có bốn câu ngắn. Không câu nào trả lời thẳng được.

:::thuat khoa=nhieu-cau
## Hai chặng
goi: hoi(chang, toi_da)
nhap: chang = ["ngành nào học phí cao nhất", "trưởng khoa của [1]", "email của [2]"] :: Các câu hỏi nhỏ, [1] là đáp án của câu 1
nhap: toi_da = 5 :: Số lần tìm tối đa
mau: Chỉ một chặng | chang=["ngành nào học phí cao nhất"]
mau: Đứt giữa đường | chang=["ngành nào học phí cao nhất", "phòng của [1]", "email của [2]"]
mau: Hết phép | toi_da=2
kiem: 1 <= len(chang) <= 4 and all(isinstance(c, str) for c in chang) and 1 <= toi_da <= 6 :: Tới 4 chặng.
ve: bang [[i + 1, chang[i], cau[i] if i < len(cau) else "", dap[i] if i < len(dap) else ""] for i in range(len(chang))] | cot=["", "câu nhỏ", "câu đem đi tìm", "tìm được"] | tu=[(len(cau) - 1, c) for c in range(4)] if cau else [] | ten=Các chặng
---
KHO = {"ngành nào học phí cao nhất": "CNTT", "trưởng khoa của CNTT": "TS. Hà", "email của TS. Hà": "ha@tlu.vn", "trưởng khoa của Kinh tế": "TS. Nam"}
#%%
def hoi(chang, toi_da):
    cau, dap = [], []
    for i, c in enumerate(chang):  #= Tới một câu nhỏ
        if i >= toi_da:
            return None  #= Hết phép  #: Đã tìm {toi_da} lần. Trả lời phần đã có và nói rõ còn thiếu gì.
        for j, d in enumerate(dap):
            c = c.replace(f"[{j + 1}]", d)
        cau.append(c)  #= Điền đáp án của các chặng trước vào  #: Câu đem đi tìm: "{c}".
        d = KHO.get(c)
        dap.append(d or "không có")  #= Tìm trong kho  #: {'Tìm được: ' + d + '.' if d else 'Không có. Các chặng sau dựa vào nó đều đứng lại.'}
        if d is None:
            return None  #= Thiếu mắt xích thì dừng  #: Nói "tìm được {dap[-2] if len(dap) > 1 else 'chưa gì'} nhưng không có thông tin tiếp theo", đừng để model đoán nốt.
    return dap[-1]  #: Đáp án: {dap[-1]}, qua {len(dap)} lần tìm.
:::

# 5. Tự code: hỏi nhiều kiểu
> Sinh, tìm song song, ghép, và không chết vì một nhánh hỏng.

:::code nhieu-cau
:::

# 6. Trong AI: hỏi nhiều kiểu được gì
> Mỗi cách diễn đạt lệch một kiểu. Ghép lại thì lệch triệt tiêu bớt.

:::chay nhieu_kieu_hoi.py
import numpy as np
r = np.random.default_rng(0)
n, d = 5000, 48
X = r.normal(size=(n, d))
X /= np.linalg.norm(X, axis=1, keepdims=True)  #: 5000 đoạn, mỗi đoạn một vector dài 1.
def hang(q):  #: Thứ hạng của mọi đoạn với câu hỏi `q`.
    return np.argsort(np.argsort(-(X @ q)))
def thu(so_cau, lech, lan=300):  #: Hỏi `so_cau` cách, mỗi cách lệch khỏi ý thật một kiểu.
    trung = 0
    for i in r.choice(n, lan, replace=False):
        chung = r.normal(0, 0.08, d)  #: Phần hiểu lầm mà **mọi** cách viết đều mắc. Hỏi thêm không chữa được phần này.
        s = np.zeros(n)
        for _ in range(so_cau):
            q = X[i] + chung + r.normal(0, lech, d)  #: Phần lệch riêng của từng cách viết.
            s += 1 / (61 + hang(q))  #: Ghép bằng RRF.
        trung += (s > s[i]).sum() < 5  #: Có dưới 5 đoạn xếp trên đoạn đúng, tức là nó nằm trong 5 đầu.
    return trung / lan
print("số cách hỏi   mỗi cách lệch ít   mỗi cách lệch nhiều")
for k in (1, 2, 3, 5, 8):
    print(f"{k:7}{thu(k, 0.12):19.0%}{thu(k, 0.28):20.0%}")
:::

Lợi nhất là từ một lên ba. Sau đó mỗi cách thêm vào chỉ được chút ít. Câu hỏi vốn đã rõ thì gần như chẳng được gì.

# 7. Lỗi hay gặp
> Sửa câu hỏi thành một câu hỏi khác.

:::hoi loi-1 tay
Bộ viết lại đổi "máy tính bảng có được mang vào phòng thi không" thành "quy định về laptop trong phòng thi". Vấn đề?
- [ ] Không sao, máy tính bảng và laptop gần giống nhau nên quy định cũng sẽ như nhau :: Quy định cho hai thứ có thể khác nhau.
- [x] Nó làm mất chi tiết quan trọng. Luôn tìm **cả câu gốc** cùng các câu viết lại :: Và ghi lại câu đã viết lại vào trace, để lúc sai còn biết sai từ đâu.
- [ ] Phải bỏ khâu viết lại :: Mất khả năng hiểu câu nối tiếp trong chat.
:::

:::hoi loi-2
Thay chỗ trống khi có trên 9 chặng. In ra gì?
```
c, dap = "so [1] với [10]", ["A"] + ["?"] * 8 + ["J"]
for i, d in enumerate(dap, 1):
    c = c.replace(f"[{i}]", d)
print(c)
```
- [x] so A với J :: Ngoặc vuông đóng giúp phân biệt [1] với [10]. Nếu dùng `$1` và `$10` thì `$10` bị thay thành `A0`.
- [ ] so A với A0 :: Đó là khi dấu chỗ trống không có phần đóng.
- [ ] so [1] với [10] :: Đã thay rồi.
:::

# 8. Bài tập
> Bài cuối đi nhiều chặng, có dừng và có quay đầu.

:::baitap can-tim-khong loc-tu-cau nhieu-chang
:::

# 9. Kiểm tra
> Nhớ người thủ thư giỏi.

:::giaithich giai-thich
Vì sao không nên đưa nguyên câu người dùng đi tìm? Kể vài cách xử lý câu hỏi và khi nào dùng.
- Trong chat câu hỏi hay thiếu chủ thể, phải viết lại thành câu đứng một mình được.
- Hỏi nhiều cách rồi ghép bằng RRF khi người dùng hay dùng từ khác với tài liệu.
- Điều kiện như ngày tháng, phòng ban phải thành bộ lọc chứ không để embedding đoán.
- Câu cần ghép nhiều dữ kiện thì đi nhiều chặng, mỗi chặng dùng kết quả chặng trước, và luôn tìm cả câu gốc.
:::

:::hoi kt-1 tay
"Thông báo nghỉ Tết mới nhất". Phần nào nên thành bộ lọc hoặc cách sắp xếp?
- [ ] "thông báo nghỉ Tết": lọc theo từ khóa :: Đây là phần nghĩa.
- [x] "mới nhất": sắp theo ngày giảm dần :: Embedding không biết ngày nào mới. Mọi thông báo nghỉ Tết các năm trông như nhau.
- [ ] Không phần nào :: Sẽ ra thông báo năm 2019.
:::
