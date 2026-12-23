---
title: Module, package và môi trường ảo
phase: 1
order: 14
summary: import thật ra làm gì, vì sao mỗi project cần một môi trường riêng, và pip chọn phiên bản thế nào.
pattern: đồ thị phụ thuộc
needs: [ham-scope]
mainTask: doc-yeu-cau
videos:
  - id: CqvZ3vGoGs0
    title: "Python Tutorial for Beginners 9: Import Modules and Exploring The Standard Library"
    range: Dài 21:57, xem cả video
    why: Cho thấy Python tìm module ở đâu.
    ask: sys.path là gì?
  - id: N5vscPTWKOk
    title: "Python Tutorial: virtualenv and why you should use virtual environments"
    range: Dài 9:46. Video dùng virtualenv, còn bài này dùng venv có sẵn trong Python
    why: Phần giải thích vì sao cần môi trường riêng vẫn đúng.
    ask: Hai project cần hai phiên bản khác nhau của một thư viện thì sao?
pcc: Chương 8, phần storing your functions in modules | Các kiểu import.
sources:
  - title: Modules
    url: https://docs.python.org/3/tutorial/modules.html
    note: Mỗi module chỉ được import một lần, thứ tự tìm module, __name__ và __init__.py
    checked: "2026-12-22"
  - title: Virtual Environments and Packages
    url: https://docs.python.org/3/tutorial/venv.html
    note: Lệnh tạo và bật môi trường ảo trên Windows và macOS, pip freeze
    checked: "2026-12-22"
---

# 1. import hai lần
> File `chao.py` chỉ có một dòng print. Đoạn dưới tạo file đó rồi import.

:::hoi doan-1
In ra gì?
```
open("chao.py", "w").write('print("xin chào")')
import chao
import chao
print("xong")
```
- [ ] xin chào, xin chào, xong :: Lần import thứ hai không chạy lại file.
- [x] xin chào, xong :: import lần đầu **chạy cả file** từ trên xuống rồi cất kết quả lại. Các lần sau chỉ lấy ra dùng.
- [ ] xong :: import có chạy code trong file, không chỉ đọc tên hàm.
:::

:::hoi nhac-1
Nhắc bài File và JSON. In ra gì?
```
import json
print(json.loads("[1, 2]") == (1, 2))
```
- [ ] True :: JSON array luôn đọc ra list. List và tuple không bao giờ bằng nhau.
- [x] False :: Ra list `[1, 2]`, khác kiểu với tuple.
- [ ] Báo lỗi :: So sánh list với tuple là hợp lệ, chỉ là luôn False.
:::

# 2. Ngăn bếp và nhà hàng xóm
> Module là một file. Package là một thư mục. Môi trường ảo là một căn bếp riêng.

- **Module**: một file `.py`. `import toan` là lấy hộp dụng cụ tên `toan` ra bàn.
- **Package**: một thư mục chứa nhiều module.
- **pip**: người đi chợ, tải package của người khác từ PyPI về.
- **Môi trường ảo** (venv): một căn bếp riêng cho từng project.

Nếu mọi project dùng chung một bếp, project A mua muối loại mới thì món của project B đổi vị. Mỗi project một bếp thì không ai ảnh hưởng ai.

# 3. Vì sao không dùng chung một chỗ
> Lỗi "máy tôi chạy được mà" thường từ đây ra.

Project cũ cần `numpy` bản 1. Project mới cần bản 2. Trong một môi trường chỉ cài được một bản. Nâng cấp cho project này là làm hỏng project kia.

Với venv, mỗi project có thư mục `.venv` chứa thư viện của riêng nó. File `requirements.txt` ghi lại đúng phiên bản nào, để máy khác dựng lại y hệt.

Gõ trong terminal của VS Code, trên Windows:

```
python -m venv .venv
.venv\Scripts\activate
python -m pip install requests
python -m pip freeze > requirements.txt
```

Trên macOS thì dòng thứ hai là `source .venv/bin/activate`. Máy khác dựng lại bằng `python -m pip install -r requirements.txt`.

Thư mục `.venv` không đưa lên Git. File `requirements.txt` thì có.

## `import` đọc như thế nào

:::chay cac_kieu_import.py
import math  #: Lấy cả hộp `math`. Muốn dùng thứ bên trong thì phải nói rõ hộp nào: `math.sqrt`.
print(math.sqrt(16))
from math import pi  #: Lấy riêng `pi` ra khỏi hộp. Giờ gọi thẳng `pi`, nhưng không có tên `math` nào mới.
print(round(pi, 3))
import statistics as tk  #: Lấy cả hộp, đặt cho nó tên ngắn hơn. Trong AI bạn sẽ thấy mãi `import numpy as np` và `import pandas as pd`.
print(tk.mean([1, 2, 6]))
print(math.__name__, type(math))  #: Module cũng là một object, có thuộc tính riêng.
:::

Đừng viết `from math import *`. Nó đổ mọi thứ trong hộp ra bàn, và lặng lẽ đè lên những tên bạn đang dùng.

## Bốn thứ hay bị lẫn

| Từ | Là gì | Ví dụ |
|---|---|---|
| **Thư viện chuẩn** | Module đi kèm Python, không cần cài | `json`, `math`, `random` |
| **Package bên ngoài** | Người khác viết, để trên PyPI | `numpy`, `requests` |
| **pip** | Chương trình tải package từ PyPI về | `python -m pip install numpy` |
| **venv** | Thư mục chứa một Python riêng và các package riêng | `.venv` |

"Kích hoạt" (*activate*) môi trường ảo nghe to tát nhưng chỉ làm một việc: đổi biến `PATH` của terminal, để khi bạn gõ `python` thì máy tìm thấy bản nằm trong `.venv` trước. Mở terminal mới là phải kích hoạt lại.

**Lỗi hay gặp nhất:** đã `pip install` mà vẫn `ModuleNotFoundError`. Gần như luôn là vì cài vào Python này nhưng chạy bằng Python khác. Viết `python -m pip install ...` thay cho `pip install ...` thì chắc chắn cài đúng vào bản `python` đang dùng.

# 4. import để lại gì
> Module cũng là một object, có tên bên trong.

:::lab
## Hai cách lấy tên
import math
from math import sqrt
a = math.sqrt(16)
b = sqrt(16)
print(a == b)
? 5 | False | Báo lỗi
## Module nhớ trạng thái
import random
random.seed(7)
a = random.random()
random.seed(7)
b = random.random()
print(a == b)
? 6 | False | Báo lỗi
:::

Khi gặp `import toan`, Python làm lần lượt:

1. Đã import rồi thì lấy ra dùng luôn. Chúng được cất trong dict `sys.modules`.
2. Chưa có thì tìm: module có sẵn trong Python trước, rồi tới các thư mục trong `sys.path`. Thư mục chứa file bạn đang chạy đứng đầu danh sách đó.
3. Tìm thấy thì chạy file từ trên xuống, rồi cất kết quả.

Vì bước 3 **chạy** file, code chạy thử phải đặt trong:

```
if __name__ == "__main__":
    main()
```

Chạy thẳng file thì `__name__` là `"__main__"`. Bị import thì nó là tên module, nên phần này không chạy.

# 5. Tự code: đọc requirements.txt
> Viết lại phần đầu tiên mà pip phải làm.

:::code doc-yeu-cau
:::

# 6. Trong AI: phiên bản làm kết quả khác đi
> Cùng code, khác phiên bản thư viện, có thể ra số khác.

:::chay ghi_lai_moi_truong.py
import json  #: Bốn module, đều có sẵn trong Python.
import platform
import random
import sys

def dau_van_tay(seed):  #: `seed` là con số khởi đầu cho bộ sinh số ngẫu nhiên.
    """Những thứ phải ghi lại cùng mỗi lần thí nghiệm"""
    random.seed(seed)  #: Số "ngẫu nhiên" của máy thật ra tính theo công thức từ số khởi đầu này. Cùng seed thì ra **cùng** dãy số, nhờ vậy thí nghiệm lặp lại được.
    return {  #: Trả về một dict ghi đủ thứ cần biết để chạy lại.
        "python": platform.python_version(),  #: Phiên bản Python đang chạy.
        "seed": seed,
        "so_dau_tien": [round(random.random(), 4) for _ in range(3)],  #: Ba số ngẫu nhiên đầu tiên. Tên `_` là vì ta không dùng tới số thứ tự.
    }

print(json.dumps(dau_van_tay(42), indent=2))  #: `indent=2` xuống dòng và thụt vào cho dễ đọc.
print("cùng seed, cùng số:", dau_van_tay(42) == dau_van_tay(42))  #: Gọi hai lần, mỗi lần đặt lại seed, nên hai kết quả giống hệt.
print("module đã nạp:", len(sys.modules))  #: `sys.modules` là dict chứa mọi module đã nạp. Import lần hai chỉ là tra dict này.
:::

Bài báo hay notebook nào không ghi phiên bản thư viện và seed thì rất khó chạy lại cho đúng. Tập thói quen này từ bây giờ.

# 7. Lỗi hay gặp
> Cái đầu tiên ai cũng gặp đúng một lần.

:::hoi loi-1 tay
Bạn đặt tên file là `random.py`, bên trong viết `import random` rồi `random.randint(1, 6)`. Chuyện gì xảy ra?
- [ ] Chạy bình thường :: Python tìm trong thư mục chứa file đang chạy trước.
- [x] Lỗi, vì nó import chính file của bạn :: Thư mục của bạn đứng đầu `sys.path`, nên `random.py` của bạn che mất module thật. Đừng đặt tên file trùng với thư viện.
- [ ] Python hỏi bạn muốn dùng file nào :: Python không hỏi, nó lấy cái tìm thấy đầu tiên.
:::

:::hoi loi-2 tay
Bạn đã `pip install requests` mà chạy file vẫn báo ModuleNotFoundError. Nguyên nhân hay gặp nhất là gì?
- [ ] Phải khởi động lại máy :: Cài package không cần khởi động lại.
- [x] pip và python đang ở hai môi trường khác nhau :: Dùng `python -m pip install` thì chắc chắn cài vào đúng Python bạn đang chạy. Trong VS Code, kiểm tra xem đã chọn đúng `.venv` chưa.
- [ ] Phải viết thêm đường dẫn tới thư mục cài :: Có làm được cũng chỉ là chữa cháy, và máy khác sẽ hỏng.
:::

:::hoi loi-3
File `may.py` có biến `dem = 0`. In ra gì?
```
open("may.py", "w").write("dem = 0")
import may
from may import dem
may.dem = 5
print(dem)
```
- [x] 0 :: `from may import dem` tạo thêm một nhãn `dem` ở file này, chỉ tới số 0. Sau đó gán lại nhãn bên trong module thì nhãn của bạn không đổi. Vẫn là chuyện nhãn dán của bài Biến là nhãn dán.
- [ ] 5 :: `may.dem` là 5, nhưng `dem` là một nhãn khác.
- [ ] Báo lỗi :: Gán lại tên trong module là được phép, chỉ là không nên.
:::

# 8. Bài tập
> Ba việc mà pip làm bên trong, từ dễ tới khó.

:::baitap ten-chuan so-phien-ban thu-tu-cai
:::

# 9. Kiểm tra
> Tưởng tượng bạn đang giải thích cho người cùng nhóm.

:::giaithich giai-thich
Vì sao nhóm bạn nên đưa `requirements.txt` lên Git mà không đưa thư mục `.venv`?
- `.venv` rất nặng và chứa file riêng cho hệ điều hành, mang sang máy khác không chạy.
- `requirements.txt` chỉ là danh sách tên và phiên bản, rất nhẹ.
- Máy khác dựng lại môi trường y hệt từ danh sách đó.
- Xem lịch sử của file đó là biết ai nâng cấp thư viện nào, lúc nào.
:::

:::hoi kt-1 tay
Khi nào phần code trong `if __name__ == "__main__":` được chạy?
- [ ] Mỗi khi file được import :: Khi bị import, `__name__` là tên của module.
- [x] Chỉ khi chạy thẳng file đó :: Nhờ vậy một file vừa làm module cho file khác dùng, vừa chạy thử riêng được.
- [ ] Luôn luôn :: Vậy thì không cần viết if.
:::
