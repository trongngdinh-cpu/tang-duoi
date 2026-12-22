# %% [markdown]
# # CNN đọc chữ số bằng PyTorch
# Đi cùng bài **CNN, nhìn ảnh bằng ô cửa trượt**. So CNN với MLP có cùng số tham số, trên ảnh bình thường và ảnh bị dịch.
# %%
import matplotlib.pyplot as plt
import torch
import torch.nn as nn
from sklearn.datasets import load_digits

torch.manual_seed(0)
X, y = load_digits(return_X_y=True)
X = torch.tensor(X / 16, dtype=torch.float32).view(-1, 1, 8, 8)
X = nn.functional.pad(X, (2, 2, 2, 2))  # viền đen 2 điểm để có chỗ mà dịch, ảnh thành 12 × 12
y = torch.tensor(y)
tt = torch.randperm(len(X)); a, b = tt[:1200], tt[1200:]
print(X.shape)
# %%
cnn = nn.Sequential(
    nn.Conv2d(1, 12, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),   # (12, 6, 6)
    nn.Conv2d(12, 24, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),  # (24, 3, 3)
    nn.Flatten(), nn.Linear(24 * 9, 10))
mlp = nn.Sequential(nn.Flatten(), nn.Linear(144, 32), nn.ReLU(), nn.Linear(32, 10))
for ten, m in (("CNN", cnn), ("MLP", mlp)):
    print(ten, sum(p.numel() for p in m.parameters()), "tham số")
x = X[:1]
for lop in cnn:
    x = lop(x); print(f"{type(lop).__name__:10} {tuple(x.shape)}")
# %%
def hoc(m, epoch=15):
    opt = torch.optim.AdamW(m.parameters(), lr=3e-3)
    for _ in range(epoch):
        m.train()
        for i in a[torch.randperm(len(a))].split(32):
            opt.zero_grad(); nn.functional.cross_entropy(m(X[i]), y[i]).backward(); opt.step()


@torch.no_grad()
def dung(m, X):
    m.eval(); return (m(X[b]).argmax(1) == y[b]).float().mean().item()


for ten, m in (("CNN", cnn), ("MLP", mlp)):
    hoc(m)
    kq = [dung(m, torch.roll(X, d, 3)) for d in (0, 1, 2)]  # chưa từng thấy ảnh bị dịch lúc train
    print(ten, " ".join(f"dịch {d}: {k:.1%}" for d, k in enumerate(kq)))
# %% [markdown]
# ## Bộ lọc học được gì
# 12 bộ lọc 3 × 3 của lớp đầu, và ảnh đi qua chúng. Không ai bảo chúng phải tìm nét ngang hay nét dọc.
# %%
f, o = plt.subplots(2, 12, figsize=(12, 2.4))
with torch.no_grad():
    anh = cnn[1](cnn[0](X[b[:1]]))[0]
for k in range(12):
    o[0, k].imshow(cnn[0].weight[k, 0].detach(), cmap="RdBu", vmin=-0.6, vmax=0.6); o[1, k].imshow(anh[k], cmap="gray")
    o[0, k].axis("off"); o[1, k].axis("off")
plt.show()
# %% [markdown]
# ## Tự làm
# 1. Bỏ hai lớp `MaxPool2d` (nhớ sửa `Linear` cuối). Khả năng chịu dịch thay đổi thế nào?
# 2. Thêm augmentation dịch ảnh lúc train cho MLP. Nó có đuổi kịp CNN không?
# 3. Tính tay số tham số của `Conv2d(12, 24, 3)` rồi so với PyTorch.
