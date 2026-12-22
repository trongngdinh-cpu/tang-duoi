# %% [markdown]
# # Vòng lặp train bằng PyTorch
# Đi cùng bài **Vòng lặp train và checklist gỡ lỗi**. Dữ liệu là 1 797 ảnh chữ số 8 × 8 có sẵn trong scikit-learn, không phải tải gì.
# %%
import copy

import matplotlib.pyplot as plt
import torch
import torch.nn as nn
from sklearn.datasets import load_digits
from torch.utils.data import DataLoader, TensorDataset

torch.manual_seed(0)
may = "cuda" if torch.cuda.is_available() else "cpu"
X, y = load_digits(return_X_y=True)
X, y = torch.tensor(X / 16, dtype=torch.float32), torch.tensor(y)
tt = torch.randperm(len(X))
train, val, test = (TensorDataset(X[i], y[i]) for i in (tt[:1200], tt[1200:1500], tt[1500:]))
# %% [markdown]
# ## 1. Trước khi train: ba phép khám
# %%
def mang():
    return nn.Sequential(nn.Linear(64, 64), nn.ReLU(), nn.Dropout(0.2), nn.Linear(64, 10)).to(may)


torch.manual_seed(0)
m, ham = mang(), nn.CrossEntropyLoss()
xb, yb = (t.to(may) for t in train[:32])
print(f"loss lúc đầu {ham(m(xb), yb).item():.2f}, nên gần ln 10 = 2.30")

opt = torch.optim.AdamW(m.parameters(), lr=1e-2)
m.eval()  # tắt dropout để học thuộc cho dễ
for _ in range(200):
    opt.zero_grad(); L = ham(m(xb), yb); L.backward(); opt.step()
print(f"học thuộc 32 ảnh: loss {L.item():.4f}, phải gần 0")
# %% [markdown]
# ## 2. Vòng lặp đầy đủ
# Để ý `train()` / `eval()`, `no_grad()`, và việc giữ lại bản tốt nhất.
# %%
@torch.no_grad()
def cham(m, tap):
    m.eval()
    xb, yb = (t.to(may) for t in tap[:])
    s = m(xb)
    return ham(s, yb).item(), (s.argmax(1) == yb).float().mean().item()


def hoc(m, epoch=40, lr=3e-3, kien_nhan=6):
    opt = torch.optim.AdamW(m.parameters(), lr=lr, weight_decay=0.01)
    lich = torch.optim.lr_scheduler.OneCycleLR(opt, lr, total_steps=epoch * -(-len(train) // 32))
    nap, so, tot, cho = DataLoader(train, 32, shuffle=True), [], (9e9, None), 0
    for e in range(epoch):
        m.train(); tong = 0.0
        for xb, yb in nap:
            opt.zero_grad()
            L = ham(m(xb.to(may)), yb.to(may))
            L.backward()
            nn.utils.clip_grad_norm_(m.parameters(), 1.0)
            opt.step(); lich.step()
            tong += L.item() * len(xb)  # .item() để không giữ cả đồ thị
        lv, dv = cham(m, val)
        so.append((tong / len(train), lv, dv))
        if lv < tot[0] - 1e-4:
            tot, cho = (lv, copy.deepcopy(m.state_dict())), 0
        else:
            cho += 1
            if cho == kien_nhan:
                break
    m.load_state_dict(tot[1])
    return so


torch.manual_seed(0)
m = mang()
so = hoc(m)
print(f"dừng sau {len(so)} epoch, val tốt nhất {min(s[1] for s in so):.3f}")
print(f"test, chỉ chấm một lần: đúng {cham(m, test)[1]:.1%}")
# %%
a, b, _ = zip(*so)
plt.figure(figsize=(6, 3)); plt.plot(a, label="train (có dropout)"); plt.plot(b, label="val"); plt.xlabel("epoch"); plt.ylabel("loss"); plt.legend(); plt.show()
# %% [markdown]
# ## 3. Lưu và nạp lại
# %%
torch.save(m.state_dict(), "/tmp/chu_so.pt")
m2 = mang()
m2.load_state_dict(torch.load("/tmp/chu_so.pt", weights_only=True, map_location=may))
print("giống hệt:", cham(m, test) == cham(m2, test))
# %% [markdown]
# ## Tự làm
# 1. Xóa dòng `opt.zero_grad()`. Loss thay đổi thế nào? Vì sao?
# 2. Bỏ `m.eval()` trong `cham`. Chạy `cham(m, test)` hai lần, kết quả có giống nhau không?
# 3. Đặt `lr=1.0`. Trong bốn dấu hiệu ở bước 7 của bài, bạn thấy dấu hiệu nào?
