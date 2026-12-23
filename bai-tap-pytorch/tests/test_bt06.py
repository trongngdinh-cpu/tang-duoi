import copy

import torch
from bt06_lora import LoRA, gan
from torch import nn


def test_luc_dau_y_nhu_cu():
    g, x = nn.Linear(6, 4), torch.randn(3, 6)
    truoc = g(x).detach().clone()
    assert torch.allclose(LoRA(g, 2)(x), truoc), "B phải bằng 0 lúc đầu"


def test_chi_a_b_duoc_hoc():
    m = LoRA(nn.Linear(10, 5), r=2)
    assert sum(p.numel() for p in m.parameters() if p.requires_grad) == 2 * 10 + 5 * 2
    m(torch.randn(4, 10)).sum().backward()
    assert m.goc.weight.grad is None


def test_he_so_alpha():
    g = nn.Linear(3, 3)
    m = LoRA(g, r=4, alpha=8)
    with torch.no_grad():
        m.B.fill_(1.0)
    x = torch.randn(2, 3)
    assert torch.allclose(m(x) - g(x), 2 * x @ m.A.T @ m.B.T, atol=1e-6), "phần thêm vào phải nhân alpha / r"


def test_gop_khop_va_khong_sua_ban_goc():
    g = nn.Linear(6, 4)
    m = LoRA(g, 2)
    with torch.no_grad():
        m.B.normal_()
    cu, x = g.weight.clone(), torch.randn(5, 6)
    moi = m.gop()
    assert type(moi) is nn.Linear and torch.allclose(moi(x), m(x), atol=1e-5)
    assert torch.equal(g.weight, cu), "gop() đã sửa mất trọng số gốc"


def test_gop_khi_khong_co_bias():
    m = LoRA(nn.Linear(6, 4, bias=False), 2)
    assert m.gop().bias is None


class Nho(nn.Module):
    def __init__(self):
        super().__init__()
        self.khoi = nn.ModuleList(nn.ModuleDict({"qkv": nn.Linear(8, 8), "ra": nn.Linear(8, 8)}) for _ in range(3))
        self.dau = nn.Linear(8, 2)

    def forward(self, x):
        for k in self.khoi:
            x = x + k["ra"](torch.relu(k["qkv"](x)))
        return self.dau(x)


def test_gan_dung_lop():
    m, x = Nho(), torch.randn(4, 8)
    cu = copy.deepcopy(m)(x)
    assert gan(m, ("qkv",), r=2) == 3
    assert all(isinstance(k["qkv"], LoRA) and isinstance(k["ra"], nn.Linear) for k in m.khoi)
    assert torch.allclose(m(x), cu)
    assert sum(p.numel() for p in m.parameters() if p.requires_grad) == 3 * (2 * 8 + 8 * 2), "ngoài A và B, mọi thứ phải đóng băng"


def test_hoc_duoc_ma_goc_khong_doi():
    m, x = Nho(), torch.randn(64, 8)
    y = (x[:, 0] > 0).long()
    gan(m, ("qkv", "ra"), r=4)
    goc = m.dau.weight.clone()
    opt = torch.optim.AdamW([p for p in m.parameters() if p.requires_grad], lr=1e-2)
    dau = nn.functional.cross_entropy(m(x), y).item()
    for _ in range(100):
        opt.zero_grad()
        loss = nn.functional.cross_entropy(m(x), y)
        loss.backward()
        opt.step()
    assert loss.item() < dau * 0.5, f"loss từ {dau:.2f} xuống {loss.item():.2f}"
    assert torch.equal(m.dau.weight, goc)
