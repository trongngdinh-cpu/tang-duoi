import torch
from bt03_cnn import MangAnh, dem_tham_so
from torch import nn


def test_shape_moi_co_anh():
    m = MangAnh(7).eval()
    assert m(torch.randn(3, 1, 28, 28)).shape == (3, 7)
    assert m(torch.randn(2, 1, 40, 32)).shape == (2, 7), "ảnh cỡ khác vẫn phải chạy"


def test_du_cac_lop():
    dem = [type(x) for x in MangAnh().modules()]
    assert dem.count(nn.Conv2d) == 2 and dem.count(nn.BatchNorm2d) == 2 and dem.count(nn.Linear) == 1


def test_so_tham_so():
    n = dem_tham_so(MangAnh(10))
    # 144 + 4608 cho hai lớp conv, 32 + 64 cho hai BatchNorm, 330 cho Linear. Có thêm bias ở conv thì cộng 48
    assert n in (5178, 5226), f"có {n} tham số"


def test_dem_bo_qua_tham_so_dong_bang():
    m = nn.Linear(3, 2)
    m.bias.requires_grad_(False)
    assert dem_tham_so(m) == 6


def test_tra_ve_logits():
    z = MangAnh().eval()(torch.randn(4, 1, 28, 28))
    assert not torch.allclose(z.sum(1), torch.ones(4), atol=1e-3), "đừng softmax trong model, cross_entropy đã làm việc đó"


def test_phan_biet_net_ngang_net_doc():
    x = torch.randn(200, 1, 28, 28) * 0.2
    y = torch.arange(200) % 2
    for i in range(200):
        k = int(torch.randint(4, 24, ()))
        if y[i]:
            x[i, 0, k] += 2
        else:
            x[i, 0, :, k] += 2
    m = MangAnh(2)
    opt = torch.optim.AdamW(m.parameters(), lr=1e-2)
    for _ in range(12):
        for j in range(0, 160, 32):
            opt.zero_grad()
            nn.functional.cross_entropy(m(x[j:j + 32]), y[j:j + 32]).backward()
            opt.step()
    m.eval()
    assert (m(x[160:]).argmax(1) == y[160:]).float().mean() > 0.9
