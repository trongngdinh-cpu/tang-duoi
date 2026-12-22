---
title: HTTP và REST API
phase: 1
order: 21
summary: Request và response thật ra là chữ. Đọc status code, phân trang, và gọi lại cho đúng cách.
pattern: client và server, phân trang, backoff
needs: [file-json]
mainTask: doc-phan-hoi
videos:
  - id: "tb8gHvYlCFs"
    title: "Python Requests Tutorial: Request Web Pages, Download Images, POST Data, Read JSON, and More"
    range: "Xem cả video"
    why: "Phần trang web này không chạy được: gọi mạng thật bằng requests."
    ask: "timeout dùng để làm gì?"
pcc: Chương 17, working with APIs | Dùng thư viện requests với API của GitHub.
sources:
  - title: HTTP response status codes, MDN
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status
    note: Năm nhóm status code, ý nghĩa của 401, 403, 404, 429 và 503
    checked: "2026-12-22"
---

# 1. Máy chủ trả lời 200 nghĩa là gì
> Bạn đã thấy số 404 hàng trăm lần rồi.

:::hoi doan-1 tay
Bạn gọi API đăng nhập với mật khẩu sai. Status code nào hợp lý nhất?
- [ ] 200 :: 200 là "làm xong như bạn yêu cầu". Báo 200 kèm chữ "sai mật khẩu" làm cho chương trình gọi tưởng là ổn.
- [x] 401 :: Nhóm 4xx là lỗi ở phía người gọi. 401 nghĩa là "tôi chưa biết bạn là ai".
- [ ] 500 :: Nhóm 5xx là lỗi ở phía máy chủ. Ở đây máy chủ vẫn hoạt động tốt.
:::

:::hoi nhac-1
Nhắc bài type hints. In ra gì?
```
def f(x: int | None) -> str:
    return "trống" if x is None else str(x)
print(f(0))
```
- [x] 0 :: Số 0 không phải None, nên đi vào nhánh `str(x)`.
- [ ] trống :: Sẽ ra vậy nếu viết `if not x`. So bằng `is None` thì phân biệt được 0 với không có.
- [ ] None :: `str(0)` là chữ "0".
:::

# 2. Gửi thư và nhận thư trả lời
> Mỗi lần gọi là một lá thư đi và một lá thư về. Máy chủ không nhớ bạn là ai.

Bạn viết thư gửi thư viện: "Cho tôi **xem** cuốn số 42". Thư viện gửi lại: "**200, đây**" kèm nội dung sách, hoặc "**404, không có**".

Lá thư gửi đi (request) có:

- **Method**: muốn làm gì. `GET` là xem, `POST` là tạo mới, `PUT` hoặc `PATCH` là sửa, `DELETE` là xóa.
- **URL**: với thứ gì. `/books/42`
- **Headers**: ghi chú ngoài phong bì, ví dụ chìa khóa API.
- **Body**: ruột thư, thường là JSON. `GET` thì không có.

Lá thư về (response) có **status code**, headers và body.

Thư viện không nhớ bạn. Mỗi lá thư phải tự mang đủ thông tin. Vì vậy khi chat với LLM qua API, bạn phải gửi lại **cả cuộc trò chuyện** mỗi lần.

# 3. Vì sao ai cũng dùng cách này
> Điện thoại, web, chương trình Python đều hiểu HTTP.

**REST** là một bộ thói quen: URL chỉ **danh từ** (`/books`, `/books/42`), còn method là **động từ**. Biết quy tắc đó thì đoán được API của người lạ.

| Status | Nghĩa | Nên làm gì |
|---|---|---|
| 200, 201 | Xong, đã tạo | Đọc body |
| 400 | Bạn gửi sai dạng | Sửa code, đừng gọi lại |
| 401, 403 | Chưa biết bạn là ai, không có quyền | Kiểm tra key |
| 404 | Không có thứ đó | Kiểm tra URL |
| 429 | Gọi quá nhanh | Chờ rồi gọi lại |
| 500, 503 | Máy chủ đang có chuyện | Chờ rồi gọi lại |

Cột bên phải là phần quan trọng: có lỗi nên gọi lại, có lỗi gọi lại bao nhiêu cũng vô ích.

# 4. Bên trong một response
> Trên dây mạng, nó chỉ là chữ. Đây là việc thư viện requests làm giúp bạn.

:::lab
## Tách response
import json
chu = 'HTTP/1.1 200 OK\nContent-Type: application/json\n\n{"id": 42}'
dau, than = chu.split("\n\n")
dong = dau.split("\n")
ma = int(dong[0].split()[1])
data = json.loads(than)
print(ma, data["id"])
? 7 | 200 OK | 1.1 42
## Ghép request
def ghep(method, duong, than):
    dong = [f"{method} {duong} HTTP/1.1"]
    dong.append(f"Content-Length: {len(than)}")
    return "\n".join(dong) + "\n\n" + than

thu = ghep("POST", "/books", "{}")
print(thu.split("\n")[0])
? 7 | POST | Content-Length: 2
:::

Trên máy bạn, dùng thư viện `requests`:

```
import requests

r = requests.get(
    "https://api.github.com/users/octocat",
    timeout=10,
)
r.raise_for_status()        # 4xx, 5xx thì báo lỗi
print(r.json()["name"])
```

Luôn đặt `timeout`. Không đặt thì chương trình có thể đứng chờ mãi mãi.

# 5. Tự code: xử lý response
> Trang này không cho Python gọi mạng, nên bạn nhận sẵn status và body.

:::code doc-phan-hoi
:::

# 6. Trong AI: gọi LLM cũng chỉ là một POST
> Bên dưới mọi SDK là một lần gửi JSON đi và nhận JSON về.

:::chay goi_llm.py
import json

lich_su = []

def model_gia(request_body):
    """Giả làm máy chủ. Nó chỉ biết những gì có trong body."""
    tin = json.loads(request_body)["messages"]
    dau = tin[0]["content"]
    return json.dumps({"content": f"Tôi thấy {len(tin)} tin nhắn, tin đầu là '{dau}'"}, ensure_ascii=False)

for cau in ["Tôi tên Trọng", "Tôi tên gì?"]:
    lich_su.append({"role": "user", "content": cau})
    body = json.dumps({"model": "ten-model", "messages": lich_su}, ensure_ascii=False)
    tra_loi = json.loads(model_gia(body))["content"]
    lich_su.append({"role": "assistant", "content": tra_loi})
    print(f"gửi {len(body)} ký tự -> {tra_loi}")
:::

Request sau dài hơn request trước, vì phải gửi lại từ đầu. Đó là lý do cuộc trò chuyện càng dài thì càng tốn tiền. Phase 8 sẽ dùng API thật.

# 7. Lỗi hay gặp
> Lỗi cuối cùng có thể làm bạn mất tiền thật.

:::hoi loi-1 tay
Bạn gọi `requests.get(url).json()["name"]` và gặp `KeyError: 'name'`. Bạn nên xem gì trước?
- [ ] Gọi lại vài lần cho chắc :: Chưa biết lỗi gì mà gọi lại là đoán mò.
- [x] In `r.status_code` và `r.text` :: Rất có thể máy chủ trả về 404 hoặc 401, và body là thông báo lỗi chứ không phải dữ liệu bạn cần. Dùng `raise_for_status()` thì đã thấy ngay.
- [ ] Cài lại thư viện requests :: Thư viện vẫn chạy đúng.
:::

:::hoi loi-2
Ghép URL bằng tay. In ra gì?
```
from urllib.parse import urlencode
tim = "C++ & AI"
print("?q=" + tim == "?" + urlencode({"q": tim}))
```
- [ ] True :: Dấu `&` trong URL có nghĩa là "sang tham số khác", và `+` nghĩa là dấu cách. Phải mã hóa chúng.
- [x] False :: `urlencode` cho ra `q=C%2B%2B+%26+AI`. Ghép tay thì máy chủ nhận được `q` là "C   " và một tham số lạ.
- [ ] Báo lỗi :: Hai string khác nhau thì so sánh ra False.
:::

:::hoi loi-3 tay
Bạn dán API key thẳng vào code rồi đẩy lên repo public. Chuyện gì xảy ra?
- [ ] Không sao, chẳng ai để ý :: Có bot quét GitHub liên tục để tìm key.
- [ ] Chỉ cần xóa dòng đó ở commit sau :: Key vẫn nằm trong lịch sử Git, ai cũng xem lại được.
- [x] Phải coi như key đã lộ: hủy ngay và tạo key mới :: Lần sau để key trong biến môi trường, đọc bằng `os.environ["TEN_KEY"]`, và cho file `.env` vào `.gitignore`.
:::

# 8. Bài tập
> Ba việc mọi chương trình gọi API đều phải làm.

:::baitap ghep-url lay-het-trang goi-lai
:::

# 9. Kiểm tra
> Nói như đang chỉ cho bạn cùng nhóm.

:::giaithich giai-thich
Khi API trả về lỗi, lúc nào nên tự động gọi lại, lúc nào không? Vì sao?
- 429 và 5xx là lỗi tạm thời, chờ một chút có thể hết.
- 400, 401, 403, 404 là do yêu cầu sai, gọi lại y hệt thì vẫn sai.
- Mỗi lần gọi lại phải chờ lâu hơn lần trước để không làm máy chủ quá tải thêm.
- Gọi lại một POST có thể tạo ra hai lần, ví dụ trừ tiền hai lần, nên phải cẩn thận.
:::

:::hoi kt-1 tay
`GET /books/42` và `DELETE /books/42` khác nhau ở đâu?
- [ ] Ở URL :: URL giống hệt nhau, cùng chỉ một cuốn sách.
- [x] Ở method, tức là việc muốn làm với cùng một thứ :: URL là danh từ, method là động từ.
- [ ] Ở status code trả về :: Cả hai đều có thể trả về 200 hoặc 404.
:::
