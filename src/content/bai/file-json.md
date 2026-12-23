---
title: File và JSON
phase: 1
order: 12
summary: Dữ liệu sống lâu hơn chương trình. Đọc, ghi, encoding, và biến dict thành chữ rồi ngược lại.
pattern: đọc ghi dữ liệu, serialization
needs: [exception, dict-set]
mainTask: luu-doc
videos:
  - id: Uh2ebFW8OYM
    title: "Python Tutorial: File Objects - Reading and Writing to Files"
    range: Dài 24:33, xem cả video
    why: Đi kỹ từng cách đọc file, kể cả đọc từng phần.
    ask: Vì sao không nên dùng read() với file rất lớn?
pcc: Chương 10, files and exceptions | Có phần lưu dữ liệu bằng JSON.
sources:
  - title: Input and Output
    url: https://docs.python.org/3/tutorial/inputoutput.html
    note: with tự đóng file kể cả khi có lỗi, encoding utf-8, json.dump và json.load
    checked: "2026-12-22"
---

# 1. Ghi hai lần vào một file
> Lần ghi thứ hai làm gì với nội dung cũ?

:::hoi doan-1
In ra gì?
```
with open("so.txt", "w") as f:
    f.write("một")
with open("so.txt", "w") as f:
    f.write("hai")
print(open("so.txt").read())
```
- [ ] mộthai :: Đó là chế độ `"a"` (append). Chế độ `"w"` xóa sạch file cũ ngay lúc mở.
- [x] hai :: Mở bằng `"w"` là xóa hết rồi ghi từ đầu. Nhiều người mất dữ liệu vì điều này.
- [ ] một :: Lần ghi sau đè lên lần trước, không bị bỏ qua.
:::

:::hoi nhac-1
Nhắc bài exception. In ra gì?
```
try:
    open("khong_co.txt")
except FileNotFoundError:
    print("tạo mới")
else:
    print("đọc")
```
- [x] tạo mới :: Mở để đọc một file không có thì báo FileNotFoundError.
- [ ] đọc :: `else` chỉ chạy khi không có lỗi.
- [ ] Báo lỗi :: Lỗi đã được `except` bắt đúng loại.
:::

# 2. Quyển sổ và bàn làm việc
> Bộ nhớ là mặt bàn, file là quyển sổ trong ngăn kéo.

Mọi list và dict nằm trên mặt bàn. Tắt chương trình là dọn sạch bàn. Muốn giữ lại thì phải chép vào sổ, tức là ghi ra file.

Mở sổ ra thì phải nhớ cất vào. Nếu quên, phần vừa viết có thể chưa kịp vào sổ thật. `with open(...) as f:` tự cất sổ giúp bạn khi ra khỏi khối lệnh, **kể cả khi có lỗi** ở giữa.

# 3. Vì sao cần JSON
> File chỉ chứa chữ. Dict không phải là chữ.

Bạn có `{"ten": "An", "diem": [8, 9]}` và muốn cất đi. Phải có một cách viết nó thành chữ mà sau này đọc lại ra đúng như cũ, và chương trình viết bằng ngôn ngữ khác cũng đọc được. **JSON** là cách viết đó.

| Python | JSON |
|---|---|
| dict, list | object, array |
| `True`, `None` | `true`, `null` |
| `"An"` | `"An"`, luôn dùng nháy kép |
| tuple | Thành array, đọc lại ra **list** |
| key là số | Thành **chữ** |

Hai dòng cuối là chỗ mất thông tin. Ghi ra rồi đọc lại không phải lúc nào cũng y nguyên.

- `json.dumps(x)` ra string, `json.loads(s)` đọc từ string. Chữ s là string.
- `json.dump(x, f)` ghi vào file, `json.load(f)` đọc từ file.

## Chữ và byte

Ổ cứng chỉ lưu được **byte**, tức là các số từ 0 tới 255. Chữ `ệ` không phải là một số. **Encoding** là bảng quy ước đổi giữa ký tự và byte. **UTF-8** là bảng gần như cả thế giới dùng: chữ cái tiếng Anh tốn 1 byte, chữ có dấu tiếng Việt tốn 2 hoặc 3 byte.

Ghi bằng bảng này mà đọc bằng bảng khác thì ra chữ lạ như `Há»‡`. File không hỏng, chỉ là đọc nhầm bảng.

## Các chế độ mở file

| Viết | Nghĩa |
|---|---|
| `open(ten)` hoặc `"r"` | Đọc. File không có thì báo lỗi |
| `"w"` | Ghi mới. **Xóa sạch** nội dung cũ ngay khi mở |
| `"a"` | Ghi nối vào cuối |
| `"rb"`, `"wb"` | Đọc, ghi byte, dùng cho ảnh và file model |

:::chay doc_ghi.py
with open("ghi_chu.txt", "w", encoding="utf-8") as f:  #: Mở để ghi. `f` là tên của file đang mở. Ra khỏi phần thụt vào thì file tự đóng.
    f.write("Học Python\n")  #: `\n` là ký tự xuống dòng. `write` không tự xuống dòng như `print`.
    f.write("Học toán\n")
with open("ghi_chu.txt", "a", encoding="utf-8") as f:  #: Mở để viết **nối**. Đổi thành `"w"` là mất hai dòng trên.
    f.write("Học ML\n")
with open("ghi_chu.txt", encoding="utf-8") as f:  #: Không ghi chế độ thì là đọc.
    for dong in f:  #: Lấy từng dòng một, không nạp cả file.
        print(repr(dong), "->", dong.strip())  #: `repr` cho thấy cả ký tự ẩn. Mỗi dòng đọc lên vẫn dính `\n` ở đuôi, nên thường phải `.strip()`.
:::

# 4. Đọc JSON ra object
> Chữ thành cả một cây object trong bộ nhớ.

:::lab
## Từ chữ ra object
import json
chu = '{"ten": "An", "diem": [8, 9]}'
d = json.loads(chu)
d["diem"].append(10)
print(len(d["diem"]))
? 5 | 2 | 1
## Đi rồi về
import json
goc = {"diem": (7, 8), 1: "một"}
chu = json.dumps(goc)
ve = json.loads(chu)
print(ve == goc)
? 5 | True | Báo lỗi
## Đọc từng dòng
with open("ds.txt", "w", encoding="utf-8") as f:
    f.write("An 8\nBình 6\n")

diem = {}
with open("ds.txt", encoding="utf-8") as f:
    for dong in f:
        ten, d = dong.split()
        diem[ten] = int(d)
print(diem)
? 9 | {'An': '8', 'Bình': '6'} | {'An 8': 'Bình 6'}
:::

Lặp thẳng `for dong in f` chỉ giữ một dòng trong bộ nhớ mỗi lúc, nên đọc được file nặng hơn cả RAM. `f.read()` thì nuốt cả file.

Luôn ghi rõ `encoding="utf-8"` khi có tiếng Việt. Trên Windows, các bản Python trước 3.15 có thể tự chọn encoding khác và chữ sẽ bị vỡ.

# 5. Tự code: lưu và mở lại
> Web này cũng lưu tiến độ của bạn đúng theo cách này.

:::code luu-doc
:::

# 6. Trong AI: dữ liệu train nằm trong file JSONL
> Mỗi dòng là một JSON riêng. Hàng triệu dòng vẫn đọc được.

:::chay jsonl.py
import json  #: Hộp dụng cụ đổi giữa object Python và chữ JSON.

mau = [  #: List các dict. Mỗi dict là một mẫu dữ liệu.
    {"hoi": "Thủ đô của Việt Nam?", "dap": "Hà Nội"},
    {"hoi": "2 + 2 bằng mấy?", "dap": "4"},
]
with open("train.jsonl", "w", encoding="utf-8") as f:  #: Mở file để ghi, ghi rõ UTF-8 vì có tiếng Việt.
    for m in mau:  #: Mỗi mẫu thành một dòng.
        f.write(json.dumps(m, ensure_ascii=False) + "\n")  #: `dumps` đổi dict thành một chuỗi nằm gọn trên một dòng. Cộng `"\n"` để mẫu sau xuống dòng mới. `ensure_ascii=False` giữ nguyên chữ có dấu.

with open("train.jsonl", encoding="utf-8") as f:  #: Mở lại để đọc.
    for so, dong in enumerate(f, start=1):  #: `enumerate(f, start=1)` đếm dòng từ 1, giống số dòng trong trình soạn thảo.
        m = json.loads(dong)  #: `loads` đổi chuỗi trở lại thành dict. Hỏng ở dòng nào thì biết ngay số dòng đó.
        print(so, m["hoi"], "->", m["dap"])  #: Lấy ra từng phần bằng key.

print(json.dumps("Hà Nội"))  #: Mặc định JSON đổi chữ có dấu thành mã `\u1ed9`. Vẫn đúng, nhưng người đọc không nổi và tốn chỗ.
:::

Vì sao không gộp thành một list JSON lớn? Vì muốn đọc nó thì phải nạp hết vào bộ nhớ, và hỏng một chỗ là hỏng cả file. Với JSONL, dòng nào hỏng thì bỏ dòng đó.

# 7. Lỗi hay gặp
> Lỗi thứ hai rất hay gặp khi lưu cache.

:::hoi loi-1
In ra gì?
```
f = open("a.txt", "w")
f.write("xin chào")
f.close()
with open("a.txt") as f:
    f.read()
    print(len(f.read()))
```
- [ ] 8 :: Lần `read()` đầu đã đọc tới cuối file rồi.
- [x] 0 :: File nhớ chỗ đang đọc, giống con trỏ. Đọc hết rồi thì lần sau không còn gì. Hãy giữ kết quả lần đầu vào một tên.
- [ ] Báo lỗi :: Đọc khi đã ở cuối file chỉ trả về string rỗng.
:::

:::hoi loi-2
In ra gì?
```
import json
d = {1: "a"}
ve = json.loads(json.dumps(d))
print(ve.get(1))
```
- [ ] a :: Key số 1 đã thành chữ `"1"` khi ghi ra JSON.
- [x] None :: `ve` là `{"1": "a"}`. JSON chỉ cho key là chữ. Đọc lại thì phải tự đổi key về số.
- [ ] Báo KeyError :: `.get` trả về None chứ không báo lỗi, nên bug này rất im lặng.
:::

:::hoi loi-3
In ra gì?
```
import json
json.loads("{'a': 1}")
print("xong")
```
- [ ] xong :: JSON bắt buộc nháy kép. Đây là cách viết của Python, không phải JSON.
- [x] Báo JSONDecodeError :: Hay gặp khi lấy `str(dict)` để lưu thay vì `json.dumps(dict)`. LLM cũng hay trả về kiểu này.
- [ ] {'a': 1} :: `loads` không đoán giúp, sai dạng là dừng.
:::

# 8. Bài tập
> Bài khó là việc thật khi chuẩn bị dữ liệu.

:::baitap dem-dong gop-cau-hinh doc-jsonl
:::

# 9. Kiểm tra
> Một câu cũng được, miễn là đúng ý.

:::giaithich giai-thich
Vì sao nên dùng `with open(...)` thay vì tự gọi `f.close()`?
- `with` tự đóng file khi ra khỏi khối lệnh.
- Nó đóng cả khi có lỗi hoặc return ở giữa.
- Dữ liệu đang ghi có thể còn nằm trong bộ đệm, đóng file mới chắc chắn xuống đĩa.
- Tự gọi `close()` thì dễ quên, hoặc bị lỗi nhảy qua mất.
:::

:::hoi kt-1 tay
File log 50 GB, máy có 8 GB RAM. Đếm số dòng có chữ "ERROR" bằng cách nào?
- [ ] `f.read().count("ERROR")` :: Phải nạp cả 50 GB vào RAM.
- [ ] `f.readlines()` rồi lọc :: Cũng nạp hết, chỉ là cắt sẵn thành list.
- [x] `for dong in f:` rồi đếm :: Mỗi lúc chỉ giữ một dòng, nên file to bao nhiêu cũng được.
:::
