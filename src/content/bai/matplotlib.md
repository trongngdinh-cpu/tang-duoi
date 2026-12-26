---
title: Vẽ biểu đồ bằng Matplotlib
phase: 5
order: 3
summary: Biểu đồ là dữ liệu đổi ra chỗ đứng trên giấy. Chọn đúng loại hình, và biết khi nào hình đang đánh lừa mình.
pattern: một câu hỏi, một hình
needs: [pandas-du-lieu]
mainTask: ve-loss
lab:
  id: ve-bieu-do
  title: Từ con số ra hình
  text: Tự tô một đường trên lưới ô, rồi đổi số thùng của histogram xem hình kể chuyện khác đi thế nào.
videos:
  - "UO98lJQ3QGI | Matplotlib Tutorial (Part 1): Creating and Customizing Our First Plots | Corey Schafer | Xem sau bước 4, vừa xem vừa gõ theo | Vẽ một hình từ trống trơn tới khi đưa cho người khác xem được. | Vì sao nên ghi label ngay trong lệnh plot?"
books:
  - "Fundamentals of Data Visualization | Claus O. Wilke | Chương 17, The Principle of Proportional Ink | Vì sao cột phải bắt đầu từ 0. Tác giả cho đọc miễn phí cả sách trên web. | https://clauswilke.com/dataviz/proportional-ink.html"
sources:
  - "Quick start guide | https://matplotlib.org/stable/users/explain/quick_start.html | Các phần của một hình, và hai cách viết lệnh"
  - "An introduction to seaborn | https://seaborn.pydata.org/tutorial/introduction.html | Seaborn vẽ được những gì"
---

# 1. Hai lớp giống hệt nhau
> Lớp A và lớp B cùng điểm trung bình 6, cùng độ lệch chuẩn 2.

:::hoi doan-1 tay
Hai lớp học có giống nhau không?
- [ ] Có, vì trung bình và độ lệch chuẩn đã nói hết về một dãy điểm :: Hai con số không thể kể hết về mấy chục con số.
- [x] Chưa biết được, phải vẽ ra xem :: Lớp A có thể gồm đa số trung bình khá. Lớp B có thể một nửa rất giỏi, một nửa rất yếu. Hai lớp cần hai cách dạy khác hẳn.
- [ ] Không, vì hai lớp thì luôn khác nhau :: Kết luận vậy cũng là đoán.
:::

:::hoi nhac-1 tay
Nhắc bài Pandas. Mở một bảng lạ, việc đầu tiên là gì?
- [ ] Bỏ hết các dòng có ô thiếu cho sạch :: Chưa biết vì sao thiếu thì chưa được bỏ.
- [x] Nhìn dữ liệu trước khi sửa bất cứ thứ gì :: `describe()` cho con số, còn biểu đồ cho hình dạng. Bài này là nửa thứ hai của việc nhìn.
- [ ] Huấn luyện thử một mô hình :: Mô hình học luôn cả chỗ hỏng trong dữ liệu.
:::

# 2. Vẽ bản đồ bằng tay
> Bạn vẽ đường từ nhà tới trường lên một tờ giấy A4.

Đường thật dài 3 km, tờ giấy rộng 21 cm. Bạn phải quyết định: mép trái ứng với chỗ nào, mép phải ứng với chỗ nào, mỗi cm là bao nhiêu mét. Xong mấy việc đó thì mỗi ngã tư có đúng một chỗ trên giấy.

Vẽ biểu đồ cũng vậy. Phần khó không phải là tô màu. Phần khó là **quyết định cái gì ứng với cái gì**, và quyết định dở thì tấm bản đồ sẽ chỉ sai đường.

# 3. Tờ giấy, khung vẽ, nét vẽ
> Ba lớp lồng nhau. Hiểu ba lớp này thì đọc được mọi đoạn code Matplotlib.

- **Figure** là cả tờ giấy. Lưu ra file là lưu tờ giấy này.
- **Axes** là một khung vẽ nằm trên tờ giấy, có trục ngang, trục dọc và tiêu đề. Một Figure có thể có nhiều Axes.
- **Artist** là mọi thứ nhìn thấy được: một đường, một cột, một dòng chữ. Gọi `ax.plot(...)` là thêm một Artist vào khung.

:::chay hinh_dau_tien.py
import matplotlib.pyplot as plt  #: Ai cũng viết tắt là `plt`.

ngay = [1, 2, 3, 4, 5, 6]
gio_hoc = [1.0, 1.5, 1.0, 2.5, 3.0, 2.0]

fig, ax = plt.subplots(figsize=(5, 3))  #: Tạo một tờ giấy `fig` rộng 5 inch, cao 3 inch, có sẵn một khung vẽ `ax`.
ax.plot(ngay, gio_hoc, marker="o", label="An")  #: Nối các điểm thành đường. `marker="o"` chấm thêm một chấm tròn ở mỗi điểm thật.
ax.axhline(2, linestyle="--", color="gray", label="mục tiêu")  #: Kẻ một đường ngang ở mức 2, nét đứt.
ax.set(title="Số giờ tự học mỗi ngày", xlabel="ngày", ylabel="giờ", ylim=(0, 3.5))  #: Đặt nhiều thứ một lần. `ylim` là mép dưới và mép trên của trục dọc.
ax.legend()  #: Gom các `label` ở trên thành bảng chú thích.
plt.show()  #: Hiện hình ra. Trong trang này, hình hiện ngay bên dưới.
:::

Bạn sẽ gặp hai cách viết. `plt.plot(...)` vẽ vào khung **đang mở gần nhất**, gõ nhanh nhưng dễ vẽ nhầm chỗ. `ax.plot(...)` nói rõ vẽ vào khung nào. Tài liệu của Matplotlib khuyên dùng cách thứ hai cho hình phức tạp và cho code sẽ dùng lại. Web này chỉ dùng cách thứ hai.

## Dữ liệu đổi ra điểm ảnh

Khung vẽ rộng $W$ điểm ảnh, trục ngang chạy từ $x_0$ tới $x_1$. Vậy giá trị $x$ đứng ở cột:

$$\text{cột} = \frac{x - x_0}{x_1 - x_0} \times W$$

Tính tay: trục từ 0 tới 10, khung rộng 400. Giá trị 2,5 đứng ở cột $2{,}5 / 10 \times 400 = 100$.

Trục dọc cũng vậy, nhưng phải lật lại, vì máy tính đếm hàng điểm ảnh từ trên xuống. Matplotlib làm cả hai việc này cho bạn. Nó cũng tự chọn $x_0$ và $x_1$ từ dữ liệu. Đó là chỗ tiện nhất, và cũng là chỗ dễ bị lừa nhất.

## Chọn loại hình

Hỏi câu hỏi trước, chọn hình sau.

| Câu hỏi | Loại hình | Lệnh |
|---|---|---|
| Một số thay đổi thế nào theo thời gian | Đường | `ax.plot` |
| Hai số có liên quan với nhau không | Chấm rải | `ax.scatter` |
| Một cột số phân bố ra sao, có số lạ không | Histogram | `ax.hist` |
| So vài nhóm với nhau | Cột | `ax.bar` |
| So hình dạng phân bố của nhiều nhóm | Hộp | `ax.boxplot` |
| Một bảng số, ví dụ ma trận nhầm lẫn | Ô màu | `ax.imshow` |

Nối đường giữa các **nhóm** (Hà Nội, Huế, Sài Gòn) là sai: không có gì nằm giữa Hà Nội và Huế cả.

## Khi hình đánh lừa

:::chay truc_bi_cat.py
import matplotlib.pyplot as plt

ten, dung = ["mô hình cũ", "mô hình mới"], [91.2, 92.0]
fig, (trai, phai) = plt.subplots(1, 2, figsize=(6, 3))  #: Một hàng, hai khung. Nhận về hai Axes.
for ax, day in [(trai, 91), (phai, 0)]:
    ax.bar(ten, dung)
    ax.set(ylim=(day, 92.2 if day else 100), title=f"trục từ {day}", ylabel="% đúng")  #: Cùng dữ liệu. Chỉ khác mép dưới của trục.
fig.tight_layout()  #: Tự dàn lại để chữ của hai khung không đè nhau.
plt.show()
print("cột bên trái cao gấp", round((92.0 - 91) / (91.2 - 91), 1), "lần, số thật chỉ hơn", round(92.0 / 91.2, 3), "lần")
:::

Mắt người đọc cột bằng **chiều dài**. Trục không bắt đầu từ 0 thì chiều dài nói dối. Vậy hình cột luôn bắt đầu từ 0.

Đường và chấm thì khác. Ta đọc chúng bằng **vị trí**, nên được phép phóng to vào vùng cần xem, miễn là ghi rõ số trên trục.

Khi số nhỏ và số lớn cách nhau hàng nghìn lần, dùng **thang log**: `ax.set_yscale("log")`. Khi đó mỗi vạch gấp 10 lần vạch trước. Loss lúc huấn luyện hay được vẽ kiểu này.

:::hoi vi-sao tay
Vì sao nên dùng `fig, ax = plt.subplots()` thay cho gọi thẳng `plt.plot()`?
- [ ] Vì `plt.plot()` là cách viết cũ, đã bị bỏ trong các bản mới :: Nó vẫn chạy tốt, và nhiều ví dụ trên mạng dùng nó.
- [x] Vì code nói rõ đang vẽ vào khung nào :: Hàm nhận `ax` thì ghép được vào hình một khung hay sáu khung mà không phải sửa gì.
- [ ] Vì nó vẽ nhanh hơn hẳn :: Tốc độ như nhau, vì `plt.plot()` cũng gọi `ax.plot()` bên trong.
:::

# 4. Bên trong plot và hist
> Tự tô từng ô, thay cho Matplotlib.

:::thuat
## plot: từ con số ra ô màu
goi: ve(ys, 5, 9)
nhap: ys = [3, 1, 4, 9, 5] :: Các giá trị, cách đều nhau theo trục ngang
mau: Gần như bằng nhau | ys=[91.2, 91.4, 91.3, 91.8, 92]
mau: Có một số rất lớn | ys=[2, 3, 60, 3, 2]
kiem: len(ys) in (2, 3, 5, 9) and max(ys) > min(ys) and all(isinstance(y, (int, float)) for y in ys) :: Gõ 2, 3, 5 hoặc 9 số, không được bằng nhau hết.
ve: bang giay | o=o | hang=nhan | xong=diem | ten=Giấy vẽ. Số bên trái là giá trị ở hàng đó, ô trắng là điểm dữ liệu thật
bien: lo, hi
---
giay, nhan, diem = [], [], []
#%%
def ve(ys, cao, rong):
    lo, hi, o = min(ys), max(ys), None  #= Tự chọn mép trục từ dữ liệu  #: Trục dọc chạy từ {lo} tới {hi}. Không phải từ 0.
    giay[:] = [[""] * rong for _ in range(cao)]
    nhan[:] = [f"{hi - (hi - lo) * i / (cao - 1):.4g}" for i in range(cao)]
    for c in range(rong):  #= Đi qua từng cột của tờ giấy
        x = c / (rong - 1) * (len(ys) - 1)  #= Cột này ứng với chỗ nào trong dữ liệu
        i = min(int(x), len(ys) - 2)
        y = ys[i] + (x - i) * (ys[i + 1] - ys[i])  #= Nằm giữa hai điểm thì nối thẳng
        o = (round((hi - y) / (hi - lo) * (cao - 1)), c)  #= Đổi giá trị ra hàng, lật lại vì hàng 0 ở trên cùng
        giay[o[0]][c] = "•"  #: Cột {c}: vị trí {x:.2f} trong dữ liệu, giá trị {y:.4g}, tô hàng {o[0]}.
        if abs(x - round(x)) < 1e-9:
            diem.append(o)
    return len(diem)
## hist: chia thùng rồi đếm
goi: dem_thung(ds, so)
nhap: ds = [2, 2, 3, 3, 3, 4, 8, 9, 9, 9, 10] :: Điểm của một lớp
nhap: so = 4 :: Số thùng
mau: Chỉ hai thùng | so=2
mau: Tám thùng | so=8
kiem: 2 <= len(ds) <= 16 and 1 <= so <= 10 and max(ds) > min(ds) :: Từ 2 tới 16 số, từ 1 tới 10 thùng.
ve: cot thung | sang=[k] if k is not None else [] | ten=Số học sinh trong mỗi thùng
ve: hang ds | sang=[i] if i is not None else [] | ten=Dữ liệu
bien: rong_thung
---
#%%
def dem_thung(ds, so):
    lo, hi, i, k = min(ds), max(ds), None, None
    rong_thung = (hi - lo) / so  #= Chia đoạn từ nhỏ nhất tới lớn nhất thành các thùng bằng nhau  #: Từ {lo} tới {hi}, {so} thùng, mỗi thùng rộng {rong_thung:.3g}.
    thung = [0] * so
    for i, x in enumerate(ds):
        k = min(int((x - lo) / rong_thung), so - 1)  #= Số này rơi vào thùng nào
        thung[k] += 1  #= Đếm thêm một  #: Số {x} vào thùng {k}, từ {lo + k * rong_thung:.3g} tới {lo + (k + 1) * rong_thung:.3g}.
    return thung
:::

Ở hình đầu, thử mẫu "Gần như bằng nhau". Năm số chênh nhau chưa tới một phần trăm mà đường vẽ ra dốc đứng, vì trục tự co theo dữ liệu. Luôn đọc số trên trục trước khi đọc hình.

Ở hình sau, dữ liệu có hai nhóm học sinh rõ ràng. Hai thùng thì chỉ thấy hai cột gần bằng nhau. Bốn thùng thì thấy một khoảng trống ở giữa. Vì vậy histogram phải thử vài số thùng rồi mới kết luận.

# 5. Tự code: đường loss
> Bạn sẽ gặp lại hình này ở mọi lần huấn luyện mô hình.

Khi huấn luyện, mô hình học qua dữ liệu nhiều vòng, mỗi vòng gọi là một **epoch**. Sau mỗi vòng, người ta ghi hai số: loss trên dữ liệu **đã học**, và loss trên dữ liệu **để kiểm tra**, thứ mà mô hình chưa thấy. Số thứ hai xuống rồi lại lên là dấu hiệu mô hình bắt đầu học vẹt. Vòng tốt nhất là vòng ở đáy của đường kiểm tra.

:::code ve-loss
:::

# 6. Trong AI: bốn hình trước khi huấn luyện
> Dữ liệu giả lập 300 khách hàng. Mỗi khung trả lời một câu hỏi.

:::chay bon_hinh.py
import matplotlib.pyplot as plt
import numpy as np

r = np.random.default_rng(3)
tuoi = r.normal(35, 8, 300).clip(18, 70)
chi = r.lognormal(5, 1, 300)  #: Tiền chi tiêu: đa số ít, vài người rất nhiều.
roi = r.random(300) < 0.12 + 0.25 * (chi < 100)  #: Người chi ít thì dễ rời bỏ hơn.

fig, ((a, b), (c, d)) = plt.subplots(2, 2, figsize=(7, 5.4))  #: Hai hàng hai cột, nhận về bốn khung.
a.hist(chi, bins=30)
a.set(title="Chi tiêu: đuôi rất dài", xlabel="nghìn đồng", ylabel="số người")
b.hist(np.log10(chi), bins=30)  #: Lấy log10 rồi mới vẽ. Đuôi dài co lại thành hình chuông.
b.set(title="Vẫn dữ liệu đó, lấy log", xlabel="log10 của chi tiêu")
c.scatter(tuoi, chi, s=10, alpha=0.4)  #: `alpha` làm chấm trong suốt, chỗ nào đông thì đậm lên. `s` là cỡ chấm.
c.set(title="Tuổi có liên quan chi tiêu?", xlabel="tuổi", ylabel="nghìn đồng", yscale="log")
nhom = [chi < 100, (chi >= 100) & (chi < 300), chi >= 300]
d.bar(["dưới 100", "100 tới 300", "trên 300"], [100 * roi[n].mean() for n in nhom])  #: Mỗi cột là tỉ lệ rời bỏ của một nhóm.
d.set(title="Nhóm nào hay rời bỏ?", ylabel="% rời bỏ")
fig.tight_layout()
plt.show()
print("mỗi nhóm có", [int(n.sum()) for n in nhom], "người")  #: Luôn in kèm số người. Tỉ lệ tính trên 5 người thì không đáng tin.
:::

Từ bốn hình này rút ra được ba việc: lấy log cột chi tiêu trước khi đưa vào mô hình, đừng mong đoán được chi tiêu từ tuổi, và nhóm chi ít cần xem kỹ.

**Seaborn** là thư viện xây trên Matplotlib. Nó nhận thẳng một DataFrame: `sns.histplot(df, x="chi", hue="roi")` tự chia màu theo nhóm và ghi chú thích. Nó vẫn vẽ lên Axes, nên những gì học ở đây dùng lại được hết. Trang này không chạy được Seaborn, bạn cài về máy bằng `pip install seaborn`.

# 7. Lỗi hay gặp
> Không lỗi nào làm chương trình dừng. Hình cứ sai lặng lẽ.

:::hoi loi-1
Muốn mỗi lần thử nghiệm ra một hình riêng. In ra gì?
```
import matplotlib.pyplot as plt
for loss in ([3, 2, 1], [5, 4, 4]):
    plt.plot(loss)
print(len(plt.gcf().axes), len(plt.gca().lines))
```
- [ ] 2 1 :: Không có dòng nào tạo tờ giấy mới, nên chỉ có một khung.
- [ ] 1 1 :: Đường cũ không bị xóa đi khi vẽ đường mới.
- [x] 1 2 :: Cả hai đường nằm chung một khung. Gọi `fig, ax = plt.subplots()` trong vòng lặp thì mới ra hai hình.
:::

:::hoi loi-2 tay
Chạy trên máy: gọi `plt.show()` trước, rồi mới `plt.savefig("loss.png")`. File ảnh trắng trơn. Vì sao?
- [ ] Vì đuôi `.png` không giữ được màu của đường vẽ :: PNG giữ màu tốt.
- [x] Vì `show()` xong thì tờ giấy cũ đã bị đóng, lệnh sau lưu một tờ mới :: Lưu trước rồi hãy hiện. Hoặc dùng `fig.savefig(...)`, vì `fig` luôn chỉ đúng tờ giấy của mình.
- [ ] Vì phải đợi vài giây cho máy ghi xong hình ra ổ đĩa :: Lệnh lưu chỉ trả về khi đã ghi xong.
:::

# 8. Bài tập
> Tự viết ba việc mà Matplotlib làm ngầm: đếm thùng, đổi ra điểm ảnh, và chọn vạch chia.

:::baitap chia-thung ra-pixel vach-chia
:::

# 9. Kiểm tra
> Lấy một biểu đồ trên báo ra soi thử.

:::giaithich giai-thich
Người ta đưa bạn một biểu đồ cột cho thấy mô hình mới "vượt trội". Bạn kiểm tra những gì trước khi tin?
- Trục dọc có bắt đầu từ 0 không, vì mắt đọc cột bằng chiều dài.
- Trục ghi cái gì, đơn vị gì, có phải thang log không.
- Mỗi cột tính trên bao nhiêu mẫu.
- Chênh lệch thật là bao nhiêu, tính bằng số chứ không bằng hình.
- Người vẽ có bỏ bớt nhóm nào hay chỉ chọn khoảng thời gian đẹp không.
:::

:::hoi kt-1 tay
Bạn muốn biết trong bảng có nhà nào giá vô lý không, ví dụ 0 đồng. Vẽ gì?
- [ ] Hình cột, mỗi nhà một cột, xếp theo thứ tự trong bảng :: Vài nghìn nhà thì thành vài nghìn cột, không đọc được.
- [x] Histogram của cột giá :: Số lạ hiện ra thành một cột đứng tách riêng ở hai đầu. Nhớ in thêm min và max.
- [ ] Đường nối giá các nhà :: Các nhà không có thứ tự thời gian, đường nối không có nghĩa gì.
:::

:::hoi kt-2 tay
Loss của 200 vòng đi từ 1 000 xuống 0,01. Vẽ bằng thang thường thì thấy gì?
- [ ] Thấy rõ từng giai đoạn học của mô hình từ đầu tới cuối :: Đoạn cuối bị ép sát đáy.
- [x] Một vách rơi thẳng đứng, rồi một đường phẳng sát đáy :: Từ 1 xuống 0,01 là tốt lên 100 lần, nhưng trên thang này chỉ cao chưa tới một điểm ảnh. Dùng thang log.
- [ ] Báo lỗi vì số quá nhỏ :: Matplotlib vẽ bình thường, chỉ là bạn không thấy gì.
:::
