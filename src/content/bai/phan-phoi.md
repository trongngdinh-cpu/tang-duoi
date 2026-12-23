---
title: Phân phối, kỳ vọng, phương sai
phase: 4
order: 13
summary: Mô tả một đám số bằng hai con số. Khi nào phân phối chuẩn dùng được, khi nào nó lừa bạn.
pattern: tâm ở đâu, trải rộng bao nhiêu
needs: [xac-suat]
mainTask: thong-ke-dong
lab:
  id: phan-phoi
  title: Trung bình và phương sai cập nhật dần
  text: Mỗi con số mới tới làm trung bình và độ lệch chuẩn đổi thế nào.
videos:
  - "rzFX5NWojp0 | The Normal Distribution, Clearly Explained!!! | StatQuest with Josh Starmer | Cả video, 5 phút | Đường cong hình chuông và hai con số làm nên nó. | Độ lệch chuẩn lớn thì cái chuông trông thế nào?"
sources:
  - "statistics | https://docs.python.org/3/library/statistics.html | Trung bình, phương sai mẫu và phương sai tổng thể trong Python"
  - "Welford, Note on a Method for Calculating Corrected Sums of Squares | https://www.tandfonline.com/doi/abs/10.1080/00401706.1962.10490022 | Tính phương sai trong một lượt đi qua dữ liệu"
---

# 1. Hai lớp cùng điểm trung bình
> Lớp A: ai cũng 7. Lớp B: nửa lớp 4, nửa lớp 10.

:::hoi doan-1 tay
Hai lớp cùng trung bình 7. Chỉ báo cáo con số trung bình thì thiếu điều gì?
- [ ] Không thiếu gì, cùng trung bình thì hai lớp học như nhau :: Hai lớp này khác nhau hoàn toàn.
- [x] Các điểm trải rộng ra sao quanh trung bình :: Đó là phương sai. Lớp A có phương sai 0, lớp B có phương sai 9.
- [ ] Số học sinh :: Cũng nên biết, nhưng không giải thích được khác biệt này.
:::

:::hoi nhac-1 tay
Nhắc bài Bayes. Tung một xúc xắc, biết ra số chẵn. Xác suất ra 6?
- [ ] 1/6 :: Căn phòng đã nhỏ lại, chỉ còn 2, 4, 6.
- [x] 1/3 :: Đếm trong ba khả năng còn lại.
- [ ] 1/2 :: Đó là xác suất ra số chẵn.
:::

# 2. Bập bênh
> Đặt mỗi con số thành một cục tạ trên thanh gỗ dài.

**Kỳ vọng** (trung bình) là chỗ kê chân đế để thanh gỗ thăng bằng. Một cục tạ ở rất xa kéo điểm thăng bằng lệch hẳn về phía nó.

**Phương sai** là thanh gỗ khó quay tới mức nào: tạ dồn vào giữa thì dễ xoay, tạ ở hai đầu thì ì ạch.

# 3. Hai con số
> Bình phương để dấu cộng và dấu trừ không triệt tiêu nhau.

## Tính tay một lần

Năm điểm: 4, 6, 6, 8, 11.

- **Trung bình**: tổng 35, chia 5, ra $\mu = 7$.
- **Độ lệch** của từng số: −3, −1, −1, 1, 4. Cộng lại **luôn bằng 0**, nên không dùng trực tiếp được.
- **Bình phương** từng độ lệch: 9, 1, 1, 1, 16. Tổng 28.
- **Phương sai**: 28/5 = 5,6. **Độ lệch chuẩn**: $\sqrt{5{,}6} \approx 2{,}37$.

Đọc là: các điểm thường cách 7 khoảng 2,4 điểm.

**Biến ngẫu nhiên** là một con số chưa biết, phụ thuộc may rủi: mặt xúc xắc sắp ra, chiều cao của người sắp bước vào. **Phân phối** là bảng cho biết mỗi giá trị dễ xảy ra tới đâu. $E[X]$ đọc là "kỳ vọng của X": trung bình nếu lặp lại vô số lần.

Với xúc xắc: $E[X] = 1 \cdot \frac{1}{6} + 2 \cdot \frac{1}{6} + \dots + 6 \cdot \frac{1}{6} = 3{,}5$. Không mặt nào có 3,5 cả. Kỳ vọng là điểm cân bằng, không phải giá trị hay gặp nhất.

**Chia cho n hay n − 1?** Có đủ toàn bộ dữ liệu thì chia n. Chỉ có một mẫu và muốn ước lượng cho cả tổng thể thì chia n − 1, vì trung bình của mẫu luôn nằm gần mẫu hơn trung bình thật. NumPy mặc định chia n, pandas mặc định chia n − 1.


$$
\mu = E[X] = \sum_x x \, P(x) \qquad \sigma^2 = \text{Var}(X) = E\big[(X - \mu)^2\big] = E[X^2] - \mu^2
$$

$\sigma$ là **độ lệch chuẩn**, cùng đơn vị với dữ liệu nên dễ đọc hơn phương sai.

Hai tính chất dùng hoài:

$$
E[aX + b] = aE[X] + b \qquad \text{Var}(aX + b) = a^2 \, \text{Var}(X)
$$

Cộng nhiều thứ **độc lập** thì phương sai cộng lại: $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y)$. Dòng này giải thích vì sao trọng số mạng neural phải khởi tạo nhỏ đi khi lớp rộng ra, và vì sao attention chia cho $\sqrt{d}$.

**Phân phối chuẩn (Gaussian)** hình cái chuông, chỉ cần $\mu$ và $\sigma$:

- Khoảng 68% nằm trong $\mu \pm \sigma$.
- Khoảng 95% nằm trong $\mu \pm 2\sigma$.
- Khoảng 99,7% nằm trong $\mu \pm 3\sigma$.

Vài phân phối khác hay gặp: **Bernoulli** (đúng sai, một xác suất p), **nhị thức** (đếm số lần đúng trong n lần), **đều** (mọi giá trị như nhau), **đuôi dài** (thu nhập, độ dài văn bản, số lần xuất hiện của từ).

:::hoi vi-sao tay
Thời gian trả lời của API: đa số 200 ms, vài lần 30 giây. Báo cáo con số nào?
- [ ] Trung bình :: Vài lần 30 giây kéo trung bình lên, không giống trải nghiệm của ai cả.
- [x] Trung vị và phân vị 95 :: Trung vị là trải nghiệm bình thường, p95 là trải nghiệm tệ mà 1 trong 20 người gặp. Dữ liệu đuôi dài thì đừng chỉ dùng trung bình.
- [ ] Giá trị nhỏ nhất :: Không ai quan tâm lần may mắn nhất.
:::

# 4. Từng con số tới
> Không giữ lại dữ liệu cũ mà vẫn biết trung bình và phương sai.

:::thuat khoa=thong-ke-dong
## Thuật toán Welford
goi: cap_nhat(ds)
nhap: ds = [4, 7, 6, 5, 8, 6, 20] :: Các số tới lần lượt
mau: Đều đặn | ds=[5, 5, 5, 5, 5]
mau: Hai cụm | ds=[2, 10, 2, 10, 2, 10]
kiem: 1 <= len(ds) <= 14 :: Từ 1 tới 14 số.
ve: cot ds | sang=[k] if k is not None else [] | vung=(0, k) if k is not None else None | ten=Các số đã tới
ve: duong {"trung bình": tb_qua, "độ lệch chuẩn": lc_qua} | ten=Hai con số thay đổi theo thời gian
bien: n, tb, M2
---
#%%
def cap_nhat(ds):
    n, tb, M2, k, tb_qua, lc_qua = 0, 0.0, 0.0, None, [], []
    for k, x in enumerate(ds):  #= Mỗi khi có một số mới
        n += 1
        lech = x - tb
        tb = round(tb + lech / n, 4)  #= Trung bình nhích về phía số mới, một phần n của khoảng cách
        M2 = round(M2 + lech * (x - tb), 4)  #= Cộng dồn độ lệch bình phương
        tb_qua.append(tb)
        lc_qua.append(round((M2 / n) ** 0.5, 3))  #: Số {x} tới, lệch {lech:.2f} so với trung bình cũ. Trung bình mới {tb:.2f}, độ lệch chuẩn {lc_qua[-1]:.2f}.
    return tb, M2 / n
:::

Con số 20 ở cuối làm độ lệch chuẩn tăng vọt. Trung bình và phương sai rất nhạy với số lạc loài.

# 5. Tự code: thống kê không cần giữ dữ liệu
> BatchNorm và các hệ thống theo dõi đều dùng cách này.

:::code thong-ke-dong
:::

# 6. Trong AI: khởi tạo trọng số sai thì mạng chết ngay từ đầu
> Chỉ dùng một dòng: phương sai cộng lại.

:::chay khoi_tao.py
import numpy as np
r = np.random.default_rng(0)
x = r.normal(size=(200, 256))  #: 200 mẫu, mỗi mẫu 256 số, độ lệch chuẩn khoảng 1.
for ten, do_lech in (("0.01", 0.01), ("1", 1.0), ("1/√256", 1 / 256 ** 0.5)):  #: Ba cách chọn độ lớn của trọng số ban đầu.
    h, dong = x, []
    for lop in range(8):
        W = r.normal(0, do_lech, (256, 256))
        h = h @ W  #: Mỗi số ở đầu ra là tổng của 256 tích. Phương sai của tổng là 256 lần phương sai của một tích, nên bị nhân với `256 × do_lech²` sau mỗi lớp.
        dong.append(f"{h.std():.0e}")
    print(f"độ lệch {ten:7}:", " ".join(dong))  #: Hệ số đó là 0,0256 thì teo dần. Là 256 thì nổ. Là đúng 1 thì đứng yên.
:::

Hàng một teo về 0, hàng hai nổ, hàng ba đứng yên. Chọn $\sigma^2 = 1/n$ để phương sai giữ nguyên qua từng lớp, đó là khởi tạo Xavier ở Phase 6.

# 7. Lỗi hay gặp
> Chia cho n hay n - 1?

:::hoi loi-1
NumPy và thư viện statistics cho hai kết quả khác nhau. In ra gì?
```
import numpy as np, statistics
ds = [2, 4]
print(float(np.var(ds)), statistics.variance(ds))
```
- [ ] 1.0 1 :: `statistics.variance` chia cho n - 1.
- [x] 1.0 2 :: NumPy mặc định chia n (coi đây là toàn bộ dữ liệu). `variance` chia n - 1 (coi đây là một mẫu, để ước lượng không bị thấp). Pandas cũng chia n - 1. Lệch nhau là chuyện thường.
- [ ] 2.0 2 :: Muốn NumPy chia n - 1 thì thêm `ddof=1`.
:::

:::hoi loi-2 tay
Dùng luật "ngoài 3σ là bất thường" cho số tiền giao dịch. Vì sao thường thất bại?
- [ ] Vì 3σ là quá rộng. Đổi thành 1σ hoặc 2σ là bắt được hết các giao dịch bất thường, không cần xem hình dạng của dữ liệu :: Đổi thành 2 hay 4 cũng không giải quyết được gốc.
- [x] Tiền có đuôi dài, không phải hình chuông. Vài giao dịch lớn làm σ phình ra và che luôn chính chúng :: Luật 3σ chỉ đúng với phân phối chuẩn. Hãy vẽ biểu đồ trước, hoặc lấy log, hoặc dùng phân vị.
- [ ] Vì tiền không âm :: Đó chỉ là một phần của việc nó không phải hình chuông.
:::

# 8. Bài tập
> Bài giữa dùng để theo dõi hệ thống thật.

:::baitap ky-vong-roi-rac phan-vi gop-thong-ke
:::

# 9. Kiểm tra
> Ví dụ với điểm số hoặc thu nhập.

:::giaithich giai-thich
Khi nào trung bình đánh lừa bạn? Nên xem thêm gì?
- Khi có vài giá trị rất lớn kéo lệch trung bình, như thu nhập.
- Khi dữ liệu có hai cụm, trung bình rơi vào chỗ không có ai.
- Xem thêm trung vị, phân vị và độ lệch chuẩn.
- Tốt nhất là vẽ phân phối ra nhìn.
:::

:::hoi kt-1 tay
X có trung bình 10, độ lệch chuẩn 2. Y = 3X + 1. Trung bình và độ lệch chuẩn của Y?
- [x] 31 và 6 :: Cộng hằng số chỉ dời tâm. Độ lệch chuẩn nhân 3, phương sai nhân 9.
- [ ] 31 và 7 :: Cộng 1 không làm dữ liệu trải rộng thêm.
- [ ] 31 và 18 :: Nhân 9 là với phương sai, không phải độ lệch chuẩn.
:::
