---
title: Đọc tài liệu, khâu ai cũng coi thường
phase: 10
order: 1
summary: PDF không biết đoạn văn là gì. Rác vào từ khâu này thì mọi khâu sau đều vô ích.
pattern: lấy lại cấu trúc trước khi lấy chữ
needs: [rag-dau-tien, xu-ly-van-ban]
mainTask: bo-dau-trang
lab:
  id: doc-tai-lieu
  title: Gỡ đầu trang và số trang
  text: Dòng nào lặp lại ở nhiều trang thì là khung, không phải nội dung.
sources:
  - "Docling | https://github.com/docling-project/docling | Bộ đọc tài liệu mã nguồn mở, giữ được bảng và bố cục"
  - "pypdf, Extract text | https://pypdf.readthedocs.io/en/stable/user/extract-text.html | Vì sao lấy chữ từ PDF lại khó"
---

# 1. Bản photo của bản photo
> Bạn học bằng tờ đề cương photo mờ, thiếu mất nửa trang. Học giỏi tới đâu cũng sai chỗ đó.

:::hoi doan-1 tay
RAG trả lời sai về bảng học phí. Bạn mở đoạn văn đã lưu ra xem: `Ngành CNTT Kinh tế 1.250 980 Tín chỉ`. Lỗi ở đâu?
- [ ] Model kém, không hiểu nổi bảng học phí nên phải đổi sang model khác :: Bạn đọc đoạn đó cũng không biết 1.250 là của ngành nào.
- [x] Khâu đọc: bảng bị ép thành một dòng, mất quan hệ hàng cột :: Không mô hình embedding hay LLM nào khôi phục được thứ đã mất ở đây.
- [ ] Khâu tìm :: Nó tìm đúng đoạn rồi.
:::

:::hoi nhac-1 tay
Nhắc bài RAG đầu tiên. Khi RAG sai, bước gỡ lỗi đầu tiên là gì?
- [x] In ra các đoạn được đưa vào prompt và tự đọc :: Chín trên mười lần bạn sẽ thấy ngay vấn đề, và nó thường nằm ở bài hôm nay.
- [ ] Đổi sang model mạnh hơn rồi hỏi lại câu đó :: Để sau.
- [ ] Tăng số đoạn :: Thêm rác.
:::

# 2. PDF là một tờ giấy, không phải một văn bản
> File Word nói "đây là một đoạn văn". File PDF nói "vẽ chữ K ở tọa độ (72, 540)".

PDF sinh ra để **in**, không phải để đọc bằng máy. Nó không biết đâu là đoạn văn, bảng, hay tiêu đề. Đọc PDF là nhìn vị trí các mẩu chữ rồi **đoán lại** cấu trúc.

Giống như nhặt các mẩu báo bị xé vụn và ghép lại: nhìn cỡ chữ để biết đâu là tít, nhìn cột để biết đọc xuống trước hay sang ngang trước.

# 3. Những thứ phải xử lý
> Theo thứ tự hay gặp với tài liệu tiếng Việt.

## Nhìn tận mắt cái hỏng

Một trang PDF hai cột, máy đọc ngang qua cả hai:

```
Điều 5. Sinh viên nghỉ quá          Điều 6. Học phí đóng trước
20% số buổi thì không được          ngày 15 của tháng đầu học
dự thi.                             kỳ.
```

Ra thành: *"Điều 5. Sinh viên nghỉ quá Điều 6. Học phí đóng trước 20% số buổi thì không được ngày 15 của tháng đầu học dự thi. kỳ."*

Đoạn này đem đi nhúng thì vector chẳng nói về chuyện gì. Hỏi "đóng học phí trước ngày nào" thì model có thể trả lời "trước 20%". Không prompt nào cứu được.

:::chay bang_thanh_cau.py
bang = [  #: Một bảng đọc ra từ PDF: hàng đầu là tên cột.
    ["Ngành", "Học phí", "Số tín chỉ"],
    ["CNTT", "1.250 nghìn", "150"],
    ["Kế toán", "980 nghìn", "130"],
]
print("cắt thô  :", " ".join(bang[2]))  #: Đứng một mình thì "980 nghìn" là cái gì?
dau, *hang = bang  #: Tách hàng tiêu đề ra khỏi phần còn lại.
for h in hang:
    phan = [f"{cot} là {o}" for cot, o in zip(dau[1:], h[1:])]  #: Ghép mỗi ô với tên cột của nó.
    print("thành câu:", f"{dau[0]} {h[0]}: " + ", ".join(phan) + ".")  #: Câu này tự đứng một mình được, nên tìm được.
:::


| Loại rác | Hậu quả | Cách xử lý |
| --- | --- | --- |
| Đầu trang, chân trang, số trang | Chen giữa câu, lặp ở mọi đoạn | Dòng lặp ở nhiều trang thì bỏ |
| Xuống dòng giữa câu | Câu bị cắt đôi | Nối khi dòng trước chưa hết câu |
| Hai cột | Đọc ngang thành câu vô nghĩa | Tìm khe trống ở giữa, đọc hết cột trái trước |
| Bảng | Mất quan hệ hàng cột | Mỗi hàng thành một câu đủ nghĩa |
| Bản scan | Không có chữ nào | OCR, rồi kiểm lại |
| Phông cũ (TCVN3, VNI) | `T«i yªu ViÖt Nam` | Nhận ra và chuyển bảng mã |
| Dấu tổ hợp | Hai chữ "ế" khác byte | Chuẩn hóa NFC |

**Bảng** là chỗ mất nhiều nhất. Cách đơn giản mà rất hiệu quả: biến mỗi hàng thành một câu, chép cả tên cột vào: "Ngành CNTT: học phí 1.250 nghìn mỗi tín chỉ". Câu đó tự đứng một mình được, nên tìm được.

**Lưu cả nguồn**: tên file, số trang, đề mục. Không có thì sau này không trích dẫn được.

**Kiểm bằng mắt.** Lấy ngẫu nhiên 20 đoạn, đọc từng đoạn. Không có cách nào nhanh hơn để biết khâu này ổn chưa.

:::hoi vi-sao tay
Có thể đưa thẳng ảnh trang PDF cho một model nhìn được hình để nó chép ra chữ. Đánh đổi?
- [ ] Không có gì để mất :: Mọi thứ đều có giá.
- [x] Tốt với bảng và bố cục phức tạp, nhưng tốn tiền, và có thể chép sai một con số mà trông vẫn rất hợp lý :: OCR cũ sai thành chữ vô nghĩa, dễ thấy. Model sai thành chữ có nghĩa, khó thấy. Tài liệu có số liệu quan trọng thì phải đối chiếu.
- [ ] Model nhìn hình chưa đọc được tiếng Việt có dấu, nên mọi trang chép ra đều phải có người gõ lại dấu :: Các model mới đọc tiếng Việt khá tốt.
:::

# 4. Gỡ khung ra khỏi nội dung
> Mỗi trang là một list dòng.

:::thuat khoa=bo-dau-trang
## Dòng nào lặp lại
goi: go(trang)
nhap: trang = [["TRƯỜNG ĐH", "Điều 1. Sinh viên phải", "Trang 1"], ["TRƯỜNG ĐH", "đi học đủ.", "Trang 2"], ["TRƯỜNG ĐH", "Điều 2. Cấm thi.", "Trang 3"]] :: Các trang, mỗi trang vài dòng
mau: Không có khung | trang=[["Một câu dài", "viết tiếp."], ["Câu khác."]]
mau: Câu lặp thật bị xóa nhầm | trang=[["Cấm hút thuốc.", "Phòng A."], ["Cấm hút thuốc.", "Phòng B."], ["Cấm hút thuốc.", "Phòng C."]]
kiem: 1 <= len(trang) <= 5 and all(isinstance(t, list) and 1 <= len(t) <= 5 and all(isinstance(d, str) for d in t) for t in trang) :: Tới 5 trang, mỗi trang tới 5 dòng.
ve: bang [[f"trang {i + 1}", d, "khung" if (i, j) in khung else ""] for i, t in enumerate(trang) for j, d in enumerate(t)] | cot=["", "dòng", ""] | ten=Mọi dòng
ve: tu so | sang=[k for k, v in so.items() if v > len(trang) / 2 and len(trang) > 1] | ten=Mỗi dạng dòng có ở mấy trang
ve: hang ra | ten=Chữ sau khi gỡ và nối
---
import re
#%%
def go(trang):
    so, khung, ra = {}, [], []
    for t in trang:
        for d in {re.sub(r"\d+", "#", d) for d in t}:
            so[d] = so.get(d, 0) + 1
    so = dict(sorted(so.items(), key=lambda x: -x[1]))  #= Đổi số thành #, đếm mỗi dạng dòng có ở mấy trang  #: "Trang 1", "Trang 2" thành cùng một dạng "Trang #".
    for i, t in enumerate(trang):
        for j, d in enumerate(t):
            if len(trang) > 1 and so[re.sub(r"\d+", "#", d)] > len(trang) / 2:
                khung.append((i, j))
    khung = list(khung)  #= Có ở hơn nửa số trang thì là khung  #: Tìm được {len(khung)} dòng khung.
    for i, t in enumerate(trang):
        for j, d in enumerate(t):
            if (i, j) in khung:
                continue
            if ra and not ra[-1].endswith((".", ":", "!", "?")):
                ra[-1] += " " + d  #= Dòng trước chưa hết câu thì nối vào  #: "{ra[-1]}"
            else:
                ra.append(d)  #= Bắt đầu một đoạn mới  #: "{d}"
    return ra  #: {'Mất luôn câu "Cấm hút thuốc", một câu có nghĩa thật. Luật nào cũng có lúc sai, nên chỉ xét vài dòng đầu và cuối trang.' if any("Cấm hút" in d for t in trang for d in t) and not any("Cấm hút" in d for d in ra) else 'Câu bị ngắt qua trang đã liền lại.' if khung else 'Không có gì phải gỡ.'}
:::

# 5. Tự code: gỡ khung và nối câu
> Chỉ xét mấy dòng ở mép trang, để không xóa nhầm nội dung.

:::code bo-dau-trang
:::

# 6. Trong AI: rác làm hỏng khâu tìm bao nhiêu
> Cùng một kho, ba mức sạch.

:::chay rac_va_tim.py
import math
import random
from collections import Counter
r = random.Random(0)
AM = "ba be bi bo ca ce co da di do ga go ha he ho la le li lo ma me mi mo na ne no ra re ro sa se so ta te ti to va ve vi vo".split()
TU = [r.choice(AM) + r.choice(AM) for _ in range(1500)]  #: Bịa ra 1500 từ hai âm tiết.
kho = [[r.choice(TU) for _ in range(40)] for _ in range(400)]  #: 400 đoạn, mỗi đoạn 40 từ.
hoi = [(i, r.sample(kho[i], 4)) for i in range(400)]  #: Mỗi câu hỏi là 4 từ lấy từ một đoạn. Máy phải tìm lại đúng đoạn đó.
DAU_TRANG = "trường đại học trang quy chế đào tạo ban hành".split()
def hong(w):  #: Lỗi OCR: một phần tư số từ bị tách đôi hoặc mất chữ cuối.
    if r.random() > 0.25:
        return w
    return w[:2] + " " + w[2:] if r.random() < 0.5 else w[:-1]
def ban(kieu):
    ra = []
    for d in kho:
        d = list(d)
        if kieu != "sạch":
            d = d[:20] + DAU_TRANG + d[20:]  #: Đầu trang chen vào giữa đoạn.
        if kieu == "rất bẩn":
            d = " ".join(hong(w) for w in d).split()
        ra.append(d)
    return ra
def recall(ds, k=3):  #: Tìm bằng TF-IDF, đếm số lần đoạn đúng nằm trong 3 kết quả đầu.
    df = Counter(w for d in ds for w in set(d))
    idf = {w: math.log(len(ds) / n) for w, n in df.items()}  #: Từ có mặt ở mọi đoạn thì trọng số bằng 0. Đó là lý do đầu trang không gây hại nhiều.
    dem = [Counter(d) for d in ds]
    trung = 0
    for i, q in hoi:
        s = [sum(min(c[w], 2) * idf.get(w, 0) for w in q) / len(d) for c, d in zip(dem, ds)]
        trung += i in sorted(range(len(ds)), key=lambda j: -s[j])[:k]
    return trung / len(hoi)
for k in ("sạch", "dính đầu trang", "rất bẩn"):
    print(f"{k:16} tìm đúng trong 3 kết quả đầu: {recall(ban(k)):.0%}")
:::

Đầu trang lặp lại thì tìm vẫn được, vì từ có ở mọi đoạn gần như không có trọng lượng. Chữ bị hỏng thì mất thật. Biết loại rác nào đáng sợ để dành công sức đúng chỗ.

# 7. Lỗi hay gặp
> Âm thầm, không báo lỗi gì cả.

:::hoi loi-1 tay
Kho có 500 file PDF. Câu hỏi về 60 file luôn trả lời "không có". Không file nào báo lỗi khi nạp. Kiểm tra gì trước?
- [x] Đếm số chữ lấy được từ mỗi file :: 60 file là bản scan, lấy ra được 0 chữ. Luôn báo động khi số chữ mỗi trang thấp bất thường.
- [ ] Mô hình embedding, đổi sang loại hiểu tiếng Việt :: Nhúng chuỗi rỗng thì mô hình nào cũng như nhau.
- [ ] Tăng số đoạn lấy ra :: Không có đoạn nào để lấy.
:::

:::hoi loi-2
Hai chữ nhìn giống hệt. In ra gì?
```
import unicodedata
a, b = "thế", unicodedata.normalize("NFD", "thế")
print(a == b, len(a), len(b))
```
- [ ] True 3 3 :: Nhìn giống thôi.
- [x] False 3 5 :: Chữ ế trong b là e cộng hai dấu rời. Nhiều file PDF và máy Mac lưu kiểu này. Chuẩn hóa NFC ngay khi đọc vào.
- [ ] False 3 3 :: Độ dài cũng khác.
:::

# 8. Bài tập
> Bài cuối đọc trang hai cột cho đúng thứ tự.

:::baitap bang-sang-dong html-sang-chu thu-tu-doc
:::

# 9. Kiểm tra
> Nhớ tờ đề cương photo mờ.

:::giaithich giai-thich
Vì sao lấy chữ từ PDF lại khó? Kể vài thứ bạn phải xử lý và cách kiểm tra là đã sạch.
- PDF chỉ lưu vị trí từng mẩu chữ để in, không lưu đoạn văn, bảng hay thứ tự đọc.
- Phải gỡ đầu trang và số trang, nối câu bị ngắt, đọc đúng thứ tự cột.
- Bảng nên đổi mỗi hàng thành một câu có kèm tên cột để không mất quan hệ.
- Bản scan cần OCR, và luôn đếm số chữ mỗi trang, đọc thử ngẫu nhiên vài chục đoạn.
:::

:::hoi kt-1 tay
Nên bỏ công vào đâu trước khi RAG của bạn còn trả lời sai nhiều?
- [ ] Thử lần lượt mười mô hình embedding để tìm ra cái tốt nhất :: Hấp dẫn nhưng thường chưa phải gốc.
- [x] Đọc 20 đoạn trong kho và 20 câu trả lời sai :: Một giờ này thường chỉ ra đúng chỗ phải sửa.
- [ ] Chuyển sang GraphRAG :: Xây nhà trên cát.
:::
