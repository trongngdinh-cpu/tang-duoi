---
title: Type hints
phase: 1
order: 19
summary: Ghi kiểu để người đọc và công cụ hiểu code. Python không kiểm tra giúp bạn lúc chạy.
pattern: hợp đồng giữa các hàm
needs: [ke-thua]
mainTask: ghi-kieu
videos:
  - id: "QORvB-_mbZ0"
    title: "Python Typing - Type Hints & Annotations"
    channel: Tech With Tim
    range: "Xem cả video. Video làm từ vài năm trước nên còn dùng Optional và List, cách viết mới là int | None và list[int]"
    why: "Cho thấy công cụ kiểm tra kiểu báo lỗi ra sao."
    ask: "Khi nào thì ghi kiểu giúp bạn nhiều nhất?"
sources:
  - title: Tài liệu module typing
    url: https://docs.python.org/3/library/typing.html
    note: Python không ép kiểu lúc chạy, công cụ bên ngoài mới dùng tới. Any, Callable, Protocol
    checked: "2026-12-22"
---

# 1. Ghi int mà đưa chữ vào
> C++ sẽ không cho biên dịch. Python thì sao?

:::hoi doan-1
In ra gì?
```
def gap_doi(x: int) -> int:
    return x * 2
print(gap_doi("ha"))
```
- [ ] Báo lỗi sai kiểu :: Python không kiểm tra type hint lúc chạy. Nó chỉ cất lại để công cụ khác đọc.
- [x] haha :: Hint chỉ là ghi chú. `"ha" * 2` là phép tính hợp lệ nên cứ thế chạy.
- [ ] 0 :: Python không tự đổi kiểu theo hint.
:::

:::hoi nhac-1
Nhắc bài context manager. In ra gì?
```
from contextlib import contextmanager
@contextmanager
def k():
    print("a")
    yield "b"
    print("c")
with k() as x:
    print(x)
```
- [x] a b c :: Trước `yield` là phần vào, giá trị `yield` ra thành `x`, sau `yield` là phần ra.
- [ ] a c b :: Thân khối `with` chạy ở đúng chỗ `yield`, trước dòng in c.
- [ ] b a c :: Phần trước `yield` chạy đầu tiên.
:::

# 2. Nhãn trên hộp cơm
> Nhãn ghi "cơm gà". Không ai cấm bỏ bún vào, nhưng người mở hộp sẽ khó chịu.

`x: int` là nhãn dán ngoài hộp. Nó giúp ba người:

- **Người đọc** biết hàm cần gì mà không phải đọc ruột hàm.
- **VS Code** gợi ý đúng method và gạch đỏ chỗ sai.
- **Công cụ kiểm tra** như mypy hoặc pyright đọc cả project và báo chỗ không khớp, trước khi chạy.

Python lúc chạy thì bỏ qua nhãn đó.

# 3. Vì sao Python không ép kiểu luôn
> Tự do lúc viết thử, chặt chẽ khi project lớn lên.

Viết một file 30 dòng để thử thì ghi kiểu là thừa. Project 50 file có 4 người làm thì không ghi kiểu là tự làm khó mình.

Python cho bạn **chọn dần**: thêm hint vào hàm nào thì hàm đó được kiểm tra. Bắt đầu từ những hàm người khác sẽ gọi.

| Viết | Nghĩa |
|---|---|
| `x: int = 0` | Biến kiểu int |
| `def f(a: str, b: float = 1.0) -> bool:` | Tham số và kết quả |
| `list[str]`, `dict[str, int]` | List chữ, dict từ chữ tới số |
| `tuple[int, str]` | Tuple đúng 2 phần tử |
| `int \| None` | Số nguyên hoặc None |
| `Callable[[int], str]` | Hàm nhận int, trả về str |

# 4. Hint nằm ở đâu
> Nó là dữ liệu bình thường, bạn đọc ra được.

:::lab
## Đọc lại hint
def f(ten: str, tuoi: int = 18) -> bool:
    return tuoi >= 18

h = f.__annotations__
print(len(h))
? 5 | 2 | 1
## None phải được xử lý
def tim(ds: list[str], x: str) -> int | None:
    for i, s in enumerate(ds):
        if s == x:
            return i
    return None

vt = tim(["a"], "z")
print(vt)
? 8 | 0 | -1
:::

`int | None` là hint có giá trị nhất. Nó nhắc người gọi: "có thể không có kết quả, hãy kiểm tra". Quên kiểm tra thì công cụ gạch đỏ ngay, thay vì chương trình chết vào lúc nửa đêm.

Thử trên máy bạn, trong môi trường ảo của project:

```
python -m pip install mypy
python -m mypy ten_file.py
```

# 5. Tự code: ghi kiểu cho hàm có sẵn
> Đọc hiểu hàm trước, rồi mới ghi kiểu.

:::code ghi-kieu
:::

# 6. Trong AI: từ hint ra mô tả công cụ cho LLM
> Muốn LLM gọi được hàm của bạn, phải mô tả tham số cho nó. Hint có sẵn thông tin đó.

:::chay mo_ta_cong_cu.py
import json

TEN_KIEU = {str: "string", int: "integer", float: "number", bool: "boolean"}

def mo_ta(f):
    kieu = {k: v for k, v in f.__annotations__.items() if k != "return"}
    return {
        "name": f.__name__,
        "description": f.__doc__,
        "parameters": {k: {"type": TEN_KIEU[v]} for k, v in kieu.items()},
    }

def thoi_tiet(thanh_pho: str, so_ngay: int) -> str:
    """Xem dự báo thời tiết"""
    return f"{thanh_pho}: nắng {so_ngay} ngày"

print(json.dumps(mo_ta(thoi_tiet), indent=2, ensure_ascii=False))
:::

Pydantic và FastAPI làm đúng việc này ở quy mô lớn: đọc hint của bạn, rồi **thật sự kiểm tra** dữ liệu lúc chạy. Phase 8 sẽ dùng nó để ép LLM trả lời đúng dạng.

# 7. Lỗi hay gặp
> Nhãn sai còn tệ hơn không có nhãn.

:::hoi loi-1 tay
Hàm này trả về `None` khi không tìm thấy. Hint nào đúng?
```
def tim(ten): ...
```
- [ ] `-> str` :: Người gọi tin là luôn có string, gọi `.upper()` rồi chết với lỗi NoneType.
- [x] `-> str | None` :: Nói thật cho người gọi biết. Công cụ sẽ nhắc họ kiểm tra None.
- [ ] `-> Any` :: `Any` nghĩa là "đừng kiểm tra gì cả", coi như không ghi.
:::

:::hoi loi-2
In ra gì?
```
x: int
print(x)
```
- [ ] 0 :: C++ có thể cho ra số rác hoặc 0. Python thì chưa tạo tên `x`.
- [ ] None :: Ghi kiểu không phải là gán giá trị.
- [x] Báo NameError :: Dòng đầu chỉ ghi kiểu, không tạo biến. Phải gán: `x: int = 0`.
:::

:::hoi loi-3 tay
Hàm chỉ đi qua dữ liệu một lượt để cộng. Kiểu tham số nào rộng rãi nhất mà vẫn đúng?
- [ ] `list[int]` :: Tuple, set và generator đều cộng được, nhưng hint này từ chối chúng.
- [x] `Iterable[int]` :: Lặp được là đủ. Quy tắc hay: nhận vào thì rộng, trả ra thì cụ thể.
- [ ] `Any` :: Rộng quá mức, đưa số 5 vào cũng không ai cảnh báo.
:::

# 8. Bài tập
> Bài khó là tự làm phần kiểm tra mà Python bỏ qua.

:::baitap kieu-dict xu-ly-none kiem-kieu
:::

# 9. Kiểm tra
> Nói cho người quen C++ hiểu.

:::giaithich giai-thich
Type hint của Python khác khai báo kiểu của C++ ở đâu, và vẫn có ích ở chỗ nào?
- Python không kiểm tra hint lúc chạy, C++ thì trình biên dịch bắt buộc.
- Công cụ như mypy đọc hint và báo lỗi trước khi chạy.
- VS Code nhờ hint mà gợi ý đúng.
- Người đọc biết hàm cần gì và trả về gì, nhất là khi có thể trả về None.
:::

:::hoi kt-1 tay
`Callable[[str, int], bool]` mô tả thứ gì?
- [ ] Một list có chữ, số và bool :: `Callable` nói về thứ gọi được, tức là hàm.
- [x] Một hàm nhận một chữ và một số, trả về True hoặc False :: Phần trong ngoặc vuông là các tham số, phần sau là kết quả.
- [ ] Một hàm trả về list chữ và số :: Kết quả là phần đứng cuối cùng, `bool`.
:::
