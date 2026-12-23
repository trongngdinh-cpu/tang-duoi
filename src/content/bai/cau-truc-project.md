---
title: Cấu trúc project và clean code
phase: 1
order: 25
summary: Tách phần tính toán khỏi phần đọc ghi, đưa phụ thuộc vào từ ngoài, và xếp thư mục cho người khác đọc được.
pattern: hàm thuần, dependency injection
needs: [type-hints, debug-test]
mainTask: tach-ham
videos:
  - id: "sugvnHA7ElY"
    title: "Python Tutorial: if __name__ == '__main__'"
    range: "Xem cả video"
    why: "Ngắn, và là lý do file main.py viết như vậy."
    ask: "Bỏ dòng if đó đi thì chuyện gì xảy ra khi file khác import file này?"
sources:
  - title: src layout vs flat layout, Python Packaging User Guide
    url: https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/
    note: Đặt package trong thư mục src để test chạy trên bản đã cài, không vô tình dùng nhầm bản trong thư mục
    checked: "2026-12-22"
---

# 1. Hàm nào dễ test hơn
> Cả hai tính cùng một thứ.

:::hoi doan-1 tay
Hàm A nhận tên file, tự đọc file, tính trung bình rồi in ra. Hàm B nhận một list số và trả về trung bình. Hàm nào dễ test hơn?
- [ ] A, vì gọi một phát là xong hết, không phải tự chuẩn bị dữ liệu :: Muốn test A phải tạo file thật và bắt chữ in ra màn hình.
- [x] B, vì chỉ cần đưa list vào và so kết quả :: B không đụng tới thế giới bên ngoài. Cùng đầu vào thì luôn cùng đầu ra. Người ta gọi là hàm thuần (pure function).
- [ ] Như nhau :: Thử viết test cho cả hai, bạn sẽ thấy A dài gấp nhiều lần.
:::

:::hoi nhac-1
Nhắc bài module. File `m.py` có `print("nạp")` và hàm `f`. In ra gì?
```
open("m.py", "w").write('print("nạp")\ndef f():\n    return 1')
from m import f
print(f())
```
- [ ] 1 :: import chạy cả file `m.py`, nên dòng print ở đó cũng chạy.
- [x] nạp 1 :: Vì vậy đừng để code chạy thẳng ở ngoài cùng của module. Đặt nó trong hàm `main()`.
- [ ] 1 nạp :: import xảy ra trước khi gọi `f`.
:::

# 2. Nhà bếp và phòng ăn
> Đầu bếp không cần biết món ăn được bưng ra bàn nào.

Trong nhà hàng, bếp chỉ nhận nguyên liệu và trả ra món ăn. Người phục vụ lo việc ghi món, bưng bê, tính tiền. Đổi từ ăn tại chỗ sang giao hàng thì bếp không phải đổi gì.

Chương trình cũng nên chia như vậy:

- **Lõi**: tính toán, luật. Hàm thuần, không đọc file, không gọi mạng, không in.
- **Vỏ**: đọc file, gọi API, in ra màn hình. Càng mỏng càng tốt.

Lõi thì test nhanh và test được hết. Vỏ thì chỉ cần thử vài lần.

# 3. Vì sao người khác phải đọc được
> Code được đọc nhiều lần hơn được viết.

Một project nhỏ nhưng tử tế trông như thế này:

```
du-an/
  README.md          chạy thế nào, làm gì
  pyproject.toml     tên, phiên bản, thư viện cần
  .gitignore
  src/
    du_an/
      __init__.py
      loi.py         tính toán
      kho.py         đọc và ghi file
      main.py        ghép lại
  tests/
    test_loi.py
```

Bốn quy tắc đáng nhớ nhất về code sạch:

- Tên nói lên **ý nghĩa**: `so_ngay_con_lai` tốt hơn `d`.
- Một hàm làm **một việc**. Phải dùng chữ "và" để mô tả thì tách ra.
- Số lạ thì đặt tên: `DIEM_DAT = 5` thay vì số 5 nằm rải rác.
- Ghi chú để nói **vì sao**, còn code đã nói làm gì.

## Nhìn một hàm bẩn thành sạch

Cùng một việc, viết hai kiểu. Đọc bản đầu rồi thử hỏi: test nó bằng cách nào?

:::chay truoc_va_sau.py
import json
def xu_ly(f):  #: **Bản bẩn.** Tên hàm không nói gì. `f` là gì cũng không biết.
    d = json.loads(f)
    t = 0
    for x in d:
        if x["s"] >= 5:  #: Số 5 từ đâu ra? Người đọc phải đoán.
            t += 1
    print("Kết quả:", t)  #: In thẳng ra màn hình nên không test được, cũng không dùng lại được con số.
xu_ly('[{"s": 7}, {"s": 3}]')
DIEM_DAT = 5  #: **Bản sạch.** Số lạ có tên, và chỉ sửa ở một chỗ.
def dem_nguoi_dat(diem: list[float], moc: float = DIEM_DAT) -> int:  #: Phần **lõi**: chỉ tính. Nhận list số, trả về số. Test một dòng là xong.
    return sum(d >= moc for d in diem)  #: `d >= moc` ra `True` hoặc `False`, mà `True` cộng như số 1.
def main(chu_json: str) -> None:  #: Phần **vỏ**: đổi dữ liệu từ ngoài vào, gọi lõi, in ra. Mỏng tới mức gần như không có gì để sai.
    diem = [x["s"] for x in json.loads(chu_json)]
    print(f"{dem_nguoi_dat(diem)}/{len(diem)} người đạt")
main('[{"s": 7}, {"s": 3}]')
assert dem_nguoi_dat([]) == 0 and dem_nguoi_dat([5]) == 1  #: Test được cả hai trường hợp ở mép mà không cần file nào.
:::

## Hàm thuần

Một hàm **thuần** (*pure function*) có hai tính chất: cùng đầu vào thì luôn ra cùng kết quả, và không đổi gì ở bên ngoài. Đọc file, in, gọi mạng, hỏi giờ, lấy số ngẫu nhiên đều làm hàm mất tính thuần.

Không phải hàm nào cũng thuần được, vì chương trình không làm gì ra bên ngoài thì vô dụng. Mục tiêu là dồn phần không thuần vào **ít chỗ nhất**, và để phần khó nằm hết trong hàm thuần.

# 4. Đưa phụ thuộc vào từ ngoài
> Hàm cần gì thì nhận qua tham số, đừng tự đi lấy.

:::lab
## Tự đi lấy
gia = {"trà": 20}

def tinh(mon):
    return gia[mon] * 2

gia = {"trà": 0}
print(tinh("trà"))
? 7 | 40 | Báo lỗi
## Nhận từ ngoài
def tinh(mon, gia):
    return gia[mon] * 2

that = {"trà": 20}
gia_thu = {"trà": 1}
print(tinh("trà", that))
print(tinh("trà", gia_thu))
? 6 | 2 | 0
? 7 | 40 | 0
## Đưa cả hàm vào
def bao_cao(lay_gio):
    h = lay_gio()
    return "sáng" if h < 12 else "chiều"

def gio_gia():
    return 15

print(bao_cao(gio_gia))
? 8 | sáng | 15
:::

Chương trình đầu dùng biến ở ngoài, nên ai đó đổi biến là kết quả đổi theo mà nhìn lời gọi hàm không thấy được.

Chương trình cuối là **dependency injection**, tên nghe to nhưng chỉ có vậy: thay vì tự gọi đồng hồ, hàm nhận "cách lấy giờ" từ ngoài. Khi chạy thật thì đưa đồng hồ thật. Khi test thì đưa giờ giả. Bài Gọi lại có tính toán ở phần HTTP đã nhận hàm `ngu` theo cách này.

# 5. Tự code: tách một hàm làm quá nhiều việc
> Code chạy đúng, nhưng không ai test nổi.

:::code tach-ham
:::

# 6. Trong AI: đổi model mà không sửa code
> Hôm nay dùng model này, tháng sau đổi model khác. Phần còn lại không nên biết.

:::chay doi_model.py
from typing import Protocol  #: `Protocol` để mô tả "thứ gì có method này thì dùng được".

class Model(Protocol):  #: Bản hợp đồng: ai có `tra_loi` nhận chữ, trả chữ thì được coi là `Model`. Không cần kế thừa.
    def tra_loi(self, cau: str) -> str: ...  #: Dấu ba chấm nghĩa là không có thân. Đây chỉ là lời mô tả.

class ModelThat:  #: Bản dùng khi chạy thật.
    def tra_loi(self, cau: str) -> str:
        raise RuntimeError("cần mạng và API key")

class ModelGia:  #: Bản dùng khi test. Cùng method nên thay vào được.
    """Trả lời theo kịch bản, để test không tốn tiền"""
    def __init__(self, kich_ban):
        self.kich_ban = kich_ban  #: Các câu trả lời đã soạn sẵn.
        self.da_hoi = []  #: Ghi lại đã bị hỏi gì, để test kiểm được cả prompt.
    def tra_loi(self, cau: str) -> str:
        self.da_hoi.append(cau)  #: Lưu câu hỏi trước.
        return self.kich_ban[len(self.da_hoi) - 1]  #: Đã hỏi lần thứ mấy thì trả câu thứ mấy. Trừ 1 vì list đếm từ 0.

def phan_loai(thu: str, model: Model) -> str:  #: Hàm nhận model **từ ngoài**. Nó không biết đó là thật hay giả.
    kq = model.tra_loi(f"Thư này là 'rác' hay 'thường'? {thu}").strip().lower()  #: Model hay trả lời thừa dấu cách, viết hoa lung tung, nên dọn ngay.
    return kq if kq in ("rác", "thường") else "không rõ"  #: Chỉ chấp nhận đúng hai đáp án. Còn lại là "không rõ", không để chữ lạ lọt vào chương trình.

m = ModelGia(["Rác", " thường ", "Tôi nghĩ là..."])  #: Ba câu, câu cuối cố tình sai dạng.
for thu in ["Trúng thưởng!", "Họp lúc 9h", "???"]:  #: Cùng một hàm, chạy trong một phần nghìn giây, không tốn tiền.
    print(f"{thu:15} -> {phan_loai(thu, m)}")
:::

Phần khó của app LLM là xử lý những câu trả lời lạ. Với model giả, bạn dựng được mọi câu trả lời lạ và test chúng trong một phần nghìn giây.

# 7. Lỗi hay gặp
> Sạch quá mức cũng là một lỗi.

:::hoi loi-1 tay
File `a.py` import `b.py`, và `b.py` lại import `a.py`. Cách sửa tốt nhất?
- [ ] Đặt dòng import vào bên trong hàm để nó chạy muộn hơn :: Chạy được, nhưng chỉ che đi. Hai file vẫn dính chặt vào nhau.
- [x] Tách phần cả hai cùng cần ra file thứ ba :: Import vòng tròn là dấu hiệu chia file sai. Bài tập cuối sẽ viết công cụ tìm ra nó.
- [ ] Gộp mọi thứ vào một file :: Hết vòng tròn, nhưng có thêm một file 2000 dòng.
:::

:::hoi loi-2 tay
Hai đoạn code giống nhau 3 dòng, nằm ở hai chỗ không liên quan. Nên làm gì?
- [ ] Gộp ngay thành một hàm chung, vì code lặp lại lúc nào cũng xấu :: Nếu hai chỗ đó sau này đổi theo hai hướng khác nhau, hàm chung sẽ đầy if.
- [x] Để yên, tới lần thứ ba thì hãy nghĩ tới việc gộp :: Giống nhau tình cờ không phải là trùng lặp. Gộp sai còn khó sửa hơn chép lại.
- [ ] Tạo một class cha :: Quá nhiều máy móc cho 3 dòng code.
:::

:::hoi loi-3
In ra gì?
```
def them_vat(don):
    don["tien"] = don["tien"] * 110 // 100
    return don
goc = {"tien": 100}
moi = them_vat(goc)
print(goc["tien"])
```
- [ ] 100 :: Hàm sửa ngay trên dict được đưa vào.
- [x] 110 :: Tên `them_vat` và chữ `return` làm người gọi tưởng được bản mới. Hàm trả về giá trị thì đừng sửa đầu vào: `return {**don, "tien": ...}`.
- [ ] Báo lỗi :: Dict sửa được nên không có lỗi, và đó là vấn đề.
:::

# 8. Bài tập
> Xong bài này là hết phần Python. Việc tiếp theo là một project thật.

:::baitap so-la dua-vao-tu-ngoai vong-import
:::

# 9. Kiểm tra
> Nhìn lại một chương trình bạn từng viết và tự chê nó.

:::giaithich giai-thich
Vì sao nên tách phần tính toán ra khỏi phần đọc file và in ra màn hình?
- Phần tính toán chỉ phụ thuộc đầu vào nên test rất dễ và nhanh.
- Đổi chỗ lấy dữ liệu (file, mạng, database) không phải sửa phần tính.
- Dùng lại được phần tính ở chương trình khác.
- Lỗi xảy ra thì biết ngay nằm ở phần nào.
:::

:::hoi kt-1 tay
Ghi chú nào đáng giữ lại?
- [ ] `i += 1  # tăng i lên 1` :: Code đã nói đúng điều đó.
- [x] `sleep(1)  # API chỉ cho 60 lần gọi mỗi phút` :: Nói lý do mà nhìn code không thấy được. Thiếu nó, người sau sẽ xóa dòng này.
- [ ] `# hàm này viết ngày 22/12` :: Git đã ghi lại ngày và người viết.
:::
