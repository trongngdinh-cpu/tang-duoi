# %% [markdown]
# # PyTorch cơ bản: tensor, autograd, Module
# Đi cùng bài **PyTorch từ thứ bạn đã tự viết** trên web Tầng Dưới.
#
# Trước khi chạy mỗi ô, đoán xem nó in ra gì. Đoán sai ở đâu thì dừng lại ở đó.
# %%
import torch
import torch.nn as nn

torch.manual_seed(0)
print(torch.__version__, "| có GPU:", torch.cuda.is_available())
# %% [markdown]
# ## 1. Tensor giống mảng NumPy, thêm ba thứ
# `dtype` mặc định là `float32` (NumPy là `float64`), có `device`, và có thể nhớ gradient.
# %%
x = torch.tensor([[1.0, 2, 3], [4, 5, 6]])
print(x.dtype, x.device, x.requires_grad, x.shape)
print(x.view(3, 2))        # cùng bộ nhớ, đọc theo thứ tự cũ
print(x.T)                 # cũng cùng bộ nhớ, nhưng đổi bước nhảy
print("bước nhảy:", x.stride(), "→", x.T.stride(), "| liền mạch:", x.T.is_contiguous())
# %%
try:
    x.T.view(6)
except RuntimeError as e:
    print("lỗi:", str(e)[:90], "...")
print(x.T.reshape(6))      # reshape tự chép ra bộ nhớ mới khi cần
# %% [markdown]
# ## 2. Autograd: đúng thứ bạn viết ở bài trước
# So với class `So`: `(a·b + c)·a` tại a = 2, b = -3, c = 10 phải cho -2, 4, 2.
# %%
a, b, c = (torch.tensor(v, requires_grad=True) for v in (2.0, -3.0, 10.0))
L = (a * b + c) * a
L.backward()
print(a.grad, b.grad, c.grad)
print("mắt xích cuối:", L.grad_fn, "→", L.grad_fn.next_functions[0][0])
# %% [markdown]
# Gọi `backward()` lần nữa trên biểu thức mới thì gradient **cộng dồn**. Đó là lý do có `zero_grad()`.
# %%
(a * 5).backward()
print(a.grad, " = -2 + 5")
# %% [markdown]
# ## 3. So backprop NumPy của bạn với PyTorch
# Cùng trọng số, cùng dữ liệu, hai cách tính phải ra cùng gradient.
# %%
import numpy as np

r = np.random.default_rng(0)
X, y = r.normal(size=(8, 4)), r.integers(0, 3, 8)
W1, W2 = r.normal(size=(4, 16)), r.normal(size=(16, 3))

z = X @ W1; h = np.maximum(z, 0); s = h @ W2
p = np.exp(s - s.max(1, keepdims=True)); p /= p.sum(1, keepdims=True)
d2 = p.copy(); d2[range(8), y] -= 1; d2 /= 8
gW2 = h.T @ d2; gW1 = X.T @ ((d2 @ W2.T) * (z > 0))

T1, T2 = torch.tensor(W1, requires_grad=True), torch.tensor(W2, requires_grad=True)
loss = nn.functional.cross_entropy(torch.relu(torch.tensor(X) @ T1) @ T2, torch.tensor(y))
loss.backward()
print("lệch lớn nhất:", abs(T1.grad.numpy() - gW1).max(), abs(T2.grad.numpy() - gW2).max())
# %% [markdown]
# ## 4. `nn.Module`: cái túi biết tự tìm tham số
# Gán một `nn.Parameter` hoặc một `Module` con vào `self` là nó tự được ghi sổ.
# %%
class Mang(nn.Module):
    def __init__(self, vao, an, ra):
        super().__init__()
        self.l1, self.l2 = nn.Linear(vao, an), nn.Linear(an, ra)

    def forward(self, x):
        return self.l2(torch.relu(self.l1(x)))


m = Mang(64, 32, 10)
for ten, t in m.named_parameters():
    print(f"{ten:10} {tuple(t.shape)}")
print("tổng:", sum(t.numel() for t in m.parameters()))
# %% [markdown]
# Bẫy kinh điển: để các lớp trong list thường thì `parameters()` **không** thấy chúng, optimizer cũng không. Phải dùng `nn.ModuleList`.
# %%
class Sai(nn.Module):
    def __init__(self):
        super().__init__()
        self.lop = [nn.Linear(4, 4) for _ in range(3)]


class Dung(nn.Module):
    def __init__(self):
        super().__init__()
        self.lop = nn.ModuleList(nn.Linear(4, 4) for _ in range(3))


print(len(list(Sai().parameters())), len(list(Dung().parameters())))
# %% [markdown]
# ## Tự làm
# 1. Đổi `dtype` của `T1` ở mục 3 thành `torch.float32`. Lỗi gì? Sửa thế nào?
# 2. Viết lại `nn.Linear` bằng `nn.Parameter`, rồi so số tham số.
# 3. Thêm `print(id(...))` để kiểm tra `x` và `x.view(3, 2)` có dùng chung bộ nhớ không. Gợi ý: `x.data_ptr()`.
