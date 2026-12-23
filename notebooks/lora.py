# %% [markdown]
# # LoRA viết tay trên mini GPT
# Đi cùng bài **LoRA, fine-tune trên một GPU nhỏ**. Mô hình nền học thơ Kiều, rồi ta dạy nó viết kiểu khác mà **không đụng vào** trọng số gốc.
#
# Không dùng thư viện `peft`. Cả LoRA chỉ là một class 10 dòng.
# %%
import copy
import urllib.request
from pathlib import Path

import torch
import torch.nn as nn
import torch.nn.functional as F

torch.manual_seed(0)
file = Path("du-lieu/kieu.txt")
if not file.exists():
    file = Path("kieu.txt")
    urllib.request.urlretrieve("https://raw.githubusercontent.com/trongngdinh-cpu/tang-duoi/main/notebooks/du-lieu/kieu.txt", file)
chu = file.read_text(encoding="utf8")
# Việc mới: đảo ngược thứ tự các tiếng trong mỗi dòng. Vô nghĩa với người, nhưng đo được rõ model đã đổi thói quen hay chưa.
nguoc = "\n".join(" ".join(d.replace(",", "").replace(".", "").split()[::-1]) for d in chu.split("\n"))
bang = sorted(set(chu)); so = {c: i for i, c in enumerate(bang)}; V, T, D = len(bang), 64, 96
goc_ids, moi_ids = (torch.tensor([so[c] for c in s]) for s in (chu, nguoc))
print(nguoc.split("\n")[0])
# %%
class Khoi(nn.Module):
    def __init__(self):
        super().__init__()
        self.n1, self.n2, self.qkv, self.ra = nn.LayerNorm(D), nn.LayerNorm(D), nn.Linear(D, 3 * D), nn.Linear(D, D)
        self.len, self.xuong = nn.Linear(D, 4 * D), nn.Linear(4 * D, D)

    def forward(self, x):
        B, t, _ = x.shape
        q, k, v = (a.view(B, t, 4, D // 4).transpose(1, 2) for a in self.qkv(self.n1(x)).split(D, 2))
        x = x + self.ra(F.scaled_dot_product_attention(q, k, v, is_causal=True).transpose(1, 2).reshape(B, t, D))
        return x + self.xuong(F.relu(self.len(self.n2(x))))


class GPT(nn.Module):
    def __init__(self):
        super().__init__()
        self.tu, self.vt, self.khoi, self.n = nn.Embedding(V, D), nn.Embedding(T, D), nn.Sequential(Khoi(), Khoi()), nn.LayerNorm(D)
        nn.init.normal_(self.tu.weight, 0, 0.02); nn.init.normal_(self.vt.weight, 0, 0.02)

    def forward(self, x):
        return self.n(self.khoi(self.tu(x) + self.vt(torch.arange(x.shape[1])))) @ self.tu.weight.T


def hoc(m, ids, buoc, lr):
    opt = torch.optim.AdamW([p for p in m.parameters() if p.requires_grad], lr=lr)
    for _ in range(buoc):
        b = torch.stack([ids[i:i + T + 1] for i in torch.randint(len(ids) - T - 1, (32,))])
        L = F.cross_entropy(m(b[:, :-1]).flatten(0, 1), b[:, 1:].flatten()); opt.zero_grad(); L.backward(); opt.step()


@torch.no_grad()
def loss(m, ids, n=20):
    g = torch.Generator().manual_seed(0)
    return sum(F.cross_entropy(m(b[:, :-1]).flatten(0, 1), b[:, 1:].flatten()).item() for b in (torch.stack([ids[i:i + T + 1] for i in torch.randint(len(ids) - T - 1, (32,), generator=g)]) for _ in range(n))) / n


nen = GPT(); hoc(nen, goc_ids, 1200, 3e-3)
print(f"mô hình nền: {sum(p.numel() for p in nen.parameters())} tham số, loss thơ gốc {loss(nen, goc_ids):.2f}, loss thơ ngược {loss(nen, moi_ids):.2f}")
# %% [markdown]
# ## LoRA
# Đóng băng `W`, học thêm `B @ A` hạng thấp. `B` bắt đầu bằng 0 nên lúc đầu model y hệt như cũ.
# %%
class LoRA(nn.Module):
    def __init__(self, goc: nn.Linear, r=8, alpha=16):
        super().__init__()
        self.goc, self.he_so = goc, alpha / r
        self.A = nn.Parameter(torch.randn(r, goc.in_features) / r)
        self.B = nn.Parameter(torch.zeros(goc.out_features, r))

    def forward(self, x):
        return self.goc(x) + (x @ self.A.T @ self.B.T) * self.he_so


def gan(m, r):
    m = copy.deepcopy(m)
    for p in m.parameters():
        p.requires_grad = False
    for k in m.khoi:
        for ten in ("qkv", "ra", "len", "xuong"):
            setattr(k, ten, LoRA(getattr(k, ten), r))
    return m


l = gan(nen, 8)
hoc_duoc = sum(p.numel() for p in l.parameters() if p.requires_grad)
print("lúc đầu y hệt bản gốc:", torch.allclose(l(goc_ids[None, :T]), nen(goc_ids[None, :T])))
print(f"học được {hoc_duoc} trên {sum(p.numel() for p in l.parameters())} tham số ({hoc_duoc / sum(p.numel() for p in nen.parameters()):.0%} của bản gốc)")
# %% [markdown]
# ## So bốn cách, cùng 300 bước
# %%
print(f"{'cách':22} {'tham số học':>12} {'thơ ngược':>10} {'thơ gốc':>8}")
print(f"{'không làm gì':22} {0:12} {loss(nen, moi_ids):10.2f} {loss(nen, goc_ids):8.2f}")
for ten, r in (("LoRA hạng 2", 2), ("LoRA hạng 8", 8), ("LoRA hạng 32", 32), ("fine-tune toàn bộ", None)):
    torch.manual_seed(1); m = copy.deepcopy(nen) if r is None else gan(nen, r); hoc(m, moi_ids, 300, 2e-3)
    print(f"{ten:22} {sum(p.numel() for p in m.parameters() if p.requires_grad):12} {loss(m, moi_ids):10.2f} {loss(m, goc_ids):8.2f}")
# %% [markdown]
# Để ý cột cuối: học việc mới thì **quên** việc cũ. Đó là *catastrophic forgetting*. Với LoRA thì chỉ cần tháo phần cộng thêm ra là có lại nguyên bản gốc.
#
# ## Tự làm
# 1. Trộn 20% thơ gốc vào dữ liệu fine-tune. Cột cuối thay đổi thế nào?
# 2. Chỉ gắn LoRA vào `qkv`. Kém đi bao nhiêu?
# 3. Gộp `B @ A` vào `W` rồi kiểm tra model gộp cho ra đúng logits như model chưa gộp.
