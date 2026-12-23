import torch
from torch import nn


class LoRA(nn.Module):
    def __init__(self, goc, r=8, alpha=16.0):
        super().__init__()
        self.goc, self.he_so = goc.requires_grad_(False), alpha / r
        self.A = nn.Parameter(torch.randn(r, goc.in_features) / r**0.5)
        self.B = nn.Parameter(torch.zeros(goc.out_features, r))  # B bằng 0 nên phần thêm vào lúc đầu bằng 0

    def forward(self, x):
        return self.goc(x) + self.he_so * (x @ self.A.T) @ self.B.T  # nhân lần lượt, không dựng ma trận to

    @torch.no_grad()
    def gop(self):
        g = self.goc
        moi = nn.Linear(g.in_features, g.out_features, bias=g.bias is not None, device=g.weight.device, dtype=g.weight.dtype)
        moi.weight.copy_(g.weight + self.he_so * self.B @ self.A)  # nn.Linear cất trọng số theo (ra, vào)
        if g.bias is not None:
            moi.bias.copy_(g.bias)
        return moi


def gan(model, ten, r=8, alpha=16.0):
    model.requires_grad_(False)
    # list() trước khi sửa: đang duyệt mà thay module thì vòng lặp sẽ đi vào cả lớp vừa thay
    can = [k for k, m in model.named_modules() if isinstance(m, nn.Linear) and k.rsplit(".", 1)[-1] in ten]
    for k in can:
        cha, _, con = k.rpartition(".")
        setattr(model.get_submodule(cha), con, LoRA(model.get_submodule(k), r, alpha))
    return len(can)
