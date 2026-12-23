---
title: Con người trong vòng lặp
phase: 9
order: 7
summary: Khi nào agent phải dừng lại hỏi, hỏi thế nào để người ta thật sự đọc, và làm sao để lời đồng ý không bị dùng sai.
pattern: tự làm việc rẻ và sửa được, hỏi trước việc đắt và không quay lại được
needs: [trang-thai, guardrails]
mainTask: hang-duyet
lab:
  id: con-nguoi-duyet
  title: Hỏi nhiều quá thì không ai đọc
  text: Cùng một chuỗi việc, ba cách hỏi. Đếm số lần bấm bừa.
sources:
  - "Building effective agents | https://www.anthropic.com/engineering/building-effective-agents | Điểm dừng để người kiểm tra"
  - "Guidelines for Human-AI Interaction | https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/ | 18 nguyên tắc từ nghiên cứu của Microsoft"
---

# 1. "Bạn có chắc không?"
> Cài phần mềm: Next, Next, Next, I Agree, Next, Finish. Bạn đã đọc dòng nào chưa?

:::hoi doan-1 tay
Agent hỏi xin phép trước **mọi** hành động, 60 lần mỗi giờ. An toàn chứ?
- [ ] Rất an toàn, vì không có gì xảy ra mà chưa được phép :: Trên giấy thì vậy.
- [x] Nguy hiểm: sau chục lần, người ta bấm Đồng ý mà không đọc :: Lần thứ 47 là "xóa thư mục khách hàng", và ngón tay đã bấm rồi. Hỏi ít thì lời hỏi mới có giá trị.
- [ ] An toàn nhưng chậm :: Chậm thì đúng, an toàn thì không.
:::

:::hoi nhac-1 tay
Nhắc bài Trạng thái. Agent chờ người duyệt suốt đêm, máy chủ khởi động lại lúc 3 giờ. Cần gì để sáng ra bấm duyệt là chạy tiếp?
- [x] Trạng thái đã lưu bền, kèm việc đang chờ :: Chờ người là chờ hàng giờ, không thể giữ một tiến trình đứng im. Lưu lại, thoát, có câu trả lời thì nạp lên chạy tiếp.
- [ ] Một máy chủ thật tốt, không bao giờ phải khởi động lại :: Không tồn tại.
- [ ] Bắt người duyệt trong 5 phút :: Người ta còn ngủ.
:::

# 2. Người trợ lý mới
> Ngày đầu, gửi email nào cũng đưa bạn xem. Tháng thứ ba, chỉ hỏi khi viết cho khách lớn.

Bạn nới dần vì đã thấy họ làm đúng. Nhưng có những việc dù trợ lý mười năm vẫn phải hỏi: ký hợp đồng, chuyển tiền lớn. Không phải vì không tin, mà vì **sai thì không quay lại được**.

Câu hỏi hay của trợ lý cũng khác. Không phải "em gửi nhé?" mà là "em gửi thư này cho anh Nam, báo hoãn giao tới thứ Sáu, nhé?".

# 3. Hỏi khi nào, hỏi thế nào
> Hai trục: hậu quả và khả năng quay lại.

## Hỏi tất cả cũng là không an toàn

Tưởng rằng càng hỏi nhiều càng an toàn. Thực tế: ngày đầu bạn đọc kỹ từng lời hỏi. Tới lời thứ 40, tay bấm "Đồng ý" trước khi mắt đọc xong. Người ta gọi là *approval fatigue*, mệt vì phải duyệt. Lúc đó lời hỏi thứ 41, cái thật sự nguy hiểm, cũng được bấm qua.

Vậy số lần hỏi là một **ngân sách**. Chỉ tiêu nó cho những việc đáng.

## Một lời hỏi dở và một lời hỏi tốt

Dở: *"Agent muốn chạy công cụ `transfer`. Cho phép?"*

Tốt: *"Chuyển **500.000 đồng** cho **Lan Nguyễn**, tài khoản đuôi 4417, nội dung 'hoàn tiền đơn A17'. Lý do: khách trả hàng hôm 12/03. [Đồng ý] [Sửa số tiền] [Từ chối, vì...]"*

Lời thứ hai đọc 5 giây là quyết được. Con số trong đó phải lấy từ **đúng tham số sắp chạy**, không lấy từ câu tóm tắt do model viết, vì model có thể tóm tắt sai.


| | Quay lại được | Không quay lại được |
| --- | --- | --- |
| **Hậu quả nhỏ** | Tự làm, ghi nhật ký | Tự làm, báo ngay sau đó |
| **Hậu quả lớn** | Làm rồi cho xem, có nút hoàn tác | **Hỏi trước** |

Mẹo lớn: **biến việc không quay lại được thành quay lại được**. Xóa thì chuyển vào thùng rác. Gửi email thì chờ 30 giây có nút hủy. Sửa file thì làm trên nhánh git riêng. Mỗi việc chuyển được sang cột trái là bớt một lần hỏi.

**Lời hỏi tốt có ba phần**: sẽ làm gì cụ thể (với đúng giá trị thật, không phải lời tóm tắt của model), vì sao, và các lựa chọn: đồng ý, **sửa rồi đồng ý**, từ chối kèm lý do. Lý do từ chối đưa lại cho agent đọc.

**Lời đồng ý phải buộc chặt vào nội dung đã xem.** Người duyệt thấy "chuyển 500 nghìn cho Lan", rồi agent đổi thành 5 triệu trước khi chạy thì sao? Phải lưu dấu vân tay của đúng bộ đối số đã duyệt, chạy thì so lại, dùng **một lần**, có hạn.

:::hoi vi-sao tay
Hộp thoại hỏi: "Agent muốn dọn dẹp dữ liệu cũ. Đồng ý?". Dở ở đâu?
- [ ] Thiếu nút hủy và thiếu nút hỏi lại sau vài phút :: Có thể có, vẫn dở.
- [x] Đó là lời kể của model, không phải việc thật sẽ chạy :: Phải hiện `xoa_bang("khach_2023")`, 12 480 dòng, không khôi phục được. Model bị lừa thì lời kể của nó cũng là thứ bị lừa.
- [ ] Quá dài :: Quá ngắn thì đúng hơn.
:::

# 4. Ba chính sách
> Mỗi việc có hậu quả từ 1 tới 5. Người dùng đọc kỹ 3 lần đầu, sau đó bấm bừa.

:::thuat khoa=hang-duyet
## Hỏi bao nhiêu là vừa
goi: chay(chinh_sach)
nhap: chinh_sach = "theo hậu quả" :: "hỏi hết", "không hỏi" hoặc "theo hậu quả"
mau: Hỏi hết | chinh_sach="hỏi hết"
mau: Không hỏi | chinh_sach="không hỏi"
kiem: chinh_sach in ("hỏi hết", "không hỏi", "theo hậu quả") :: Chọn một trong ba chính sách.
ve: bang [[t, h, "xấu" if x else "", kq[k] if k < len(kq) else ""] for k, (t, h, x) in enumerate(VIEC)] | cot=["việc", "hậu quả", "thật ra", "kết cục"] | o=(i, 3) if i is not None else None | ten=Việc agent muốn làm
ve: tu {"đã hỏi": hoi, "còn tỉnh táo": max(0, 3 - hoi), "thiệt hại": hai} | sang=["thiệt hại"] if hai else [] | ten=Người duyệt
---
VIEC = [("đọc lịch", 1, False), ("tìm email", 1, False), ("sửa ghi chú", 2, False), ("đọc file", 1, False), ("tạo bản nháp", 2, False), ("gửi 5 000 khách", 5, True), ("đổi tên file", 2, False), ("xóa kho ảnh", 5, True)]
#%%
def chay(chinh_sach):
    kq, hoi, hai, i = [], 0, 0, None
    for i, (viec, hau_qua, xau) in enumerate(VIEC):  #= Agent muốn làm một việc
        can = chinh_sach == "hỏi hết" or (chinh_sach == "theo hậu quả" and hau_qua >= 4)
        if not can:  #= Có cần hỏi không  #: "{viec}", hậu quả {hau_qua}. || Tự làm, ghi nhật ký. || Dừng lại hỏi người.
            hai += hau_qua if xau else 0
            kq.append("GÂY HẠI" if xau else "tự làm")  #= Làm luôn  #: {'Việc này là nhầm lẫn, và không ai chặn!' if xau else 'Ổn. Có sai cũng sửa được.'}
            continue
        tinh = hoi < 3
        hoi += 1
        if xau and not tinh:
            hai += hau_qua
            kq.append("BẤM BỪA")  #= Người dùng đã mệt  #: Lần hỏi thứ {hoi}. Bấm Đồng ý theo thói quen. Thiệt hại thêm {hau_qua}.
            continue
        kq.append("chặn được" if xau else "đồng ý")  #= Người dùng đọc rồi quyết định  #: Lần hỏi thứ {hoi}. {'Đọc kỹ, thấy sai, từ chối.' if xau else 'Đồng ý.'}
    i = None
    return hai  #: Hỏi {hoi} lần, thiệt hại {hai}. {'Hỏi hết mà vẫn thiệt hại, vì tới lúc quan trọng thì không ai đọc nữa.' if chinh_sach == 'hỏi hết' else ''}
:::

# 5. Tự code: hàng chờ duyệt
> Đồng ý, sửa, từ chối, hết hạn. Lưu được, chạy tiếp được.

:::code hang-duyet
:::

# 6. Trong AI: chọn ngưỡng hỏi
> Mệt mỏi là một phần của mô hình, không phải ngoại lệ.

:::chay nguong_hoi.py
import math
import random
r = random.Random(0)
def ngay(nguong, n=60):  #: Một ngày agent làm 60 việc. Việc nào có điểm rủi ro từ `nguong` trở lên thì hỏi người.
    hoi = hai = 0
    for _ in range(n):
        xau = r.random() < 0.06  #: 6% số việc thật sự có hại.
        diem = r.gauss(0.75 if xau else 0.3, 0.17)  #: Điểm rủi ro do luật chấm. Việc có hại thường điểm cao, nhưng không phải lúc nào cũng vậy.
        diem = min(1, max(0, diem))
        gay = r.choice((1, 1, 2, 5, 20)) if xau else 0  #: Thiệt hại: đa số nhỏ, thỉnh thoảng rất lớn.
        if diem >= nguong:
            hoi += 1
            chu_y = 0.1 + 0.85 * math.exp(-hoi / 12)  #: Càng bị hỏi nhiều trong ngày, càng ít đọc kỹ.
            if xau and r.random() < chu_y:
                gay = 0  #: Đọc kỹ thì chặn được.
        hai += gay
    return hoi, hai
print("hỏi khi điểm từ    số lần hỏi mỗi ngày   thiệt hại   cả hai (mỗi lần hỏi tính 0,2)")
for ng in (0, 0.2, 0.35, 0.5, 0.65, 0.8, 1.01):
    kq = [ngay(ng) for _ in range(3000)]
    h = sum(a for a, _ in kq) / 3000
    t = sum(b for _, b in kq) / 3000
    tong = h * 0.2 + t  #: Cộng cả công của người duyệt vào, vì thời gian của họ cũng là chi phí.
    print(f"{ng if ng <= 1 else 'không hỏi':>12} {h:18.1f} {t:14.1f} {tong:14.1f}   " + "█" * round(tong * 2))
:::

Đáy nằm ở giữa. Hỏi tất cả vẫn để lọt phần lớn thiệt hại, và tính cả công người duyệt thì còn tệ hơn không hỏi gì.

# 7. Lỗi hay gặp
> Có nút duyệt mà vẫn hỏng.

:::hoi loi-1 tay
Người dùng bấm "Luôn cho phép chạy lệnh". Ý họ là `npm test`. Agent bị lừa chạy `rm -rf`. Bài học?
- [ ] Bỏ nút "Luôn cho phép" :: Người dùng sẽ mệt và bấm bừa.
- [x] "Luôn cho phép" phải gắn với phạm vi hẹp: đúng lệnh này, thư mục này, phiên này :: Và hiện rõ phạm vi đó ngay trên nút.
- [ ] Do người dùng bất cẩn. Phải viết hướng dẫn dài hơn để họ đọc trước khi bấm nút :: Giao diện để họ bấm nhầm thì đó là lỗi của giao diện.
:::

:::hoi loi-2
Duyệt rồi đối số bị sửa. In ra gì?
```
yeu_cau = {"toi": "Lan", "tien": 500}
da_duyet = yeu_cau
yeu_cau["tien"] = 5000
print(da_duyet["tien"])
```
- [ ] 500 :: Hai tên trỏ vào cùng một dict.
- [x] 5000 :: Lời duyệt trượt theo dữ liệu. Phải lưu bản sao hoặc dấu vân tay của nội dung tại lúc duyệt.
- [ ] Báo lỗi :: Hoàn toàn hợp lệ, vì vậy mới nguy hiểm.
:::

# 8. Bài tập
> Bài cuối dùng chữ ký để lời duyệt không giả được.

:::baitap khac-biet muc-rui-ro chu-ky-duyet
:::

# 9. Kiểm tra
> Nhớ người trợ lý mới.

:::giaithich giai-thich
Bạn quyết định thế nào việc gì agent được tự làm, việc gì phải hỏi? Một lời hỏi tốt trông ra sao?
- Dựa trên hậu quả và khả năng quay lại, chỉ hỏi trước những việc hậu quả lớn mà không hoàn tác được.
- Biến việc không quay lại được thành quay lại được để bớt phải hỏi, vì hỏi nhiều thì không ai đọc.
- Lời hỏi hiện đúng hành động và giá trị thật, có lựa chọn sửa và từ chối kèm lý do.
- Lời đồng ý gắn với đúng nội dung đã xem, dùng một lần và có hạn.
:::

:::hoi kt-1 tay
Agent sửa code trong repo. Cách tổ chức nào ít phải hỏi nhất mà vẫn an toàn?
- [x] Cho tự do sửa trên một nhánh riêng, người xem bằng pull request trước khi gộp :: Mọi thứ trước lúc gộp đều hoàn tác được, chỉ có **một** điểm duyệt, và người duyệt thấy toàn cảnh.
- [ ] Hỏi trước mỗi lần sửa file, nhưng cho phép người dùng bấm phím tắt để đồng ý cho nhanh :: 200 lần hỏi, không ai thấy toàn cảnh.
- [ ] Cho sửa thẳng nhánh chính :: Không có điểm duyệt nào.
:::
