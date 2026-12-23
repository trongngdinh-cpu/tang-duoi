---
title: Debug và viết test
phase: 1
order: 24
summary: Tìm bug bằng cách thu hẹp, không phải đoán. Và viết test để bug đó không quay lại.
pattern: chia đôi để tìm lỗi, test ở mép
needs: [exception, module-venv]
mainTask: viet-test
videos:
  - id: "6tNS--WetLI"
    title: "Python Tutorial: Unit Testing Your Code with the unittest Module"
    range: "Xem cả video. Video dùng unittest có sẵn, còn bài này dùng pytest, ý tưởng giống nhau"
    why: "Có phần test khi gọi mạng bằng cách thay hàm thật bằng hàm giả."
    ask: "Vì sao test này không được phụ thuộc vào test khác?"
pcc: Chương 11, testing your code | Dùng pytest từ đầu.
sources:
  - title: Get Started, tài liệu pytest
    url: https://docs.pytest.org/en/stable/getting-started.html
    note: Tên file test_*.py, hàm test_*, pytest.raises
    checked: "2026-12-22"
---

# 1. Đọc báo lỗi từ đâu
> Python in ra cả một đoạn dài. Dòng nào đáng đọc nhất?

:::hoi doan-1 tay
Một traceback dài 12 dòng hiện ra. Nên đọc dòng nào trước?
- [ ] Dòng đầu tiên :: Dòng đầu chỉ là chữ "Traceback (most recent call last)".
- [x] Dòng cuối cùng :: Đó là loại lỗi và thông báo. Sau đó đọc ngược lên để tìm dòng cuối cùng **thuộc file của bạn**.
- [ ] Đọc hết từ trên xuống :: Nhiều dòng thuộc về thư viện, không phải code của bạn.
:::

:::hoi nhac-1
Nhắc bài exception. In ra gì?
```
def f():
    try:
        return "a"
    finally:
        print("b")
print(f())
```
- [ ] a :: `finally` chạy trước khi hàm thật sự trả về.
- [x] b a :: Tới `return` thì `finally` chạy trước, rồi "a" mới ra tới người gọi.
- [ ] a b :: Giá trị trả về chỉ được in sau khi hàm xong hẳn.
:::

# 2. Tìm bóng đèn hỏng
> Dây đèn 100 bóng mắc nối tiếp, một bóng hỏng, cả dây tắt.

Thử từng bóng thì mất 100 lần. Đo ở giữa dây: nửa trước có điện không? Có thì lỗi ở nửa sau. Mỗi lần đo bỏ được một nửa, 7 lần là tìm ra.

Debug cũng vậy. Chương trình có 10 bước, đầu vào đúng, đầu ra sai. In giá trị ở bước 5. Đúng thì lỗi nằm sau, sai thì lỗi nằm trước.

Quy trình:

1. **Làm lại được** lỗi, với đầu vào nhỏ nhất có thể.
2. **Đoán** một nguyên nhân, và nghĩ xem nếu đúng thì sẽ thấy gì.
3. **Đo** để kiểm tra. Sai thì đoán tiếp.
4. **Sửa**, rồi viết test cho đúng trường hợp đó.

Bỏ qua bước 1 và 2 mà sửa bừa là cách mất cả buổi tối.

# 3. Vì sao phải viết test
> Bạn đã chấm bằng test suốt 22 bài rồi.

Không có test thì mỗi lần sửa code, bạn phải tự chạy thử lại mọi thứ bằng tay. Vài tuần sau bạn sẽ không dám sửa nữa.

Test tốt gồm ba nhóm:

- **Bình thường**: trường hợp ai cũng nghĩ tới.
- **Ở mép**: rỗng, một phần tử, số 0, số âm, trùng nhau, đúng bằng mốc.
- **Đầu vào sai**: hàm phải báo lỗi rõ ràng.

Phần lớn bug nằm ở nhóm hai.

## `assert` và Pytest

`assert điều_kiện` nghĩa là: "tôi **cam đoan** điều này đúng". Đúng thì không có gì xảy ra. Sai thì chương trình dừng với `AssertionError`.

:::chay test_dau_tien.py
def giam_gia(gia, phan_tram):  #: Hàm cần kiểm tra.
    return gia - gia * phan_tram / 100
def test_binh_thuong():  #: Một test là một hàm có tên bắt đầu bằng `test_`. Tên nói rõ đang kiểm chuyện gì.
    assert giam_gia(200, 10) == 180  #: Gọi hàm với đầu vào bạn **tự tính được** đáp án bằng tay.
def test_o_mep():
    assert giam_gia(200, 0) == 200, "giảm 0% thì giá phải giữ nguyên"  #: Phần sau dấu phẩy là lời nhắn khi hỏng.
    assert giam_gia(0, 50) == 0
def test_vo_ly():
    assert giam_gia(200, 150) >= 0, "giá không được âm"  #: Trường hợp này sẽ hỏng: giảm 150% ra giá âm. Test vừa tìm ra một bug.
for t in (test_binh_thuong, test_o_mep, test_vo_ly):  #: Pytest làm đúng việc này: tìm mọi hàm `test_`, chạy từng cái, báo cái nào hỏng.
    try:
        t()
        print("qua ", t.__name__)
    except AssertionError as e:
        print("HỎNG", t.__name__, "-", e)
:::

Trên máy bạn, đặt test trong file `tests/test_gia.py`, cài `python -m pip install pytest`, rồi gõ `python -m pytest`. Nó tự tìm và chạy hết.

## Làm sao biết bộ test đã đủ tốt

Tự tay làm hỏng hàm: đổi `>` thành `>=`, bỏ một dòng, trả về 0. Test vẫn qua thì test chưa đủ. Đây chính là cách bài tập của bước 5 chấm bạn.

# 4. Tìm bug bằng cách nhìn
> Ba hàm này đều sai. Chạy từng bước, đoán chỗ sai trước khi tới cuối.

:::lab
## Trung bình sai
def tb(ds):
    tong = 0
    for x in ds:
        tong += x
        return tong / len(ds)

print(tb([2, 4, 6]))
? 5 return | 4.0 | 12
## Lớn nhất sai
def lon_nhat(ds):
    lon = 0
    for x in ds:
        if x > lon:
            lon = x
    return lon

print(lon_nhat([-3, -7]))
? 6 return | -3 | -7
## Gom nhóm sai
rong = []
nhom = {"chan": rong, "le": rong}
for x in [1, 2, 3]:
    if x % 2 == 0:
        nhom["chan"].append(x)
    else:
        nhom["le"].append(x)
print(nhom["chan"])
? 8 | [2] | []
:::

Trên máy bạn, đặt dòng `breakpoint()` vào chỗ nghi ngờ rồi chạy. Chương trình dừng ở đó và cho bạn gõ lệnh: `p x` để xem x, `n` để sang dòng sau, `c` để chạy tiếp. VS Code có nút bấm cho cùng việc này: bấm vào lề trái cạnh số dòng, rồi nhấn F5.

Có code khó hiểu thì dán vào trang Thí nghiệm, mục Bộ nhớ Python.

# 5. Tự code: viết test bắt được bug
> Lần này đảo vai. Bạn viết test, còn trang này đưa cho bạn những hàm sai.

:::code viet-test
:::

# 6. Trong AI: bug không báo lỗi
> Code AI sai thường vẫn chạy, chỉ là điểm số thấp đi.

:::chay kiem_tra_du_lieu.py
def chuan_hoa(ds):  #: Kéo mọi số về khoảng từ 0 tới 1. Nhiều model học tốt hơn khi các cột có cùng cỡ.
    """Đưa về khoảng 0 tới 1"""
    nho, lon = min(ds), max(ds)  #: Tìm hai đầu mút.
    return [(x - nho) / (lon - nho) for x in ds]  #: Trừ số nhỏ nhất rồi chia cho độ rộng. Số nhỏ nhất thành 0, lớn nhất thành 1.

def test_chuan_hoa():  #: Nhóm bình thường.
    kq = chuan_hoa([10, 20, 30])  #: Đầu vào dễ tới mức nhẩm được.
    assert kq == [0, 0.5, 1], kq  #: `, kq` ở cuối để khi hỏng thì in luôn kết quả thật ra.
    assert min(chuan_hoa([-5, 3, 8])) == 0  #: Không tính tay từng số được thì kiểm **tính chất**: nhỏ nhất phải là 0.
    assert max(chuan_hoa([-5, 3, 8])) == 1

test_chuan_hoa()  #: Gọi test. Không có gì xảy ra nghĩa là qua.
print("nhóm bình thường: qua")

try:  #: Thử trường hợp ở mép.
    chuan_hoa([7, 7, 7])  #: Mọi số bằng nhau nên độ rộng là 0, chia cho 0.
except ZeroDivisionError:
    print("nhóm ở mép: hỏng khi mọi giá trị bằng nhau")

train, test = [0, 10], [5, 20]  #: Tình huống thật: học trên `train`, đánh giá trên `test`.
print("cách đúng :", [(x - min(train)) / (max(train) - min(train)) for x in test])  #: Dùng min, max của **train** cho dữ liệu test. Lúc chạy thật bạn không biết trước dữ liệu tương lai.
print("cách sai  :", chuan_hoa(test))  #: Dùng min, max của chính test. Chạy êm, nhưng số 5 ở đây thành 0 còn ở trên là 0.5: cùng một giá trị mà hai nghĩa.
:::

Hai dòng cuối là bug nổi tiếng: chuẩn hóa tập test bằng số của chính nó. Không có lỗi nào báo, nhưng kết quả đánh giá sai. Phase 5 sẽ gọi tên nó là data leakage và cách tránh.

# 7. Lỗi hay gặp
> Test xanh hết chưa chắc là code đúng.

:::hoi loi-1
Test này có qua không?
```
def cong(a, b):
    return a * b
assert cong(2, 2) == 4
print("qua")
```
- [x] qua :: 2 + 2 và 2 * 2 đều là 4. Chọn số khiến các cách làm sai cho ra kết quả khác nhau, ví dụ `cong(2, 3)`.
- [ ] Báo AssertionError :: Đáng lẽ nên như vậy, nhưng số 2 và 2 không phân biệt được cộng với nhân.
- [ ] Báo TypeError :: Nhân hai số là hợp lệ.
:::

:::hoi loi-2
In ra gì?
```
def f():
    return 0.1 + 0.2
assert f() == 0.3
print("qua")
```
- [ ] qua :: Nhớ bài Số và chữ: hai vế lệch nhau ở chữ số cuối.
- [x] Báo AssertionError :: Với số thực thì viết `assert abs(f() - 0.3) < 1e-9`, hoặc `pytest.approx(0.3)`.
- [ ] 0.3 :: Không có dòng nào in giá trị của `f()`.
:::

:::hoi loi-3 tay
Bạn vừa sửa xong một bug. Việc nào nên làm **trước** khi sửa?
- [ ] Viết lại cả hàm cho gọn và dễ đọc hơn, rồi mới đi tìm chỗ sai :: Đổi nhiều thứ cùng lúc thì không biết cái nào đã sửa được lỗi.
- [x] Viết một test làm lộ ra đúng bug đó và nhìn nó đỏ :: Thấy test đỏ rồi chuyển xanh thì mới chắc là bạn đã sửa đúng chỗ, và bug không lén quay lại.
- [ ] Bọc try except quanh chỗ lỗi :: Giấu bug đi không phải là sửa.
:::

# 8. Bài tập
> Hai bài đầu là code có sẵn bị sai. Tìm bug trước, đừng viết lại từ đầu.

:::baitap sua-dem-nguoc sua-gop tim-commit-hong
:::

# 9. Kiểm tra
> Nghĩ tới lần gần nhất bạn mất nhiều giờ vì một bug.

:::giaithich giai-thich
Bạn sẽ chọn những trường hợp nào để test hàm tìm số lớn nhất trong list? Vì sao?
- Trường hợp bình thường, số lớn nhất nằm ở giữa.
- List một phần tử, và list rỗng.
- Toàn số âm, để bắt lỗi khởi tạo bằng 0.
- Số lớn nhất ở đầu, ở cuối, và bị trùng.
:::

:::hoi kt-1 tay
pytest tự tìm thấy test nào?
- [ ] Mọi hàm có `assert` ở bên trong, trong mọi file `.py` của project :: Khi đó nó sẽ chạy cả code thường của bạn.
- [x] Hàm tên `test_...` trong file tên `test_*.py` hoặc `*_test.py` :: Đặt đúng tên là đủ, rồi gõ `pytest` ở thư mục project.
- [ ] Hàm nào có chữ assert :: pytest nhìn tên, không nhìn ruột hàm.
:::
