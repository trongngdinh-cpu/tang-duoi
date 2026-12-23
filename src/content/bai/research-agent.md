---
title: Xây một agent nghiên cứu
phase: 9
order: 9
summary: Từ một câu hỏi lớn tới một báo cáo có nguồn. Tách câu hỏi, tìm song song, lọc trùng, biết khi nào đủ.
pattern: mở rộng, gom lại, hỏi tiếp chỗ còn trống, dừng khi hết điều mới
needs: [lap-ke-hoach, rag-dau-tien]
mainTask: nghien-cuu
lab:
  id: research-agent
  title: Mỗi vòng thêm được bao nhiêu điều mới
  text: Đường cong bão hòa cho biết lúc nào nên thôi.
sources:
  - "How we built our multi-agent research system | https://www.anthropic.com/engineering/multi-agent-research-system | Kinh nghiệm xây hệ thống nghiên cứu thật"
  - "WebGPT | https://arxiv.org/abs/2112.09332 | Trả lời có trích dẫn bằng cách duyệt web"
---

# 1. Viết tiểu luận trong một buổi chiều
> Đề: "Xe điện ở Việt Nam có thật sự rẻ hơn xe xăng?"

:::hoi doan-1 tay
Bạn gõ cả câu đề vào ô tìm kiếm, đọc trang đầu, viết bài. Thiếu gì?
- [x] Không tách câu hỏi: giá mua, tiền sạc, bảo dưỡng, mất giá, bao nhiêu km một năm :: Mỗi câu nhỏ có nguồn riêng. Một trang duy nhất trả lời hết thì nhiều khả năng là quảng cáo.
- [ ] Không thiếu gì :: Bạn vừa chép ý của một người.
- [ ] Thiếu hình minh họa và một đoạn mở bài đủ hay để người đọc muốn đọc tiếp :: Đó là chuyện sau cùng.
:::

:::hoi nhac-1 tay
Nhắc bài RAG. Khâu nào thường là thủ phạm khi câu trả lời sai?
- [x] Khâu tìm :: Với agent nghiên cứu còn rõ hơn: nguồn dở, nguồn cũ, mười trang chép của nhau.
- [ ] Khâu viết :: Viết từ nguồn đúng thì ít khi sai.
- [ ] Khâu in ra :: Không bao giờ.
:::

# 2. Phóng viên điều tra
> Hỏi rộng, ghi sổ, thấy điều lạ thì đào tiếp, mỗi điều phải có hai người xác nhận.

Phóng viên không ghi lại cả cuộc phỏng vấn. Họ ghi **từng ý**, kèm **ai nói, khi nào**. Về nhà trải các mẩu giấy ra bàn, thấy chỗ nào trống thì gọi điện hỏi thêm.

Và khi ba nhân chứng cùng kể đúng một câu chuyện với đúng một lỗi chính tả, họ hiểu đó là **một** nguồn được chép ba lần.

# 3. Bốn việc của agent nghiên cứu
> Vòng ngoài là kế hoạch, vòng trong là tìm và ghi.

## Vì sao không chỉ "tìm một lần rồi viết"

Hỏi: "Có nên dùng HNSW cho 50 nghìn vector không?" Tìm một lần thì ra vài bài quảng cáo sản phẩm. Muốn trả lời tử tế phải biết: so hết 50 nghìn vector mất bao lâu, HNSW tốn thêm bao nhiêu RAM, dữ liệu có cập nhật thường xuyên không. Mỗi câu nhỏ đó cần một lần tìm riêng, và đọc xong câu này mới nảy ra câu kia.

## Sổ ghi trông như thế nào

| Ý | Nguồn | Trích |
|---|---|---|
| So hết 100 nghìn vector 384 chiều mất vài mili giây | bài đo của X | "..." |
| HNSW phải xây lại khi xóa nhiều | tài liệu của Y | "..." |
| (trống) RAM tốn thêm bao nhiêu? | | |

Dòng trống nói cho agent biết vòng sau phải tìm gì. Cột trích để lát nữa **kiểm lại bằng code** xem câu đó có thật trong nguồn không.


1. **Tách** câu hỏi thành 3 tới 7 câu nhỏ, mỗi câu trả lời được bằng một vài nguồn.
2. **Tìm song song**, đọc, rút ra các **ý** ngắn, mỗi ý kèm nguồn và đoạn trích gốc. Không mang cả trang vào context.
3. **Nhìn chỗ trống**: câu nào chưa có ý nào? Câu nào các nguồn nói trái nhau? Sinh câu hỏi mới cho vòng sau.
4. **Viết** từ các ý, mỗi câu có nguồn. Rồi kiểm lại: đoạn trích có thật trong nguồn không?

**Khi nào dừng?** Vẽ số ý mới của từng vòng. Đường này luôn cong xuống:

$$
\text{ý mới ở vòng } t \approx a \cdot r^{\,t}, \quad 0 < r < 1
$$

Hai vòng liền gần như không có gì mới thì thôi. Kèm ngân sách cứng về số lần tìm.

**Độc lập mới là bằng chứng.** Đếm số **tên miền khác nhau**, và để ý các đoạn văn giống nhau từng chữ. Ưu tiên nguồn gốc: cơ quan thống kê, bài báo khoa học, tài liệu chính thức. Bài tổng hợp chỉ để tìm đường tới nguồn gốc.

:::hoi vi-sao tay
Vì sao phải lưu **đoạn trích gốc** cho mỗi ý, không chỉ lưu đường link?
- [ ] Để báo cáo dài hơn và trông đáng tin hơn, vì người đọc thường thích thấy nhiều câu trích ở cuối bài :: Đoạn trích không cần in ra.
- [x] Để code tự kiểm được: đoạn này có thật trong trang không, và có đỡ được câu kết luận không :: Model hay ghép đúng link với sai nội dung. Kiểm chuỗi con thì không tốn đồng nào.
- [ ] Vì link sẽ hỏng :: Có thể, nhưng không phải lý do chính.
:::

# 4. Bao giờ là đủ
> Số là mã của từng ý. Nguồn sau hay lặp lại ý cũ.

:::thuat khoa=nghien-cuu
## Các vòng tìm
goi: tim(vong, kien_nhan)
nhap: vong = [[1, 2, 3, 4], [2, 3, 5, 6], [1, 5, 7], [2, 6], [3, 7], [8, 9]] :: Ý tìm được ở mỗi vòng
nhap: kien_nhan = 2 :: Mấy vòng liền không có gì mới thì dừng
mau: Kiên nhẫn hơn | kien_nhan=3
mau: Nguồn chép của nhau | vong=[[1, 2], [1, 2], [1, 2], [3, 4, 5]]
kiem: 1 <= len(vong) <= 8 and all(isinstance(v, list) and len(v) <= 8 for v in vong) and 1 <= kien_nhan <= 4 :: Tới 8 vòng, mỗi vòng tới 8 ý.
ve: hang da_co | sang=[k for k, y in enumerate(da_co) if y in moi] | ten=Sổ ghi ý, sáng là vừa thêm
ve: cot moi_vong | sang=[len(moi_vong) - 1] if moi_vong else [] | ten=Số ý mới của từng vòng
ve: tu {"vòng liền không có gì mới": te, "lần tìm": len(moi_vong)} | ten=Bộ đếm
---
#%%
def tim(vong, kien_nhan):
    da_co, moi_vong, moi, te = [], [], [], 0
    for t, y in enumerate(vong, 1):  #= Tìm thêm một vòng
        moi = [x for x in dict.fromkeys(y) if x not in da_co]
        da_co = da_co + moi
        moi_vong.append(len(moi))  #= Bỏ ý trùng, ghi ý mới  #: Vòng {t}: đọc {len(y)} ý, {len(moi)} ý mới.
        te = te + 1 if not moi else 0
        if te >= kien_nhan:  #= Đã đủ số vòng trống liên tiếp?  #: || Đủ rồi, dừng và viết. || {'Còn hy vọng, tìm tiếp.' if te else 'Vẫn ra điều mới, tìm tiếp.'}
            break
    moi = []
    sot = [x for v in vong[len(moi_vong):] for x in v if x not in da_co]
    return da_co  #: Có {len(da_co)} ý sau {len(moi_vong)} vòng. {f'Bỏ lỡ {len(set(sot))} ý ở các vòng sau. Không có cách dừng nào hoàn hảo, chỉ có đánh đổi.' if sot else 'Không bỏ lỡ gì.'}
:::

# 5. Tự code: vòng nghiên cứu
> Tìm và rút ý được đưa vào từ ngoài. Bạn viết phần điều phối.

:::code nghien-cuu
:::

# 6. Trong AI: đọc bao nhiêu nguồn
> Mô phỏng: 40% trang chép lại từ một nguồn, và nguồn đó sai.

:::chay bao_nhieu_nguon.py
import random
from collections import Counter
r = random.Random(0)
def trang():  #: Trả về (nguồn gốc, trang này nói gì). Sự thật là "A".
    if r.random() < 0.4:
        return "nguồn X", "B"  #: 40% số trang chép lại từ cùng một nguồn, và nguồn đó **sai**.
    goc = f"gốc {r.randrange(10 ** 6)}"  #: Còn lại là các trang tự tìm hiểu, đúng 80%.
    return goc, "A" if r.random() < 0.8 else r.choice("BC")
def bau(n, khu_trung):
    ds = [trang() for _ in range(n)]
    if khu_trung:
        ds = list(dict(ds).items())  #: Đổi sang dict thì mỗi nguồn gốc chỉ còn **một** dòng.
    dem = Counter(y for _, y in ds)
    return dem.most_common(1)[0][0] == "A"  #: Đa số nói gì thì tin nấy.
print("số trang   đếm mọi trang   mỗi nguồn gốc một phiếu")
for n in (1, 3, 5, 9, 15, 31):
    a = sum(bau(n, False) for _ in range(4000)) / 4000
    b = sum(bau(n, True) for _ in range(4000)) / 4000
    print(f"{n:6} {a:14.0%} {b:20.0%}")
:::

Đọc nhiều hơn mà không lọc trùng thì mãi không khá lên. Lọc rồi thì càng đọc càng chắc.

# 7. Lỗi hay gặp
> Báo cáo trông rất đáng tin.

:::hoi loi-1 tay
Báo cáo ghi "theo Tổng cục Thống kê, 2019" cho một con số về năm nay. Chuyện gì xảy ra?
- [x] Agent không ghi ngày của nguồn, nên không biết nó cũ :: Mỗi ý phải có ngày. Câu hỏi có yếu tố thời gian thì lọc hoặc ghi rõ "số liệu 2019".
- [ ] Tổng cục Thống kê công bố sai con số của năm nay :: Con số đúng, cho năm 2019.
- [ ] Không sao, số liệu ít đổi :: Tùy, và người đọc phải được biết.
:::

:::hoi loi-2
Lọc trùng theo URL. In ra gì?
```
ds = ["https://a.vn/x", "https://a.vn/x?utm_source=fb", "http://a.vn/x/"]
print(len(set(ds)))
```
- [ ] 1 :: Với người thì đúng là một trang.
- [x] 3 :: Máy so từng chữ. Phải đưa URL về dạng chuẩn trước khi so.
- [ ] 2 :: Cả ba chuỗi đều khác nhau.
:::

# 8. Bài tập
> Bài cuối viết báo cáo mà câu nào cũng kiểm lại được.

:::baitap chuan-hoa-url gop-bang-chung bao-cao-co-nguon
:::

# 9. Kiểm tra
> Nhớ người phóng viên và những mẩu giấy.

:::giaithich giai-thich
Thiết kế một agent nghiên cứu. Nó làm gì từ câu hỏi tới báo cáo, và làm sao để tin được báo cáo đó?
- Tách câu hỏi lớn thành các câu nhỏ, tìm và đọc song song.
- Rút thành từng ý ngắn kèm nguồn, ngày và đoạn trích gốc, bỏ trùng.
- Xem chỗ trống và chỗ mâu thuẫn để hỏi tiếp, dừng khi không còn điều mới hoặc hết ngân sách.
- Mỗi câu trong báo cáo có nguồn, code kiểm đoạn trích có thật, và chỉ tính các nguồn độc lập.
:::

:::hoi kt-1 tay
Năm trang web cùng đưa một con số, chép nguyên văn cùng một đoạn. Bao nhiêu bằng chứng?
- [ ] Năm :: Chép năm lần không làm nó đúng hơn.
- [x] Một :: Đi tìm nguồn mà cả năm trang chép lại.
- [ ] Không :: Vẫn là một nguồn, chưa chắc sai.
:::
