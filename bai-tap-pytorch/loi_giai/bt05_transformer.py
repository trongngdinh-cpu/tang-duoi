import torch.nn.functional as F
from torch import nn


class Attention(nn.Module):
    def __init__(self, d, dau):
        super().__init__()
        if d % dau:
            raise ValueError(f"d = {d} không chia hết cho {dau} đầu")
        self.dau = dau
        self.qkv = nn.Linear(d, 3 * d)  # ba ma trận W_Q, W_K, W_V đặt cạnh nhau, nhân một lần
        self.ra = nn.Linear(d, d)

    def forward(self, x):
        n, T, d = x.shape
        # (n, T, 3d) → ba khối (n, đầu, T, d / đầu)
        q, k, v = (t.view(n, T, self.dau, d // self.dau).transpose(1, 2) for t in self.qkv(x).chunk(3, dim=-1))
        y = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        # transpose làm thứ tự trong bộ nhớ không còn liền mạch, nên dùng reshape thay cho view
        return self.ra(y.transpose(1, 2).reshape(n, T, d))


class Khoi(nn.Module):
    def __init__(self, d, dau):
        super().__init__()
        self.n1, self.att = nn.LayerNorm(d), Attention(d, dau)
        self.n2, self.mlp = nn.LayerNorm(d), nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))

    def forward(self, x):
        x = x + self.att(self.n1(x))
        return x + self.mlp(self.n2(x))
