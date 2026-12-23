---
title: Backtracking
phase: 3
order: 22
summary: Thử mọi khả năng một cách có trật tự. Chọn, đi tiếp, rồi bỏ chọn để thử cái khác.
pattern: chọn, đi sâu, bỏ chọn, cắt nhánh
needs: [dfs, de-quy]
mainTask: tap-con
lab:
  id: backtracking
  title: Backtracking
  text: Cây các lựa chọn mọc ra khi chạy, và cắt nhánh làm nó nhỏ đi bao nhiêu.
videos:
  - "REOH22Xwdkk | Subsets - Backtracking - Leetcode 78 | NeetCode | Xem sau khi nộp bài chính | Vẽ cây quyết định trước khi viết code. | Vì sao phải chép danh sách khi ghi kết quả?"
  - "GBKI9VSKdGg | Combination Sum - Backtracking - Leetcode 39 - Python | NeetCode | Xem sau khi làm bài Tổng bằng k | Cho thấy cách tránh sinh ra bộ trùng nhau. | Hai nhánh của cây ở bài này nghĩa là gì?"
sources:
  - "itertools | https://docs.python.org/3/library/itertools.html | combinations, permutations và product có sẵn, dùng để đối chiếu"
---

# 1. Chọn món
> Quán có 10 loại topping. Mỗi loại lấy hoặc không lấy.

:::hoi doan-1 tay
Có bao nhiêu cách chọn?
- [ ] 20 :: Đó là khi chỉ được chọn đúng một loại, lấy hoặc không.
- [ ] 100 :: Không phải 10 × 10.
- [x] 1 024 :: Mỗi loại có 2 khả năng, độc lập với nhau: 2 × 2 × ... 10 lần. 20 loại thì hơn một triệu, 30 loại thì hơn một tỷ.
:::

:::hoi nhac-1
Nhắc bài list. In ra gì?
```
ra, dang = [], []
for x in [1, 2]:
    dang.append(x)
    ra.append(dang)
print(ra)
```
- [ ] [[1], [1, 2]] :: `ra` không cất bản sao, nó cất cùng một list hai lần.
- [x] [[1, 2], [1, 2]] :: Hai phần tử của `ra` cùng trỏ tới `dang`. Lỗi này là lỗi số một của backtracking, bước 7 sẽ gặp lại.
- [ ] [1, 2] :: `ra` chứa các list chứ không chứa số.
:::

# 2. Đi mê cung có dây
> Tới ngã rẽ, chọn một lối. Cụt thì lần dây về ngã rẽ đó, thử lối khác.

Điểm mấu chốt: khi quay về, mọi thứ phải **y như lúc chưa rẽ**. Nếu trên đường đi bạn nhặt chìa khóa, quay về phải trả lại chỗ cũ.

Khuôn chung cho mọi bài:

```
def thu(trang_thai):
    if xong: ghi lại một bản sao; return
    for lua_chon in cac_lua_chon:
        chọn
        thu(trạng thái mới)
        bỏ chọn
```

Ba dòng *chọn, đi tiếp, bỏ chọn* luôn đi cùng nhau.

# 3. Cắt nhánh
> Thử hết thì chậm. Cái hay là biết sớm mà không thử.

Backtracking vẫn là O(2ⁿ) hoặc O(n!) trong trường hợp xấu. Nhưng nếu nhìn một nhánh mà biết chắc bên dưới không có đáp án thì **bỏ cả nhánh**. Đặt 8 con hậu trên bàn cờ: thử mọi cách đặt là hơn 4 tỷ, cắt nhánh sớm thì chỉ còn khoảng 2 000 lần đặt.

Cắt được ở tầng càng cao thì càng lời. Vì vậy người ta hay xếp dữ liệu trước, hoặc xét chỗ khó nhất trước.

:::hoi vi-sao tay
Tìm các số có tổng bằng 10 từ dãy số dương. Đang có tổng 12 thì làm gì?
- [ ] Thử tiếp, biết đâu lại đúng :: Các số đều dương nên tổng chỉ tăng.
- [x] Quay lại ngay :: Mọi khả năng bên dưới đều vượt quá 10. Bỏ một nhánh là bỏ được cả trăm khả năng.
- [ ] Dừng cả chương trình :: Các nhánh khác vẫn có thể có đáp án.
:::

# 4. Cây các lựa chọn
> Mỗi nút là một trạng thái. Đi xuống là chọn, đi lên là bỏ chọn.

## Vì sao phải "bỏ chọn"

Chỉ có **một** danh sách `dang` dùng chung cho cả cây. Nếu thử xong nhánh này mà không trả nó về như cũ, nhánh sau sẽ thừa hưởng rác của nhánh trước.

Còn cách khác là mỗi nhánh giữ bản sao riêng: `thu(dang + [x])`. Không cần bỏ chọn, dễ viết đúng hơn, nhưng chép lại ở mỗi bước nên chậm hơn.

:::chay hoan_vi.py
def hoan_vi(ds):
    ra, dang, dung = [], [], set()  #: Kết quả, dãy đang dựng, và những vị trí đã dùng.
    def thu():
        if len(dang) == len(ds):  #: Đủ dài: một đáp án hoàn chỉnh.
            ra.append(dang[:])  #: Phải cất **bản sao**. Cất `dang` thì mọi đáp án đều là cùng một list, và cuối cùng nó rỗng.
            return
        for i, x in enumerate(ds):
            if i in dung:  #: Mỗi phần tử chỉ dùng một lần.
                continue
            dang.append(x); dung.add(i)  #: Chọn.
            thu()  #: Đi tiếp xuống dưới.
            dang.pop(); dung.remove(i)  #: Bỏ chọn, trả mọi thứ về **đúng** như trước khi chọn.
    thu()
    return ra
print(hoan_vi("abc"))
:::

**Đếm trước khi viết.** Có bao nhiêu lá thì ít nhất tốn bấy nhiêu công: tập con có 2ⁿ, hoán vị có n!. Với n = 20, 2ⁿ là một triệu, chạy được. Còn 20! là hai tỷ tỷ, không cách nào chạy hết nếu không cắt nhánh.


:::thuat khoa=tap-con
## Mọi tập con
goi: tap_con(ds)
nhap: ds = [1, 2, 3] :: Các phần tử
mau: Hai phần tử | ds=[1, 2]
mau: Rỗng | ds=[]
kiem: len(ds) <= 4 :: Tối đa 4 phần tử, vì số khả năng gấp đôi mỗi lần thêm.
ve: caygoi | ten=Cây lựa chọn, mỗi tầng quyết định một phần tử
ve: hang dang | ten=Đang chọn
ve: chu "  ".join("{" + ", ".join(map(str, r)) + "}" for r in ra) | ten=Đã ghi lại
nhan: {dang if dang else "[ ]"}
chi: thu
do: ds = list(range(n)) | 1,2,3,4,5,6,7,8
---
ra, dang = [], []

def thu(ds, i):
    if i == len(ds):  #= Đã quyết định xong mọi phần tử
        ra.append(dang[:])  #= Ghi lại một bản sao  #+ tập con  #: Quyết định xong. Ghi lại một bản sao của {dang}.
        return
    dang.append(ds[i])  #= Chọn phần tử thứ i  #: Chọn {ds[i]}.
    thu(ds, i + 1)  #= Đi tiếp với phần còn lại
    dang.pop()  #= Bỏ chọn  #: Bỏ {ds[i]} ra, trở lại như trước khi chọn. Giờ thử trường hợp không có nó.
    thu(ds, i + 1)  #= Đi tiếp khi không có nó

def tap_con(ds):
    thu(ds, 0)
    return ra
## Tổng bằng k, có cắt nhánh
goi: tim(sorted(ds), k)
nhap: ds = [2, 3, 5, 6] :: Các số dương
nhap: k = 8 :: Tổng cần có
mau: Không có | ds=[4, 6] | k=5
kiem: 1 <= len(ds) <= 6 and min(ds) > 0 and k <= 20 :: Tối đa 6 số dương, tổng không quá 20.
ve: caygoi | ten=Cây lựa chọn
ve: hang dang | ten=Đang chọn
ve: chu "  ".join(map(str, ra)) | ten=Đã ghi lại
bien: con
nhan: còn {con}
chi: thu
---
ra, dang = [], []

def thu(ds, i, con):
    if con == 0:
        ra.append(dang[:])  #: Tổng vừa đủ. Ghi lại {dang}.
        return
    for j in range(i, len(ds)):
        if ds[j] > con:  #+ lần thử  #: Thử {ds[j]}, còn thiếu {con}. || Quá lớn. Các số sau còn lớn hơn, cắt cả nhánh. || Vừa.
            break
        dang.append(ds[j])
        thu(ds, j + 1, con - ds[j])
        dang.pop()  #: Bỏ {ds[j]}, thử số tiếp theo.

def tim(ds, k):
    thu(ds, 0, k)
    return ra
:::

Ở chương trình thứ hai, vòng lặp bắt đầu từ `i` chứ không phải từ 0. Nhờ vậy `{2, 6}` chỉ được sinh ra một lần, không có thêm `{6, 2}`.

# 5. Tự code: mọi tập con
> Chọn, đi tiếp, bỏ chọn.

:::code tap-con
:::

# 6. Trong AI: grid search và beam search
> Thử mọi tổ hợp hyperparameter chính là backtracking.

:::chay grid.py
luoi = {"lr": [0.1, 0.01], "batch": [16, 32, 64], "dropout": [0.0, 0.5]}  #: Các giá trị muốn thử của từng hyperparameter.

def sinh(khoa, dang, bo_nho_toi_da):  #: `khoa` là những tên còn phải chọn, `dang` là phần đã chọn.
    if not khoa:  #: Chọn đủ rồi.
        yield dict(dang)  #: Đưa ra **bản sao**, vì `dang` sắp bị sửa tiếp.
        return
    ten, *con = khoa  #: Tách phần tử đầu ra, phần còn lại gom vào `con`.
    for v in luoi[ten]:
        if ten == "batch" and v > bo_nho_toi_da:  #: Biết chắc không vừa bộ nhớ thì bỏ cả nhánh, khỏi thử các giá trị dropout bên dưới.
            continue                       # cắt nhánh: khỏi thử dropout cho batch này
        dang[ten] = v  #: Chọn.
        yield from sinh(con, dang, bo_nho_toi_da)  #: Chuyển tiếp mọi thứ mà lời gọi con đưa ra.
        del dang[ten]  #: Bỏ chọn.

ds = list(sinh(list(luoi), {}, 32))  #: `list(luoi)` là danh sách tên. Giới hạn bộ nhớ là 32.
print(len(ds), "tổ hợp thay vì", 2 * 3 * 2)
print(ds[0])
:::

Khi LLM sinh chữ, mỗi bước có hàng chục nghìn lựa chọn, thử hết là không thể. **Beam search** giữ lại vài nhánh tốt nhất ở mỗi tầng và bỏ phần còn lại. Đó là cắt nhánh mà chấp nhận có thể bỏ lỡ câu tốt nhất.

# 7. Lỗi hay gặp
> Quên bản sao, quên bỏ chọn.

:::hoi loi-1
In ra gì?
```
ra, dang = [], []
def thu(ds, i):
    if i == len(ds):
        ra.append(dang)
        return
    dang.append(ds[i])
    thu(ds, i + 1)
    dang.pop()
    thu(ds, i + 1)
thu([1, 2], 0)
print(ra)
```
- [ ] [[1, 2], [1], [2], []] :: Đó là kết quả đúng nếu viết `dang[:]`.
- [x] [[], [], [], []] :: Bốn phần tử cùng trỏ tới một list, và lúc chạy xong list đó đã rỗng. Luôn ghi một bản sao.
- [ ] [[1, 2], [1, 2], [1, 2], [1, 2]] :: `dang` tiếp tục thay đổi sau khi được ghi.
:::

:::hoi loi-2 tay
Quên dòng `dang.pop()`. Chuyện gì xảy ra?
- [ ] Python báo lỗi ngay ở lần quay lui đầu tiên vì list quá dài :: Không có gì để báo lỗi.
- [x] Các nhánh sau bị dính phần tử của nhánh trước :: Quay về ngã rẽ mà không trả đồ về chỗ cũ. Kết quả dài dần ra và sai.
- [ ] Chạy chậm hơn :: Số lần gọi vẫn vậy, chỉ có kết quả sai.
:::

# 8. Bài tập
> Vẽ cây lựa chọn hai tầng đầu trước khi viết.

:::baitap hoan-vi sinh-ngoac n-hau
:::

# 9. Kiểm tra
> Dùng hình ảnh mê cung nếu thấy dễ hơn.

:::giaithich giai-thich
Vì sao bước bỏ chọn là bắt buộc trong backtracking?
- Mọi nhánh dùng chung một trạng thái, ví dụ cùng một list.
- Thử xong một nhánh, trạng thái phải trở lại đúng như trước khi rẽ.
- Nếu không, nhánh tiếp theo bắt đầu với dữ liệu thừa của nhánh trước.
- Cách khác là truyền bản sao cho mỗi nhánh, khỏi phải bỏ chọn nhưng tốn bộ nhớ hơn.
:::

:::hoi kt-1 tay
Tập có 15 phần tử thì có bao nhiêu tập con, và thêm một phần tử nữa thì sao?
- [ ] 225, thêm 31 nữa :: Không phải n².
- [x] 32 768, thêm một phần tử thì gấp đôi :: 2¹⁵ rồi 2¹⁶. Vì vậy cách này chỉ hợp khi n nhỏ hoặc cắt nhánh rất tốt.
- [ ] 15!, thêm một phần tử nữa thì nhân với 16 :: Đó là số hoán vị.
:::
