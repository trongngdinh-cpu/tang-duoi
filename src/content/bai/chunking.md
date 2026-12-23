---
title: Cắt đoạn thế nào cho đúng
phase: 10
order: 2
summary: Đoạn quá nhỏ thì mất ngữ cảnh, quá to thì loãng. Cắt theo cấu trúc, và đo để chọn cỡ.
pattern: giữ nguyên đơn vị ý nghĩa lớn nhất còn vừa
needs: [doc-tai-lieu, tim-kiem-ngu-nghia]
mainTask: cat-theo-muc
lab:
  id: chunking
  title: Dao cắt đặt ở đâu
  text: Cùng một văn bản, ba cách cắt. Câu trả lời có còn nằm trọn trong một đoạn không?
videos:
  - "8OJC21T2SL4 | The 5 Levels Of Text Splitting For Retrieval | Greg Kamradt | Ba mức đầu trước, hai mức sau để tham khảo | Đi từ cắt theo số ký tự tới cắt theo nghĩa. | Mức nào đáng tiền hơn mức trước nó? Đo bằng gì?"
sources:
  - "Evaluating Chunking Strategies for Retrieval | https://www.trychroma.com/research/evaluating-chunking | Đo các cách cắt bằng recall và precision theo token"
  - "Late Chunking | https://arxiv.org/abs/2409.04701 | Nhúng cả tài liệu rồi mới cắt"
---

# 1. Cắt pizza bằng thước kẻ
> Cứ 10 cm cắt một nhát, bất kể có trúng miếng xúc xích hay không.

:::hoi doan-1 tay
"Sinh viên được nghỉ tối đa 6 buổi. ‖ Trừ trường hợp có giấy bệnh viện." Dao cắt đúng chỗ ‖. Hỏi "ốm thì nghỉ thêm được không?". Chuyện gì xảy ra?
- [ ] Vẫn trả lời đúng, vì cả hai đoạn đều nằm trong kho :: Chỉ khi may mắn lấy được cả hai đoạn.
- [x] Tìm ra đoạn đầu, trả lời "không quá 6 buổi", và sai :: Phần ngoại lệ nằm ở đoạn bên kia, mà đoạn đó đứng một mình thì không nói về nghỉ học.
- [ ] Không tìm thấy gì :: Đoạn đầu rất khớp với câu hỏi.
:::

:::hoi nhac-1 tay
Nhắc bài Tìm theo nghĩa. Một đoạn 2 000 từ nói về 8 chủ đề thì vector của nó ra sao?
- [x] Trung bình của 8 chủ đề, không gần câu hỏi nào cả :: Giống trộn tám màu thành màu nâu. Đoạn càng to càng "nâu".
- [ ] Có 8 vector, mỗi vector lo cho một chủ đề :: Mỗi đoạn một vector.
- [ ] Vector dài gấp 8 :: Số chiều cố định.
:::

# 2. Thẻ ghi nhớ
> Thẻ tốt: đọc riêng nó vẫn hiểu, và chỉ nói một chuyện.

Thẻ ghi "Trừ khi có giấy xác nhận" thì vô dụng: trừ cái gì? Thẻ chép cả chương thì cũng vô dụng: phải tìm lại trong thẻ.

Hai yêu cầu kéo về hai phía. **Đủ ngữ cảnh** đòi to. **Đúng trọng tâm** đòi nhỏ. Không có cỡ nào đúng cho mọi tài liệu, nên phải đo.

# 3. Các cách cắt
> Từ thô tới tinh.

**Cắt đều**: cứ $N$ token một đoạn, chồng $O$ token. Dễ, dùng làm mốc so sánh. Ví dụ mỗi đoạn 300 token, chồng 50: đoạn đầu lấy token 0 tới 300, đoạn hai bắt đầu lại từ 250, đoạn ba từ 500. Mỗi đoạn mới chỉ tiến thêm 250. Văn bản $L$ token ra khoảng

$$
\left\lceil \frac{L - O}{N - O} \right\rceil \text{ đoạn}
$$

Dấu $\lceil \, \rceil$ là làm tròn **lên**.

Chồng 50% nghĩa là kho to gấp đôi.

**Cắt đệ quy theo cấu trúc**: thử tách theo đề mục; mục nào còn to thì tách theo đoạn văn; còn to nữa thì theo câu. Lựa chọn mặc định tốt.

**Mang theo đường dẫn đề mục**: đoạn nằm ở `Chương 3 > Điều 12` thì ghi luôn dòng đó vào đầu đoạn trước khi nhúng. Rẻ, và thường là cải tiến lớn nhất.

**Cắt theo nghĩa**: nhúng từng câu, cắt ở chỗ hai câu liền nhau **khác nghĩa** hẳn. Nghe hay, tốn hơn, và không phải lúc nào cũng thắng cách cắt theo cấu trúc.

**Tách cỡ tìm và cỡ đọc**: tìm bằng đoạn nhỏ, đưa cho model đoạn to chứa nó. Bài Cha con sẽ làm.

**Bắt đầu từ đâu?** 200 tới 500 token, theo cấu trúc, có đường dẫn đề mục, chồng một hai câu. Rồi đo.

:::hoi vi-sao tay
Code Python thì nên cắt thế nào?
- [ ] Cứ 300 token một đoạn, cắt giống hệt như với văn bản thường :: Hàm bị cắt đôi, thiếu dòng def.
- [x] Theo hàm và class, kèm tên file, tên class và phần import :: Đơn vị ý nghĩa của code là hàm. Hợp đồng thì theo điều khoản, hội thoại thì theo lượt hỏi đáp.
- [ ] Mỗi dòng một đoạn :: Một dòng code không có ngữ cảnh.
:::

## Tính tay: cắt đều

Văn bản 1000 token, mỗi đoạn $N = 300$, chồng $O = 50$. Mỗi đoạn mới tiến thêm $300 - 50 = 250$ token.

Đoạn bắt đầu ở 0, 250, 500, 750. Đoạn cuối phủ tới 1050, đủ. Vậy **4 đoạn**. Công thức: $\lceil (1000 - 50) / 250 \rceil = \lceil 3{,}8 \rceil = 4$.

**Chồng để làm gì?** Câu trả lời dài 40 token nằm từ 290 tới 330. Không chồng thì nó bị chém đôi ở vị trí 300: đoạn một có 10 token đầu, đoạn hai có 30 token cuối, chẳng đoạn nào đủ nghĩa. Có chồng 50 thì đoạn hai bắt đầu từ 250 nên chứa trọn.

:::chay cat_deu.py
tu = [f"t{i}" for i in range(20)]
def cat(tu, N, O):
    ra = []
    for d in range(0, len(tu) - O, N - O):  #: Mỗi lần tiến `N - O`. Dừng khi phần còn lại đã nằm gọn trong đoạn trước.
        ra.append(tu[d:d + N])
    return ra
for d in cat(tu, 8, 2):
    print(d[0], "tới", d[-1], f"({len(d)} từ)")  #: Để ý từ cuối của đoạn này gặp lại ở đầu đoạn sau.
:::

# 4. Ba con dao
> Vùng sáng là câu trả lời cần tìm: buổi nghỉ và ngoại lệ của nó.

:::thuat khoa=cat-theo-muc
## Cắt và xem
goi: cat(cach, co)
nhap: cach = "đều" :: "đều", "câu" hoặc "mục"
nhap: co = 8 :: Số từ tối đa mỗi đoạn
mau: Theo câu | cach="câu"
mau: Theo mục | cach="mục" | co=20
mau: Đều nhưng to | co=16
kiem: cach in ("đều", "câu", "mục") and 4 <= co <= 30 :: Cách là đều, câu hoặc mục, cỡ từ 4 tới 30.
ve: bang [[i + 1, d, len(d.split()), "đủ" if DUNG[0] in d and DUNG[1] in d else "một nửa" if DUNG[0] in d or DUNG[1] in d else ""] for i, d in enumerate(ra)] | cot=["", "đoạn", "từ", "câu trả lời"] | tu=[(len(ra) - 1, 1)] if ra else [] | ten=Các đoạn
ve: tu {"đang gom": " ".join(dang)} | ten=Đoạn đang mở
---
VAN = [("Nghỉ học", ["Sinh viên nghỉ tối đa 6 buổi.", "Trừ khi có giấy bệnh viện."]), ("Thư viện", ["Mở cửa tới 21 giờ.", "Mượn tối đa 5 cuốn."])]
DUNG = ("6 buổi", "bệnh viện")
#%%
def cat(cach, co):
    ra, dang = [], []
    if cach == "đều":
        dv = [[w] for _, cs in VAN for c in cs for w in c.split()]
    elif cach == "câu":
        dv = [c.split() for _, cs in VAN for c in cs]
    else:
        dv = [f"[{m}] {' '.join(cs)}".split() for m, cs in VAN]
    dv = list(dv)  #= Chia thành các đơn vị không được cắt đôi  #: Cắt theo {cach}: {len(dv)} đơn vị.
    for d in dv:
        if dang and len(dang) + len(d) > co:
            ra.append(" ".join(dang))
            dang = []  #= Thêm nữa thì quá cỡ, đóng đoạn  #: Đóng đoạn {len(ra)}: "{ra[-1]}".
        dang = dang + d
    ra.append(" ".join(dang))
    dang = []  #= Đóng đoạn cuối
    du = any(DUNG[0] in d and DUNG[1] in d for d in ra)
    return ra  #: {'Có đoạn chứa trọn câu trả lời.' if du else 'Không đoạn nào chứa trọn cả quy định lẫn ngoại lệ.'}
:::

# 5. Tự code: cắt đệ quy theo cấu trúc
> Đề mục, đoạn văn, câu, rồi mới tới từ.

:::code cat-theo-muc
:::

# 6. Trong AI: đo để chọn cỡ
> Câu trả lời là một khúc liền trong văn bản. Đo xem phần lấy ra phủ được bao nhiêu và thừa bao nhiêu.

:::chay chon_co.py
import random
r = random.Random(0)
L = 20000  #: Văn bản dài 20 nghìn token.
hoi = []  #: Mỗi câu hỏi có đáp án là một khúc liền, dài từ 20 tới 150 token.
for _ in range(1500):
    s = r.randrange(L - 200)
    hoi.append((s, s + r.choice((20, 40, 80, 150))))
def do(N, O, k=3):  #: Cắt đoạn `N` token chồng `O`, lấy 3 đoạn điểm cao nhất, rồi xem được gì.
    dau = list(range(0, L - O, N - O))
    phu = thua = 0
    for a, b in hoi:
        diem = []
        for d in dau:
            chung = max(0, min(b, d + N) - max(a, d))  #: Đoạn này chứa bao nhiêu token của đáp án.
            diem.append(chung / N ** 0.5 + abs(r.gauss(0, 0.55)))  #: Đoạn càng to thì vector càng loãng, nên chia cho căn của cỡ. Cộng nhiễu, vì khâu tìm không hoàn hảo.
        lay = sorted(range(len(dau)), key=lambda i: -diem[i])[:k]
        tok = set()
        for i in lay:
            tok |= set(range(dau[i], min(L, dau[i] + N)))  #: Tập token thật sự được đưa vào prompt.
        trung = len(tok & set(range(a, b)))
        phu += trung / (b - a)  #: Đáp án được phủ bao nhiêu phần.
        thua += trung / len(tok)  #: Bao nhiêu phần của prompt là có ích.
    return len(dau), phu / len(hoi), thua / len(hoi)
print("cỡ  chồng   số đoạn   phủ câu trả lời   phần có ích trong prompt")
for N, O in ((50, 0), (100, 0), (200, 0), (200, 50), (400, 0), (400, 100), (800, 0), (1600, 0)):
    n, p, t = do(N, O)
    print(f"{N:5}{O:6}{n:10}{p:14.0%}{t:20.1%}")
:::

Phủ tốt nhất ở cỡ vừa và có chồng. Đoạn càng to thì prompt càng nhiều phần thừa, mà phần phủ lại không tăng vì vector loãng đi. Con số tốt nhất của bạn sẽ khác, nên hãy đo trên câu hỏi thật.

# 7. Lỗi hay gặp
> Đoạn văn mồ côi.

:::hoi loi-1 tay
Đoạn: "Nó áp dụng từ ngày 1/9 cho mọi đối tượng nói trên." Hỏi "quy định học phí mới áp dụng khi nào" thì không tìm ra. Sửa?
- [ ] Tăng số đoạn lấy ra từ 5 lên 50, đoạn đúng kiểu gì cũng nằm đâu đó trong 50 đoạn được đưa vào :: Đoạn này đứng thứ 300.
- [x] Thêm ngữ cảnh vào đoạn trước khi nhúng: tên tài liệu, đề mục, hoặc một câu giới thiệu :: "Quy định học phí 2026, mục Hiệu lực. Nó áp dụng từ...". Giờ thì tìm ra.
- [ ] Đổi mô hình embedding :: Không mô hình nào biết "nó" là gì.
:::

:::hoi loi-2
Chồng bằng cỡ. In ra gì?
```
N, O = 100, 100
try:
    print(len(range(0, 1000, N - O)))
except ValueError as e:
    print("ValueError")
```
- [ ] 10 :: Bước nhảy là 0.
- [x] ValueError :: Bước nhảy bằng 0. Viết bằng while thì còn tệ hơn: chạy mãi mãi. Luôn kiểm `chồng < cỡ`.
- [ ] 1000 :: Bước nhảy là 0 chứ không phải 1.
:::

# 8. Bài tập
> Bài cuối là bộ đo để chọn cách cắt bằng số liệu.

:::baitap cat-goi-dau cat-theo-nghia do-chunk
:::

# 9. Kiểm tra
> Nhớ tấm thẻ ghi nhớ.

:::giaithich giai-thich
Cắt đoạn ảnh hưởng gì tới RAG? Bạn chọn cách cắt và cỡ đoạn thế nào?
- Đoạn nhỏ thì đúng trọng tâm nhưng thiếu ngữ cảnh, đoạn to thì đủ ngữ cảnh nhưng vector loãng và tốn prompt.
- Cắt theo cấu trúc: đề mục, đoạn văn, câu, và mang theo đường dẫn đề mục.
- Bắt đầu cỡ 200 tới 500 token, chồng một hai câu.
- Chọn bằng cách đo trên câu hỏi thật: phần câu trả lời được phủ và phần thừa trong prompt.
:::

:::hoi kt-1 tay
Kho là 3 000 cặp hỏi đáp ngắn của phòng đào tạo. Cắt thế nào?
- [x] Mỗi cặp hỏi đáp là một đoạn :: Đơn vị ý nghĩa đã có sẵn. Có thể chỉ nhúng phần câu hỏi, vì người dùng sẽ hỏi giống như vậy.
- [ ] 300 token một đoạn, chồng 50 :: Trộn ba bốn cặp không liên quan với nhau.
- [ ] Mỗi câu một đoạn :: Tách câu hỏi khỏi câu trả lời.
:::
