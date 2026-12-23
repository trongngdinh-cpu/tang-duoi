---
title: Thiết kế công cụ cho agent
phase: 9
order: 2
summary: Cùng một model, đổi bộ công cụ là đổi hẳn kết quả. Tên, mô tả, kết quả trả về và lỗi đều là prompt.
pattern: viết hàm cho người đọc là model, không phải cho lập trình viên
needs: [agent-la-gi, dau-ra-json]
mainTask: bo-cong-cu
lab:
  id: cong-cu-cho-agent
  title: Hai bộ công cụ, một nhiệm vụ
  text: Tìm đơn mới nhất của Lan. Đếm số bước và số token của từng bộ.
sources:
  - "Writing effective tools for AI agents | https://www.anthropic.com/engineering/writing-tools-for-agents | Nguyên tắc thiết kế và cách đo"
  - "Claude Docs, Tool use | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview | Mô tả công cụ thế nào cho rõ"
---

# 1. Hộp đồ nghề
> Giao cho thợ một hộp 200 món, món nào cũng dán nhãn "dụng cụ A17".

:::hoi doan-1 tay
Agent của bạn có hàm `get_data(id, flag)`, mô tả "lấy dữ liệu". Nó hay gọi sai. Sửa gì trước?
- [ ] Đổi sang model đắt hơn để nó tự đoán ra ý của bạn :: Model đắt hơn cũng phải đoán `flag` là gì.
- [x] Đổi tên, viết mô tả, đặt tên tham số cho rõ :: `tim_don_hang(ma_khach, chi_chua_giao)`. Với model, tên và mô tả là **tất cả** những gì nó biết về hàm.
- [ ] Thêm nhiều hàm nữa :: Càng nhiều thứ giống nhau càng dễ chọn nhầm.
:::

:::hoi nhac-1 tay
Nhắc bài Quản lý context. Hàm trả về 3 000 dòng JSON thì sao?
- [x] Chiếm chỗ trong context ở **mọi** lượt sau, vừa đắt vừa làm loãng :: Trả đúng thứ cần, và cho cách lấy thêm.
- [ ] Không sao, model đọc nhanh nên vài nghìn dòng chẳng đáng là bao :: Đọc nhanh nhưng bạn trả tiền lại ở từng bước.
- [ ] API tự cắt bớt :: Không ai cắt hộ.
:::

# 2. Người bạn không quen việc
> Mẹo để viết công cụ tốt: tưởng tượng giao nó cho một người rất thông minh, mới vào làm, và **không hỏi lại được**.

Người đó đọc tên hàm có đoán ra nó làm gì không? Có biết khi nào dùng hàm này thay vì hàm kia không? Gặp lỗi "Error 422" có biết phải sửa gì không?

Lập trình viên bực mình thì mở mã nguồn ra xem. Model chỉ có dòng chữ bạn trả về.

# 3. Năm nguyên tắc
> Mỗi điều đều đo được bằng số bước và tỉ lệ xong việc.

## Cùng một việc, hai bộ công cụ

Việc: "Đơn gần nhất của Lan tới đâu rồi?"

**Bộ thô**, bọc nguyên API có sẵn:
```
get_customers(page=1)          → 50 khách, 4000 token
get_customers(page=2)          → tìm thấy Lan, id a8f3-91c2-...
get_orders(customer_id="a8f3-91c2-...")   → 30 đơn, 6000 token, chưa xếp theo ngày
get_shipment(order_id="...")   → {"status": 3}      (3 nghĩa là gì?)
```

**Bộ theo việc:**
```
don_moi_nhat(ten_khach="Lan Nguyễn")
→ "Đơn A17, đặt 12/03, đang giao, dự kiến 15/03"
```

Bốn bước thành một. Nhớ luật nhân ở bài trước: mỗi bước bớt đi là một cơ hội sai bớt đi. Số token đọc vào cũng giảm từ hơn 10 nghìn xuống vài chục.


**1. Theo việc, không theo bảng dữ liệu.** Đừng bọc từng endpoint thành một hàm. Một hàm `don_moi_nhat(ten_khach)` thay cho ba bước tìm khách, liệt kê đơn, lọc theo ngày.

**2. Kết quả ngắn và có nghĩa.** Trả `"Lan Nguyễn, 3 đơn, mới nhất 12/03"` thay vì mã `a8f3-...`. Có giới hạn, có trang kế tiếp.

**3. Lỗi là lời chỉ đường.** `"không có khách 'Lan Ng', gần giống: Lan Nguyễn (KH12), Lan Ngô (KH40)"` thay vì `404`.

**4. Khó dùng sai.** Tham số có danh sách giá trị cho sẵn, đường dẫn tuyệt đối, đơn vị ghi trong tên (`so_phut` chứ không phải `thoi_gian`).

**5. Không trùng nhau.** Nếu chính bạn phân vân nên dùng hàm nào thì model cũng vậy.

**Bao nhiêu hàm là nhiều?** Vài chục là bắt đầu hay chọn nhầm, và riêng phần mô tả đã tốn hàng nghìn token. Cách xử lý: gộp lại, hoặc cho nó một hàm `tim_cong_cu(viec)` để tra khi cần.

:::hoi vi-sao tay
Hàm `xoa_file(duong_dan)` nhận đường dẫn tương đối. Agent chuyển thư mục giữa chừng rồi xóa nhầm. Bài học?
- [ ] Dặn agent cẩn thận hơn, và nhắc lại lời dặn đó ở đầu mỗi lượt :: Dặn thì có lúc quên.
- [x] Bắt buộc đường dẫn tuyệt đối, sai thì từ chối kèm giải thích :: Thiết kế để lỗi **không xảy ra được**, giống ổ cắm chỉ cắm được một chiều.
- [ ] Bỏ hàm xóa :: Đôi khi đúng, nhưng thường vẫn cần.
:::

# 4. Hai bộ công cụ
> Thử bộ "thô" trước rồi bộ "theo việc".

:::thuat khoa=bo-cong-cu
## Đếm chi phí
goi: lam(bo)
nhap: bo = "thô" :: "thô" hoặc "theo việc"
mau: Công cụ theo việc | bo="theo việc"
kiem: bo in ("thô", "theo việc") :: Gõ thô hoặc theo việc.
ve: hang [f"{t} ({n})" for t, n in context] | sang=[len(context) - 1] if context else [] | ten=Context, số trong ngoặc là token
ve: tu {"bước": buoc, "context hiện tại": nang, "tổng token đã trả tiền": tong} | sang=["tổng token đã trả tiền"] if buoc else [] | ten=Sổ chi tiêu
---
BO = {
    "thô": [("liệt kê mọi khách", 900, "120 khách, phải tự tìm Lan"), ("lấy đơn của KH12", 700, "38 đơn, chưa sắp xếp"), ("lấy chi tiết đơn 7741", 300, "toàn mã số"), ("đổi mã trạng thái 4", 50, "4 nghĩa là đang giao")],
    "theo việc": [("đơn mới nhất của Lan", 60, "đơn 7741, đang giao, tới ngày 14/3")]}
#%%
def lam(bo):
    context, buoc, nang, tong = [("nhiệm vụ", 20)], 0, 20, 0
    for ten, n, thay in BO[bo]:  #= Model chọn một hàm
        buoc += 1
        tong += nang  #= Gửi cả context lên để model quyết định  #: Lần {buoc}: gửi {nang} token để model chọn "{ten}".
        context.append((ten, n))
        nang += n  #= Kết quả nằm lại trong context  #: Nhận {n} token: {thay}. Từ giờ lần gọi nào cũng phải cõng thêm {n} token này.
    tong += nang
    buoc += 1
    return tong  #: Lần cuối: trả lời. Tổng cộng {buoc} lần gọi model, {tong} token.
:::

# 5. Tự code: bộ công cụ biết chỉ đường
> Kiểm tên, kiểm đối số, cắt kết quả dài. Mọi lỗi đều nói rõ phải làm gì.

:::code bo-cong-cu
:::

# 6. Trong AI: lời báo lỗi đáng giá bao nhiêu
> Mô phỏng agent gõ sai tên khách, với ba kiểu báo lỗi.

:::chay gia_tri_loi_bao.py
import difflib
import random
r = random.Random(0)
TEN = ["Lan Nguyễn", "Lan Ngô", "Nam Trần", "Hà Lê", "Minh Phạm", "Mai Vũ"]
def go_sai(t):  #: Đổi ngẫu nhiên một chữ cái, như khi agent nghe nhầm tên.
    i = r.randrange(len(t))
    return t[:i] + r.choice("aeiou") + t[i + 1:]
def chay(kieu, toi_da=8):
    dich = r.choice(TEN)  #: Tên đúng, và tên agent gõ nhầm.
    doan = go_sai(dich)
    for buoc in range(1, toi_da + 1):
        if doan == dich:  #: Gõ trúng tên thì xong, ghi lại mất mấy bước.
            return True, buoc
        if kieu == "404":  #: Không biết sai ở đâu, phần lớn là gõ lại y như cũ hoặc đoán mò.
            if r.random() < 0.5:
                doan = go_sai(dich)
            elif r.random() < 0.15:
                doan = dich
        elif kieu == "không tìm thấy, hãy kiểm tra chính tả":  #: Biết là sai chính tả, đoán trúng được nhiều hơn.
            doan = dich if r.random() < 0.35 else go_sai(dich)
        else:  #: Lỗi kèm sẵn tên gần giống nhất: chỉ việc chép lại.
            doan = difflib.get_close_matches(doan, TEN, 1, 0)[0]
    return False, toi_da
for k in ("404", "không tìm thấy, hãy kiểm tra chính tả", "không có 'Lan Nguyen', gần giống: Lan Nguyễn"):
    kq = [chay(k) for _ in range(5000)]
    xong = sum(a for a, _ in kq) / 5000
    buoc = sum(b for _, b in kq) / 5000
    print(f"{k:48} xong {xong:4.0%}, trung bình {buoc:.1f} bước")
:::

Các tỉ lệ mò mẫm là giả định, nhưng hướng thì thật: thêm một dòng gợi ý vào lỗi thường có lợi hơn cả trang dặn dò trong prompt.

# 7. Lỗi hay gặp
> Hỏng ngay từ chữ ký hàm.

:::hoi loi-1 tay
Mô tả hàm: "Tìm kiếm. Trả về kết quả." Có ba hàm tìm: tài liệu, email, web. Model hay chọn web cho mọi thứ. Sửa?
- [x] Ghi rõ tìm ở đâu, dùng khi nào, và **không** dùng khi nào :: "Tìm trong tài liệu nội bộ công ty. Dùng trước tiên cho câu hỏi về quy định. Không có tin tức bên ngoài."
- [ ] Bỏ bớt hai hàm kia, chỉ giữ lại hàm tìm trên web cho gọn :: Mất khả năng.
- [ ] Đảo thứ tự các hàm :: Có thể đổi chút ít, không giải quyết gốc.
:::

:::hoi loi-2
Kết quả rỗng và lỗi trông giống nhau. In ra gì?
```
def tim(q):
    try:
        return [d for d in None if q in d]
    except Exception:
        return []
print(tim("hóa đơn"))
```
- [x] [] :: Kho hỏng mà trả về rỗng. Agent sẽ tự tin nói "không có hóa đơn nào". Lỗi phải **trông như lỗi**.
- [ ] Báo lỗi TypeError :: Đã bị nuốt mất.
- [ ] None :: Hàm trả về list.
:::

# 8. Bài tập
> Bài cuối dành cho hệ thống có hàng trăm công cụ.

:::baitap phan-trang loi-chi-duong tim-cong-cu
:::

# 9. Kiểm tra
> Nhớ người bạn thông minh không hỏi lại được.

:::giaithich giai-thich
Thế nào là một công cụ tốt cho agent? Nêu vài điều bạn sẽ làm khác so với viết API cho lập trình viên.
- Đặt theo việc cần làm, gộp nhiều bước nhỏ thành một hàm.
- Tên và mô tả nói rõ dùng khi nào, không dùng khi nào, vì model chỉ biết chừng đó.
- Kết quả ngắn, dễ đọc, có giới hạn và cách lấy thêm.
- Lỗi phải chỉ ra cách sửa, và thiết kế tham số để khó dùng sai.
:::

:::hoi kt-1 tay
Làm sao biết bộ công cụ mới tốt hơn bộ cũ?
- [ ] Đọc lại cả hai bộ, bộ nào có tên và mô tả rõ ràng, dễ hiểu hơn đối với người đọc thì bộ đó tốt hơn :: Rõ với bạn chưa chắc rõ với model.
- [x] Chạy cùng vài chục nhiệm vụ, so tỉ lệ xong, số bước, số token, rồi đọc các vết hỏng :: Đọc vết thường thấy ngay chỗ model hiểu lầm.
- [ ] Hỏi model thích bộ nào :: Nghe thú vị, nhưng không phải phép đo.
:::
