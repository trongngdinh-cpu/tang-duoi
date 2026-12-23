---
title: PyTorch từ thứ bạn đã tự viết
phase: 6
order: 5
summary: Tensor, autograd và Module. Mỗi thứ đều ứng với một đoạn code bạn đã viết tay ở ba bài trước.
pattern: đối chiếu từng phần với bản tự viết
needs: [autograd, numpy-co-ban, ke-thua]
mainTask: module-tu-viet
lab:
  id: pytorch-co-ban
  title: Bộ nhớ của một tensor
  text: view và transpose không chép dữ liệu, chỉ đổi cách đọc.
videos:
  - "FHdlXe1bSe4 | The StatQuest Introduction to PyTorch | StatQuest with Josh Starmer | Cả video | Dựng một mạng rất nhỏ bằng PyTorch, giải thích từng dòng. | requires_grad=True bật điều gì?"
sources:
  - "PyTorch, Learn the Basics | https://docs.pytorch.org/tutorials/beginner/basics/intro.html | Tài liệu nhập môn chính thức"
  - "PyTorch internals, Edward Yang | https://blog.ezyang.com/2019/05/pytorch-internals/ | Tensor, stride và bộ nhớ bên trong"
---

# 1. Cái hộp đen
> Bạn mở một dự án AI bất kỳ, dòng đầu tiên là `import torch`.

:::hoi doan-1 tay
Trong ba bài vừa rồi, bạn đã tự viết bao nhiêu phần của PyTorch?
- [ ] Gần như chưa có gì, vì PyTorch viết bằng C++ và chạy trên GPU :: Bạn đã viết autograd, lớp Linear, softmax, cross-entropy và SGD.
- [x] Phần lõi: tensor có gradient, lớp, loss, optimizer :: PyTorch thêm vào: chạy trên GPU, hàng nghìn phép tính viết sẵn, và tốc độ. Ý tưởng thì bạn đã có đủ.
- [ ] Toàn bộ :: Còn GPU, chạy song song và biên dịch.
:::

:::hoi nhac-1
Nhắc bài NumPy cơ bản. In ra gì?
```
import numpy as np
a = np.arange(6)
b = a.reshape(2, 3)
b[0, 0] = 99
print(a[0])
```
- [x] 99 :: `reshape` chỉ đổi cách nhìn, hai tên chung một vùng nhớ. `view` của PyTorch cũng vậy.
- [ ] 0 :: Chỉ đúng nếu có `.copy()`.
- [ ] 1 :: Phần tử đầu là 0 trước khi sửa.
:::

# 2. Kệ sách và cách đọc
> Dữ liệu nằm trên một kệ dài. Shape chỉ là tờ hướng dẫn đọc.

Tensor (2, 3) là sáu số nằm liền nhau trên kệ, kèm tờ giấy: "sang hàng thì nhảy 3 ô, sang cột thì nhảy 1 ô". Hai con số đó gọi là **stride**.

Chuyển vị chỉ là sửa tờ giấy thành "sang hàng nhảy 1, sang cột nhảy 3". Không quyển sách nào bị dời đi. Vì vậy nó tức thì, dù tensor nặng cả gigabyte.

# 3. Bảng đối chiếu
> Bên trái là code của bạn, bên phải là PyTorch.

## Tensor là gì

**Tensor** là mảng nhiều chiều, y như mảng NumPy, có thêm hai khả năng: chạy được trên **GPU** và tự ghi lại phép tính để đi ngược. Bạn đã tự viết cả hai ý này ở bài trước, chỉ thiếu GPU.

Đây là một chương trình PyTorch đầy đủ, đọc từng dòng trước khi mở notebook:

```python
import torch
from torch import nn

x = torch.randn(64, 2)                 # 64 mẫu, 2 đặc trưng, số ngẫu nhiên
y = x[:, :1] * x[:, 1:]                # việc cần học: nhân hai số

model = nn.Sequential(                 # xếp các lớp nối đuôi nhau
    nn.Linear(2, 32),                  # 2 vào, 32 ra. Trọng số tự khởi tạo bên trong
    nn.ReLU(),
    nn.Linear(32, 1),
)
opt = torch.optim.SGD(model.parameters(), lr=0.1)   # đưa cho optimizer mọi tham số

for buoc in range(500):
    loss = ((model(x) - y) ** 2).mean()   # lượt xuôi, đồ thị mọc lên
    opt.zero_grad()                       # xóa gradient cũ
    loss.backward()                       # đi ngược, đổ gradient vào .grad
    opt.step()                            # chỉnh trọng số

with torch.no_grad():                  # chỉ dùng, không train: đừng ghi đồ thị
    print(model(x[:3]))
```

Ba chỗ người mới hay vấp:
- Quên `zero_grad`: gradient các bước dồn vào nhau.
- Trộn tensor ở CPU với model ở GPU: báo lỗi `Expected all tensors to be on the same device`.
- Cộng dồn `tong += loss` thay vì `tong += loss.item()`: giữ lại cả đồ thị của mọi bước, bộ nhớ phình ra rồi chết.

:::chay stride.py
import numpy as np
a = np.arange(6, dtype=np.float32).reshape(2, 3)  #: Sáu số nằm liền nhau, đọc theo 2 hàng 3 cột.
print(a.strides)  #: Tính bằng byte: sang hàng nhảy 12 byte (3 số), sang cột nhảy 4 byte (1 số).
print(a.T.strides)  #: Chuyển vị chỉ đổi chỗ hai con số này.
print(np.shares_memory(a, a.T))  #: Vẫn chung một vùng nhớ, không chép gì.
:::


| Bạn đã viết | PyTorch |
| --- | --- |
| `So` có `.v`, `.g` | `Tensor` có `.data`, `.grad` |
| `_nguoc` của mỗi nút | `grad_fn` |
| `backward()` theo thứ tự topo | `loss.backward()` |
| `p.g = 0` | `optimizer.zero_grad()` |
| `p.v -= lr * p.g` | `optimizer.step()` |
| class `Linear` tự viết | `nn.Linear` |
| dict tham số | `model.state_dict()` |

**Module** làm một việc: tìm mọi tham số nằm trong nó, kể cả trong các module con, bao nhiêu tầng cũng được. Nhờ vậy optimizer chỉ cần một dòng `model.parameters()`.

Vị trí của phần tử (i, j) trên kệ:

$$
\text{vị trí} = \text{offset} + i \cdot s_0 + j \cdot s_1
$$

**Ba thứ tensor có thêm so với mảng NumPy**: mặc định `float32` để tiết kiệm bộ nhớ, `device` cho biết nằm ở CPU hay GPU, và `requires_grad`.

:::hoi vi-sao tay
Vì sao `x.T.view(6)` báo lỗi còn `x.T.reshape(6)` thì không?
- [ ] reshape là bản mới hơn của view, sửa được các lỗi mà view hay gặp với tensor chuyển vị :: Hai hàm có ý định khác nhau.
- [x] view đòi không chép, mà thứ tự sau khi chuyển vị không còn liền mạch trên kệ :: reshape thì chép ra kệ mới khi cần. Lỗi của view là lời nhắc: "chỗ này phải tốn bộ nhớ, bạn có biết không?"
- [ ] view chỉ dùng cho tensor hai chiều :: view dùng cho mọi số chiều.
:::

# 4. Đọc kệ theo hai tờ hướng dẫn
> Cùng sáu số, đổi stride thì đọc ra thứ tự khác.

:::thuat
## Stride
goi: doc(ke, shape, stride)
nhap: ke = [1, 2, 3, 4, 5, 6] :: Kệ bộ nhớ
nhap: shape = [2, 3] :: Shape
nhap: stride = [3, 1] :: Bước nhảy theo hàng và cột
mau: Chuyển vị của nó | shape=[3, 2] | stride=[1, 3]
mau: Đọc thành 3 hàng | shape=[3, 2] | stride=[2, 1]
mau: Broadcast một hàng, stride 0 | ke=[7, 8, 9] | shape=[3, 3] | stride=[0, 1]
kiem: len(shape) == 2 == len(stride) and all(1 <= s <= 6 for s in shape) and all(0 <= s <= 9 for s in stride) and (shape[0] - 1) * stride[0] + (shape[1] - 1) * stride[1] < len(ke) :: Hai chiều, tối đa 6 × 6, và không nhảy ra ngoài kệ.
ve: day ke | sang=[vi_tri] if vi_tri is not None else [] | ten=Bộ nhớ, không bao giờ bị dời
ve: bang ra | o=(i, j) if j is not None else None | ten=Tensor bạn nhìn thấy
bien: i, j, vi_tri
---
#%%
def doc(ke, shape, stride):
    vi_tri, i, j = None, None, None
    ra = [["" for _ in range(shape[1])] for _ in range(shape[0])]
    for i in range(shape[0]):  #= Với mỗi hàng i
        for j in range(shape[1]):  #= Với mỗi cột j
            vi_tri = i * stride[0] + j * stride[1]  #= Vị trí trên kệ = i × bước hàng + j × bước cột  #: Phần tử ({i}, {j}) nằm ở ô {i}·{stride[0]} + {j}·{stride[1]} = {vi_tri} trên kệ.
            ra[i][j] = ke[vi_tri]  #= Đọc ô đó  #: Đọc được {ke[vi_tri]}.
    vi_tri = i = j = None
    return ra  #: Không số nào bị chép. Chỉ tờ hướng dẫn đọc thay đổi.
:::

Mẫu cuối giải thích broadcasting: "lặp lại" một hàng ba lần chỉ là đặt stride bằng 0.

# 5. Tự code: Module
> Hiểu cách nó tìm tham số thì hết cảnh "sao model không học".

:::code module-tu-viet
:::

# 6. Trong AI: PyTorch thật
> Chạy notebook, so từng con số với bản bạn viết.

:::notebook pytorch-co-ban
:::

Mục 3 của notebook lấy đúng công thức backprop NumPy ở bài trước rồi so với `loss.backward()`. Lệch chỉ ở chữ số thứ 17.

# 7. Lỗi hay gặp
> Hai lỗi bạn chắc chắn sẽ gặp trong tuần đầu.

:::hoi loi-1 tay
`RuntimeError: Expected all tensors to be on the same device, cuda:0 and cpu`. Chuyện gì xảy ra?
- [ ] GPU hết bộ nhớ nên một phần dữ liệu bị đẩy sang CPU :: Lỗi đó ghi "out of memory".
- [x] Model ở GPU, dữ liệu còn ở CPU (hoặc ngược lại) :: Đưa cả hai về cùng chỗ: `model.to(device)` một lần, `x.to(device)` cho từng batch.
- [ ] Chưa cài CUDA :: Nếu chưa cài thì không có cuda:0.
:::

:::hoi loi-2 tay
Model có 10 lớp để trong `self.lop = [nn.Linear(...), ...]`. Loss giảm rất ít rồi đứng. Vì sao?
- [ ] List của Python quá chậm, nên trong cùng thời gian model chỉ học được rất ít :: Tốc độ không liên quan.
- [x] Module không nhìn vào list thường, nên optimizer không biết 10 lớp đó tồn tại :: Chúng giữ nguyên trọng số ngẫu nhiên mãi mãi, không có lỗi nào hiện ra. Dùng `nn.ModuleList`, và luôn in ra số tham số để kiểm tra.
- [ ] Linear cần có tên :: Không cần.
:::

# 8. Bài tập
> Bài giữa giúp bạn đọc được mọi lỗi shape.

:::baitap lien-mach shape-ra state-dict
:::

## Làm thêm trên máy: PyTorch thật

Trình duyệt không chạy được PyTorch, nên bài này làm trên máy bạn hoặc trên Colab, không cần GPU. Bạn viết một lớp tuyến tính của riêng bạn bằng `nn.Module` và `nn.Parameter`, cùng hàm chạy một bước train.

1. Tải repo về: `git clone https://github.com/trongngdinh-cpu/tang-duoi`, rồi vào thư mục `bai-tap-pytorch`.
2. Cài: `pip install torch pytest numpy`.
3. Mở [bt01_module.py](https://github.com/trongngdinh-cpu/tang-duoi/blob/main/bai-tap-pytorch/bt01_module.py), thay từng chỗ `raise NotImplementedError`.
4. Chấm: `pytest tests/test_bt01.py -q`. Test đỏ sẽ nói sai ở đâu bằng tiếng Việt.

Lời giải nằm ở thư mục `loi_giai`. Thử thật ít nhất hai lần rồi hãy mở.

# 9. Kiểm tra
> Nhớ kệ sách và tờ hướng dẫn.

:::giaithich giai-thich
nn.Module làm gì cho bạn? Nếu không có nó thì phải tự làm những gì?
- Tự tìm mọi tham số trong nó và trong các module con.
- Nhờ đó optimizer, lưu file, chuyển sang GPU chỉ cần gọi một lần cho cả model.
- Nó cũng giữ trạng thái đang train hay đang dùng thử, cho các lớp như dropout.
- Không có nó thì phải tự gom danh sách tham số, rất dễ bỏ sót.
:::

:::hoi kt-1 tay
Tensor (4, 5) liền mạch, đọc theo hàng. Stride là gì?
- [x] (5, 1) :: Sang hàng nhảy qua 5 số, sang cột nhảy 1.
- [ ] (4, 5) :: Đó là shape.
- [ ] (1, 4) :: Đó là stride khi đọc theo cột.
:::
