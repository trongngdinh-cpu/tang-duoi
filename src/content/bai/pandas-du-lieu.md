---
title: Pandas và làm sạch dữ liệu
phase: 5
order: 2
summary: Bảng dữ liệu thật thì thiếu ô, lẫn đơn vị, trùng dòng. Cách nhìn, sửa, gộp nhóm mà không phá hỏng nó.
pattern: nhìn trước, sửa sau, ghi lại từng việc
needs: [ml-la-gi, sql-join-index]
mainTask: lam-sach
lab:
  id: group-by
  title: Chia nhóm, tính, ghép lại
  text: groupby làm gì bên trong, từng dòng một.
videos:
  - "ZyhVh-qRZPA | Python Pandas Tutorial (Part 1): Getting Started with Data Analysis - Installation and Loading Data | Corey Schafer | Cả video, rồi xem tiếp các phần sau khi cần | Dùng bộ khảo sát Stack Overflow, dữ liệu thật và bẩn thật. | Vì sao nên xem shape và info trước mọi việc khác?"
sources:
  - "10 minutes to pandas | https://pandas.pydata.org/docs/user_guide/10min.html | Các thao tác cơ bản"
  - "Group by, split-apply-combine | https://pandas.pydata.org/docs/user_guide/groupby.html | Ba bước của groupby"
  - "Copy-on-Write | https://pandas.pydata.org/docs/user_guide/copy_on_write.html | Hành vi mặc định từ pandas 3.0"
---

# 1. Tuổi trung bình là 187
> Bạn nhận một file CSV khách hàng và tính tuổi trung bình.

:::hoi doan-1 tay
Con số 187 từ đâu ra?
- [ ] Hàm mean bị lỗi :: Hàm mean chỉ cộng rồi chia.
- [x] Ô không biết tuổi được ghi là 999 :: Rất nhiều hệ thống cũ dùng 999, -1 hoặc 0 thay cho "không có". Bảng không báo gì cả, chỉ kết quả là vô lý.
- [ ] Khách hàng sống rất thọ :: Hãy nhìn `min` và `max` trước khi tin.
:::

:::hoi nhac-1 tay
Nhắc bài SQL JOIN. `GROUP BY thanh_pho` rồi `AVG(tien)` cho ra mấy dòng?
- [ ] Bằng số khách hàng :: Các dòng cùng nhóm đã gộp lại.
- [x] Mỗi thành phố một dòng :: Pandas làm y như vậy bằng `df.groupby("thanh_pho")["tien"].mean()`.
- [ ] Một dòng :: Chỉ khi không có GROUP BY.
:::

# 2. Nhận bàn giao một căn bếp
> Trước khi nấu, mở hết các tủ ra xem.

Hộp nào hết hạn, hộp nào dán nhầm nhãn, hộp nào trống. Đừng nấu ngay rồi mới biết hộp "đường" là muối.

Với dữ liệu cũng vậy: **nhìn trước**. `shape`, `dtypes`, `describe()`, `isna().sum()`, `duplicated().sum()`, `value_counts()`. Năm phút này tiết kiệm năm ngày.

# 3. Bảng có nhãn
> DataFrame là nhiều mảng NumPy cùng chung một bộ nhãn dòng.

## Pandas trong mười dòng

:::chay pandas_10_dong.py
import pandas as pd  #: Ai cũng viết tắt là `pd`.
df = pd.DataFrame({"ten": ["An", "Bình", "Chi", "Dũng"], "lop": ["A", "B", "A", "B"], "diem": [8.0, 6.5, None, 9.0]})  #: Mỗi key là một cột. `None` thành ô thiếu.
print(df)
print(df["diem"].mean())  #: Lấy một cột ra, gọi là **Series**. `mean` tự bỏ qua ô thiếu.
print(df[df["diem"] > 7])  #: Lọc dòng: `df["diem"] > 7` ra một cột `True/False`, đưa vào ngoặc vuông thì giữ dòng `True`. Ô thiếu so với gì cũng ra `False`.
print(df.loc[0, "ten"], df.iloc[-1]["ten"])  #: `loc` tìm theo **nhãn**, `iloc` tìm theo **vị trí**. Lẫn hai cái này là lỗi phổ biến nhất.
df["dat"] = df["diem"] >= 5  #: Thêm cột mới, tính cho cả cột một lần, không cần vòng lặp.
print(df.groupby("lop")["diem"].agg(["count", "mean"]))  #: Chia theo lớp, mỗi lớp tính hai con số. `count` không đếm ô thiếu, nên lộ ra lớp A chỉ có một điểm.
:::

Ô thiếu là **NaN** (*not a number*). Nó không bằng bất cứ thứ gì, kể cả chính nó. Muốn hỏi "ô này có thiếu không" thì dùng `isna()`, đừng dùng `== None`.


- Mỗi **cột** là một mảng, có kiểu riêng. Vì vậy tính theo cột thì nhanh, lặp từng dòng thì rất chậm.
- **Index** là nhãn của dòng. Cộng hai Series thì pandas ghép theo **nhãn**, không theo vị trí.
- Ô thiếu là `NaN`. Nó lan qua mọi phép tính, và `NaN != NaN`.

**Ba cách xử lý ô thiếu**, chọn theo lý do nó thiếu:

1. Bỏ dòng: khi thiếu ít và ngẫu nhiên.
2. Điền giá trị giữa (trung vị, loại phổ biến), kèm một cột 0/1 ghi "chỗ này từng thiếu".
3. Để nguyên: vài mô hình cây tự xử lý được.

Người thu nhập cao hay bỏ trống ô thu nhập. Khi đó "thiếu" tự nó đã là thông tin, bỏ dòng là làm lệch dữ liệu.

:::hoi vi-sao tay
Vì sao nên thêm cột "từng thiếu" khi điền trung vị?
- [ ] Để bảng đủ số cột như lúc đầu, vì điền trung vị làm mất đi một cột :: Bảng rộng hơn chứ không đẹp hơn.
- [x] Để mô hình vẫn biết chỗ nào là số thật, chỗ nào là số điền vào :: Điền xong mà không ghi lại thì thông tin "người này không khai" mất vĩnh viễn.
- [ ] Vì pandas bắt buộc :: Không có luật nào như vậy.
:::

# 4. Chia, tính, ghép
> groupby chỉ là một dict các nhóm.

:::thuat
## Bên trong groupby
goi: gop_nhom(dong)
nhap: dong = [["HN", 30], ["SG", 50], ["HN", 10], ["DN", 20], ["SG", 70]] :: Các dòng (thành phố, tiền)
mau: Có ô thiếu | dong=[["HN", 30], ["SG", None], ["HN", 10], ["SG", 70]]
mau: Một nhóm | dong=[["HN", 1], ["HN", 2], ["HN", 6]]
kiem: 1 <= len(dong) <= 8 and all(len(d) == 2 for d in dong) :: Từ 1 tới 8 dòng, mỗi dòng 2 giá trị.
ve: bang dong | cot=["tp", "tiền"] | tu=[(i, 0), (i, 1)] if i is not None else [] | ten=Bảng gốc
ve: tu nhom | sang=tp | ten=Các nhóm
ve: tu ket_qua | ten=Trung bình mỗi nhóm
---
#%%
def gop_nhom(dong):
    nhom, ket_qua, i, tp = {}, {}, None, None
    for i, (tp, tien) in enumerate(dong):  #= Chia: mỗi dòng vào đúng nhóm của nó
        nhom.setdefault(tp, [])
        if tien is not None:  #: Dòng {i}: {tp}, tiền {tien}. || Có số, bỏ vào nhóm. || Ô thiếu, mean sẽ bỏ qua nó.
            nhom[tp].append(tien)
    i = None
    for tp, ds in nhom.items():  #= Tính: áp hàm lên từng nhóm
        ket_qua[tp] = round(sum(ds) / len(ds), 1) if ds else "NaN"  #= Ghép: gom kết quả lại thành bảng mới  #: Nhóm {tp} có {ds}, trung bình {ket_qua[tp]}.
    return ket_qua
:::

Để ý mẫu "Có ô thiếu": `mean()` lặng lẽ bỏ qua ô thiếu. Nhóm SG chỉ còn một số, trung bình không đáng tin nhưng nhìn vẫn bình thường. Luôn in kèm `count`.

# 5. Tự code: làm sạch một bảng khách hàng
> Đủ các bệnh hay gặp trong một bảng.

:::code lam-sach
:::

# 6. Trong AI: năm phút đầu tiên với một bảng lạ
> Chạy đoạn này trước khi nghĩ tới mô hình.

:::chay nhin_bang.py
import io
import pandas as pd
csv = """ma,tuoi,thanh_pho,chi_tieu,roi_bo
1,25,Hà Nội,120.5,0
2,999,hà nội ,80,0
3,41,Sài Gòn,,1
4,33,Sài Gòn,310,0
4,33,Sài Gòn,310,0
5,29,,95,1
6,52,Hà Nội,1500000,0"""
df = pd.read_csv(io.StringIO(csv))  #: `read_csv` đọc file. `StringIO` làm cho một chuỗi trông như một file.
print(df.dtypes.to_string(), "\n")  #: Kiểu từng cột. Một cột số mà hiện ra `object` hay `str` nghĩa là trong đó có chữ lạ.
thieu = df.isna().sum()  #: `isna` ra bảng `True/False`, cộng theo cột ra số ô thiếu.
print("ô thiếu:", thieu[thieu > 0].to_dict(), "| dòng trùng:", df.duplicated().sum())
print(df[["tuoi", "chi_tieu"]].describe().loc[["min", "50%", "max"]], "\n")  #: Nhìn min và max là thấy ngay giá trị vô lý: tuổi 999. `50%` là trung vị.
print(df["thanh_pho"].value_counts(dropna=False).to_dict())  #: Đếm từng giá trị. Lộ ra `Hà Nội` và `hà nội ` bị coi là hai nơi khác nhau. `dropna=False` để đếm cả ô thiếu.
df["thanh_pho"] = df["thanh_pho"].str.strip().str.title()  #: `.str` áp hàm chuỗi lên cả cột: cắt dấu cách rồi viết hoa đầu từ.
gon = df.drop_duplicates()
print(gon.groupby("thanh_pho")["chi_tieu"].agg(["count", "median", "mean"]))  #: Trung vị và trung bình của Hà Nội cách nhau một trời một vực: có con số khổng lồ đang kéo lệch.
:::

Có người chi 1,5 triệu trong khi người khác vài trăm. Nhầm đơn vị đồng với nghìn đồng, hay khách VIP? **Phải đi hỏi**, không tự đoán.

# 7. Lỗi hay gặp
> Pandas ghép theo nhãn, không theo vị trí.

:::hoi loi-1
Lọc rồi gán một cột mới. In ra gì?
```
import pandas as pd
df = pd.DataFrame({"a": [10, 20, 30]})
b = df[df["a"] > 10].copy()
b["x"] = pd.Series([1, 2])
print(b["x"].tolist())
```
- [ ] [1.0, 2.0] :: Series mới có nhãn 0 và 1, còn `b` có nhãn 1 và 2.
- [x] [2.0, nan] :: Nhãn 1 khớp với số 2, nhãn 2 không có gì. Lọc xong nên `reset_index(drop=True)`.
- [ ] Báo lỗi vì lệch độ dài :: Có Series thì pandas ghép theo nhãn và điền NaN, không báo gì.
:::

:::hoi loi-2 tay
Điền ô thiếu bằng trung bình của **cả bảng**, rồi mới chia train và test. Sai ở đâu?
- [ ] Không sai, trung bình của cả bảng chính xác hơn :: Con số trung bình đó đã nhìn thấy dữ liệu test.
- [x] Thông tin của test lọt vào train :: Gọi là data leakage. Bài Chia tập dành trọn cho chuyện này. Chia trước, tính trung bình trên train, rồi dùng con số đó cho cả hai.
- [ ] Phải điền bằng 0 :: Số 0 còn là một giá trị có nghĩa, thường tệ hơn.
:::

# 8. Bài tập
> Viết bằng pandas, tránh vòng lặp qua từng dòng.

:::baitap dien-theo-nhom khach-hang-tot bang-ngang
:::

# 9. Kiểm tra
> Nhớ căn bếp vừa nhận bàn giao.

:::giaithich giai-thich
Nhận một bảng dữ liệu lạ, bạn kiểm tra những gì trước khi làm bất cứ điều gì?
- Số dòng, số cột, kiểu của từng cột.
- Ô thiếu ở đâu, bao nhiêu, và vì sao thiếu.
- Giá trị nhỏ nhất, lớn nhất để tìm số vô lý như 999.
- Dòng trùng, và các cách viết khác nhau của cùng một loại.
:::

:::hoi kt-1
In ra gì?
```
import pandas as pd
s = pd.Series([1.0, None, 3.0])
print(s.mean(), s.sum(), len(s))
```
- [x] 2.0 4.0 3 :: mean và sum bỏ qua ô thiếu, chia cho 2 chứ không chia cho 3.
- [ ] nan nan 3 :: NumPy thì vậy, pandas mặc định bỏ qua.
- [ ] 1.33 4.0 3 :: Mẫu số là số ô có giá trị.
:::
