# %% [markdown]
# # Mini GPT viết tiếp Truyện Kiều
# Đi cùng bài **Mini GPT từ đầu tới cuối**. Mô hình trong minh họa trên web được train bằng đúng code này, chỉ lâu hơn (5 000 bước).
#
# Không dùng `nn.Transformer`. Mọi thứ viết từ `nn.Linear` trở lên.
# %%
import math
import time
import urllib.request
from pathlib import Path

import torch
import torch.nn as nn
import torch.nn.functional as F

torch.manual_seed(1)
may = "cuda" if torch.cuda.is_available() else "cpu"
file = Path("du-lieu/kieu.txt")
if not file.exists():  # trên Colab thì tải từ repo
    file = Path("kieu.txt")
    urllib.request.urlretrieve("https://raw.githubusercontent.com/trongngdinh-cpu/tang-duoi/main/notebooks/du-lieu/kieu.txt", file)
chu = file.read_text(encoding="utf8")
print(len(chu), "ký tự,", chu.count("\n"), "dòng. Hai dòng đầu:\n" + "\n".join(chu.split("\n")[:2]))
# %% [markdown]
# ## 1. Tokenizer theo ký tự
# %%
bang = sorted(set(chu)); so = {c: i for i, c in enumerate(bang)}; V = len(bang)
ma_hoa, giai_ma = lambda s: [so[c] for c in s], lambda ids: "".join(bang[i] for i in ids)
ids = torch.tensor(ma_hoa(chu)); n = int(0.92 * len(ids)); train, val = ids[:n], ids[n:]
print(V, "ký tự khác nhau. Loss nếu đoán bừa:", round(math.log(V), 2))

T = 96  # context
def lo(t, B=48):
    i = torch.randint(len(t) - T - 1, (B,))
    b = torch.stack([t[k:k + T + 1] for k in i]).to(may)
    return b[:, :-1], b[:, 1:]  # đáp án là chính nó, dời đi một chỗ
x, y = lo(train, 1)
print(repr(giai_ma(x[0, :12].tolist())), "→", repr(giai_ma(y[0, :12].tolist())))
# %% [markdown]
# ## 2. Mô hình
# %%
class ChuY(nn.Module):
    def __init__(self, d, h, p):
        super().__init__()
        self.h, self.p = h, p
        self.qkv, self.ra = nn.Linear(d, 3 * d, bias=False), nn.Linear(d, d, bias=False)

    def forward(self, x):
        B, t, d = x.shape
        q, k, v = (a.view(B, t, self.h, d // self.h).transpose(1, 2) for a in self.qkv(x).split(d, 2))
        s = q @ k.transpose(-1, -2) / (d // self.h) ** 0.5
        s = s.masked_fill(torch.ones(t, t, dtype=torch.bool, device=x.device).triu(1), float("-inf"))
        a = F.dropout(s.softmax(-1), self.p, self.training)
        return F.dropout(self.ra((a @ v).transpose(1, 2).reshape(B, t, d)), self.p, self.training)


class Khoi(nn.Module):
    def __init__(self, d, h, p):
        super().__init__()
        self.n1, self.chu_y, self.n2 = nn.LayerNorm(d), ChuY(d, h, p), nn.LayerNorm(d)
        self.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.ReLU(), nn.Linear(4 * d, d), nn.Dropout(p))

    def forward(self, x):
        x = x + self.chu_y(self.n1(x))
        return x + self.mlp(self.n2(x))


class GPT(nn.Module):
    def __init__(self, d=96, h=4, L=3, p=0.2):
        super().__init__()
        self.tu, self.vt, self.p = nn.Embedding(V, d), nn.Embedding(T, d), p
        self.khoi, self.n = nn.Sequential(*(Khoi(d, h, p) for _ in range(L))), nn.LayerNorm(d)
        for ten, w in self.named_parameters():
            if w.dim() == 2: nn.init.normal_(w, 0, 0.02 / (2 * L) ** 0.5 if ten.endswith(("ra.weight", "mlp.2.weight")) else 0.02)

    def forward(self, x, y=None):
        h = F.dropout(self.tu(x) + self.vt(torch.arange(x.shape[1], device=x.device)), self.p, self.training)
        logits = self.n(self.khoi(h)) @ self.tu.weight.T
        return logits, None if y is None else F.cross_entropy(logits.flatten(0, 1), y.flatten())


m = GPT().to(may)
print(sum(p.numel() for p in m.parameters()), "tham số, loss lúc đầu", round(m(*lo(train))[1].item(), 2))
# %% [markdown]
# ## 3. Hai phép khám trước khi train
# Nhân quả: đổi token cuối thì dự đoán ở các vị trí trước không được đổi. Rồi học thuộc một batch nhỏ.
# %%
m.eval(); x, _ = lo(train, 1); z = x.clone(); z[0, -1] = (z[0, -1] + 1) % V
with torch.no_grad(): print("nhân quả:", torch.allclose(m(x)[0][0, :-1], m(z)[0][0, :-1], atol=1e-5))
thu = GPT(p=0.0).to(may); opt = torch.optim.AdamW(thu.parameters(), lr=3e-3); b = lo(train, 2)
for _ in range(120): L = thu(*b)[1]; opt.zero_grad(); L.backward(); opt.step()
print(f"học thuộc 2 đoạn: loss {L.item():.3f}")
# %% [markdown]
# ## 4. Train
# 600 bước cho nhanh. Có GPU thì đổi thành 5 000.
# %%
BUOC = 5000 if may == "cuda" else 600
opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=0.1, betas=(0.9, 0.99))
lich = torch.optim.lr_scheduler.OneCycleLR(opt, 2e-3, total_steps=BUOC, pct_start=0.05); t0 = time.time()
for s in range(1, BUOC + 1):
    m.train(); L = m(*lo(train))[1]; opt.zero_grad(); L.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step(); lich.step()
    if s % (BUOC // 6) == 0:
        m.eval()
        with torch.no_grad(): v = sum(m(*lo(val))[1].item() for _ in range(5)) / 5
        print(f"bước {s:4}: train {L.item():.2f}, val {v:.2f}")
# %% [markdown]
# ## 5. Viết thơ
# %%
@torch.no_grad()
def viet(mo_dau, dai=220, nhiet=0.8, k=20):
    m.eval(); x = torch.tensor([ma_hoa(mo_dau)], device=may)
    for _ in range(dai):
        s = m(x[:, -T:])[0][:, -1] / nhiet
        s[s < s.topk(k).values[:, -1:]] = float("-inf")
        x = torch.cat([x, torch.multinomial(s.softmax(-1), 1)], 1)
    return giai_ma(x[0].tolist())


print(viet("trăm năm trong cõi người ta,\n"))
# %% [markdown]
# Chữ nghĩa còn lộn xộn, nhưng để ý: nó đã tự học được cách ghép vần tiếng Việt, xuống dòng sau dấu câu, và câu dài câu ngắn xen kẽ. Không ai dạy nó luật thơ lục bát.
#
# ## Tự làm
# 1. Bỏ `self.vt` (vị trí). Loss tăng bao nhiêu? Vì sao không tệ hẳn đi? (Gợi ý: mặt nạ nhân quả có để lộ vị trí không?)
# 2. Đếm số âm tiết mỗi dòng nó sinh ra. Bao nhiêu phần trăm đúng 6 hoặc 8?
# 3. Thay ReLU bằng SwiGLU, LayerNorm bằng RMSNorm. Loss val có tốt hơn qua 3 hạt giống không?
