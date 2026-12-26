---
title: Thí nghiệm lặp lại được, phân tích lỗi, ablation
phase: 5
order: 20
summary: Ghi lại mọi lần chạy, nhìn từng câu sai, và tháo từng phần ra để biết cái gì thật sự có ích.
pattern: đổi một thứ mỗi lần, ghi lại, so sánh
needs: [cross-validation, kiem-dinh, file-json]
mainTask: so-nhat-ky
lab:
  id: ablation
  title: Tháo từng phần ra
  text: Bỏ lần lượt từng thành phần của hệ thống, xem điểm tụt bao nhiêu.
sources:
  - "scikit-learn, Controlling randomness | https://scikit-learn.org/stable/common_pitfalls.html | Đặt random_state thế nào cho đúng"
  - "The Machine Learning Reproducibility Checklist | https://www.cs.mcgill.ca/~jpineau/ReproducibilityChecklist.pdf | Danh sách những thứ phải ghi lại"
  - "MLflow Tracking | https://mlflow.org/docs/latest/ml/tracking/ | Công cụ ghi thí nghiệm mã nguồn mở"
---

# 1. Mô hình 91% của tuần trước
> "Tuần trước tôi chạy được 91%. Giờ chạy lại chỉ còn 88%."

:::hoi doan-1 tay
Bạn cần biết điều gì để tìm ra lý do?
- [ ] Chỉ cần code :: Code có thể vẫn vậy, mà dữ liệu hoặc hạt giống đã khác.
- [x] Phiên bản code, dữ liệu, cấu hình, hạt giống, phiên bản thư viện :: Thiếu một thứ là không dựng lại được. Người làm nghề không tin trí nhớ, họ tin sổ ghi.
- [ ] Chạy lại vài lần với hạt giống khác nhau cho tới khi được 91% thì thôi :: Đó là chọn hạt giống may mắn.
:::

:::hoi nhac-1 tay
Nhắc bài Kiểm định. Mô hình A 88%, B 89% trên 200 câu. Kết luận B tốt hơn?
- [ ] Có :: Sai số chuẩn mỗi bên khoảng 2,2 điểm.
- [x] Chưa đủ cơ sở :: Chênh 1 điểm nằm gọn trong mức dao động. Cần so theo cặp, nhiều hạt giống, hoặc nhiều câu hơn.
- [ ] Không, A tốt hơn :: Dữ liệu cũng không nói vậy.
:::

# 2. Sổ tay của đầu bếp
> "Cho thêm chút muối" không phải là công thức.

Đầu bếp giỏi ghi: 4 gam muối, lò 180 độ, 22 phút, kết quả hơi khô. Lần sau đổi **một** thứ: 20 phút. Đổi ba thứ cùng lúc thì ngon hơn cũng không biết nhờ cái gì.

# 3. Ba thói quen
> Chúng tách người làm nghề khỏi người chạy thử.

## Mẫu một dòng nhật ký

Mỗi lần chạy, ghi lại đúng những thứ này:

```
{"id": 17, "commit": "a2fa506", "data": "9dc9e33", "seed": 0,
 "cau_hinh": {"model": "hist_gb", "lr": 0.05, "cot": 24},
 "diem": {"f1": 0.812, "auc": 0.931}, "phut": 3.2,
 "ghi_chu": "bỏ cột mã bưu điện"}
```

Hai tháng sau, có người hỏi "con số 0,812 ở đâu ra", bạn trả lời được trong mười giây, và chạy lại ra đúng con số đó. Không có dòng này thì chỉ còn cách đoán.

**Bảng phân tích lỗi** cũng đơn giản như vậy. Đọc 50 câu sai, ghi cho mỗi câu một lý do, rồi đếm:

| Lý do | Số câu | Sửa được tối đa |
|---|---|---|
| Câu có tiếng lóng | 21 | 42% số lỗi |
| Nhãn bị gán sai | 14 | 28% |
| Câu quá ngắn | 9 | 18% |
| Khác | 6 | 12% |

Bảng này nói: đi sửa nhãn và thêm dữ liệu tiếng lóng, đừng mất một tuần thử model khác.


**1. Ghi lại mọi lần chạy.** Mỗi lần một dòng: mã commit, mã băm của dữ liệu, toàn bộ cấu hình, hạt giống, điểm, thời gian, ghi chú. Tự ghi vào file JSONL cũng được, lớn hơn thì MLflow hoặc Weights & Biases.

**2. Phân tích lỗi.** Đừng nhìn mãi con số tổng. Lấy 50 tới 100 câu sai, đọc từng câu, dán nhãn lý do, đếm. Nếu 40% lỗi là do ảnh mờ thì sửa xong được tối đa 40% đó. Con số này gọi là **trần cải thiện**, và nó quyết định việc gì đáng làm trước.

**3. Ablation.** Hệ thống có 5 phần, thêm hết thì lên 6 điểm. Phần nào có công? Tháo **từng phần** ra, đo lại. Phần nào tháo ra mà điểm không tụt thì bỏ đi cho nhẹ.

**Về hạt giống**: cố định để lặp lại được, nhưng báo cáo trung bình của **vài** hạt giống. Khác biệt nhỏ hơn dao động giữa các hạt giống thì không phải là khác biệt.

:::hoi vi-sao tay
Ablation: tháo A tụt 0,1 điểm, tháo B tụt 0,1 điểm, tháo cả hai tụt 5 điểm. Hiểu thế nào?
- [ ] Đo sai :: Có thể hoàn toàn đúng.
- [x] A và B làm cùng một việc, có cái này thì thừa cái kia :: Tháo từng cái thì cái còn lại gánh thay. Vì vậy đôi khi cần thử thêm từng phần vào từ con số 0, không chỉ tháo ra.
- [ ] Cả hai đều gần như vô ích, vì tháo cái nào cũng chỉ tụt 0,1 điểm :: Nếu vậy tháo cả hai cũng không tụt.
:::

# 4. Tháo từng phần
> Mỗi phần có công riêng, và có hai phần làm trùng việc nhau.

:::thuat
## Ablation
goi: thao(cong, trung)
nhap: cong = {"chuẩn hóa": 4, "thêm đặc trưng": 6, "augment": 3, "ensemble": 3, "ảnh to": 0} :: Mỗi phần góp bao nhiêu điểm khi đứng một mình
nhap: trung = 3 :: Phần làm trùng nhau giữa augment và ensemble
mau: Không trùng việc | trung=0
mau: Chỉ một thứ có ích | cong={"chuẩn hóa": 0, "thêm đặc trưng": 12, "augment": 0, "ensemble": 0, "ảnh to": 0}
kiem: 2 <= len(cong) <= 6 and all(0 <= v <= 20 for v in cong.values()) and 0 <= trung <= 10 :: 2 tới 6 phần, mỗi phần 0 tới 20 điểm.
ve: tu bang | sang=phan | ten=Điểm khi tháo từng phần
ve: hang dang_dung | ten=Các phần đang bật
bien: du, tut
---
#%%
def thao(cong, trung):
    def do(ds):
        d = 70 + sum(cong[k] for k in ds)
        return d - trung if "augment" in ds and "ensemble" in ds else d
    bang, phan, tut, dang_dung = {}, None, None, list(cong)
    du = do(cong)  #= Đo khi bật hết  #: Bật hết: {du} điểm. Đây là mốc để so.
    bang["đủ hết"] = str(du)
    for phan in cong:  #= Tháo từng phần, các phần khác giữ nguyên
        dang_dung = [k for k in cong if k != phan]
        tut = du - do(dang_dung)
        bang[phan] = f"{du - tut} (tụt {tut})"  #= Ghi mức tụt  #: Tháo "{phan}": còn {du - tut}, tụt {tut} điểm. {"Bỏ được, cho nhẹ hệ thống." if tut == 0 else ""}
    if "augment" in cong and "ensemble" in cong:
        phan, dang_dung = None, [k for k in cong if k not in ("augment", "ensemble")]
        tut = du - do(dang_dung)
        bang["tháo cả augment và ensemble"] = f"{du - tut} (tụt {tut})"  #= Thử tháo hai phần nghi là trùng việc  #: Tháo cả hai: tụt {tut}. {"Nhiều hơn tổng khi tháo từng cái: chúng làm trùng việc nhau." if trung else "Đúng bằng tổng, chúng không liên quan nhau."}
    return bang
:::

# 5. Tự code: sổ thí nghiệm
> Một class nhỏ thay được cả một công cụ lớn trong giai đoạn đầu.

:::code so-nhat-ky
:::

# 6. Trong AI: chia nhỏ con số tổng
> Đúng 90% cho ai?

:::chay cat_lat.py
import numpy as np
import pandas as pd
r = np.random.default_rng(0)
n = 1200
d = pd.DataFrame({
    "ngon_ngu": r.choice(["vi", "en"], n, p=[0.25, 0.75]),  #: Một phần tư là tiếng Việt.
    "dai": r.choice(["ngắn", "dài"], n, p=[0.7, 0.3]),
})
vi, dai = d.ngon_ngu == "vi", d.dai == "dài"
p = 0.95 - 0.04 * vi - 0.05 * dai - 0.30 * (vi & dai)  #: Xác suất đúng của model giả. Vừa tiếng Việt **vừa** dài thì tụt hẳn 30 điểm.
d["dung"] = r.random(n) < p
print(f"tổng: {d.dung.mean():.1%}\n")  #: Nhìn con số này thì mọi thứ có vẻ ổn.
nhom = d.groupby(["ngon_ngu", "dai"])["dung"]
lat = nhom.agg(so="size", ti_le="mean")  #: Mỗi lát cắt có bao nhiêu câu, đúng bao nhiêu phần.
lat["se"] = np.sqrt(lat.ti_le * (1 - lat.ti_le) / lat.so)  #: Sai số chuẩn. Lát cắt ít câu thì con số dao động nhiều, đừng vội kết luận.
loi = d[~d.dung]  #: Dấu `~` đảo ngược: chỉ lấy những câu sai.
lat["chiem_loi"] = loi.groupby(["ngon_ngu", "dai"]).size() / len(loi)  #: Lát này gánh bao nhiêu phần của tổng số lỗi.
print(lat.round(3))
:::

Câu tiếng Việt dài chỉ chiếm khoảng 8% dữ liệu nhưng gánh một phần lớn lỗi. Con số tổng che mất hoàn toàn. Người dùng của bạn có thể chính là lát cắt đó.

# 7. Lỗi hay gặp
> Ghi thiếu một thứ là mất công cả tuần.

:::hoi loi-1
Đặt hạt giống ở đầu file rồi thêm một dòng. In ra gì?
```
import random
random.seed(0); a = random.random()
random.seed(0); random.random(); b = random.random()
print(a == b)
```
- [ ] True :: Dòng thêm vào đã dùng mất một số ngẫu nhiên.
- [x] False :: Hạt giống chung cho cả chương trình rất mong manh: thêm một lệnh ở chỗ khác là mọi thứ phía sau đổi. Hãy tạo riêng một `np.random.default_rng(hat)` cho mỗi phần và truyền nó vào.
- [ ] Báo lỗi :: Mọi lệnh đều hợp lệ.
:::

:::hoi loi-2 tay
So mô hình mới (chỉnh hyperparameter 3 ngày) với baseline (dùng mặc định). Mới hơn 2 điểm. Vấn đề?
- [ ] Không có vấn đề, vì cả hai được chấm trên cùng một tập test :: Hai bên không được đối xử như nhau.
- [x] Có thể 2 điểm đó đến từ công chỉnh, không phải từ ý tưởng mới :: Cho baseline cùng số lần thử. Rất nhiều "tiến bộ" trong các bài báo biến mất khi baseline được chỉnh tử tế.
- [ ] Phải hơn 5 điểm mới tính :: Độ lớn không giải quyết được so sánh không công bằng.
:::

# 8. Bài tập
> Bài giữa quyết định sáng thứ hai làm gì.

:::baitap ma-bam-du-lieu tran-cai-thien bang-ablation
:::

# 9. Kiểm tra
> Nhớ sổ tay đầu bếp.

:::giaithich giai-thich
Vì sao cần phân tích lỗi trước khi nghĩ cách cải tiến?
- Con số tổng không cho biết sai ở đâu và vì sao.
- Đọc và phân loại các câu sai cho biết loại lỗi nào chiếm nhiều nhất.
- Trần cải thiện của mỗi việc bằng tỉ lệ lỗi mà nó có thể sửa.
- Nhờ đó làm việc đáng làm trước, tránh tốn hàng tuần cho thứ chỉ chiếm 2% lỗi.
:::

:::hoi kt-1 tay
Đang sai 10%. Trong các câu sai, 5% là do nhầm chó với mèo. Sửa hoàn hảo lỗi đó thì còn sai bao nhiêu?
- [ ] 5% :: 5% là của phần sai, không phải của tất cả.
- [x] 9,5% :: 10% × 0,95. Gần như không đáng công, trừ khi nó rẻ.
- [ ] 0% :: Còn 95% các lỗi khác.
:::
