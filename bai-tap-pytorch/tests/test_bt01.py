import torch
from bt01_module import TuyenTinh, mot_buoc


def test_shape_va_tham_so():
    m = TuyenTinh(4, 3)
    assert m(torch.randn(5, 4)).shape == (5, 3)
    assert m(torch.randn(2, 5, 4)).shape == (2, 5, 3), "phải chạy được cả khi có thêm chiều batch ở trước"
    assert sorted(tuple(p.shape) for p in m.parameters()) == [(3,), (4, 3)], "W và b phải là nn.Parameter"


def test_khoi_tao():
    m = TuyenTinh(400, 300)
    W = next(p for p in m.parameters() if p.dim() == 2)
    b = next(p for p in m.parameters() if p.dim() == 1)
    assert abs(W.std().item() - 0.05) < 0.003, f"độ lệch chuẩn của W là {W.std().item():.4f}, cần khoảng 1/căn(400) = 0,05"
    assert torch.all(b == 0)


def test_mot_buoc_tra_ve_so_thuong():
    m = TuyenTinh(2, 1)
    r = mot_buoc(m, torch.optim.SGD(m.parameters(), lr=0.1), torch.randn(8, 2), torch.randn(8, 1))
    assert isinstance(r, float), f"trả về {type(r).__name__}. Dùng .item()"


def test_loss_truoc_khi_cap_nhat():
    m, x, y = TuyenTinh(2, 1), torch.randn(8, 2), torch.randn(8, 1)
    truoc = torch.nn.functional.mse_loss(m(x), y).item()
    assert abs(mot_buoc(m, torch.optim.SGD(m.parameters(), lr=0.1), x, y) - truoc) < 1e-6


def test_khong_cong_don_gradient():
    x, y = torch.randn(16, 3), torch.randn(16, 1)
    a, b = TuyenTinh(3, 1), TuyenTinh(3, 1)
    b.load_state_dict(a.state_dict())
    oa, ob = (torch.optim.SGD(m.parameters(), lr=0.05) for m in (a, b))
    for _ in range(3):
        mot_buoc(a, oa, x, y)
        ob.zero_grad()
        torch.nn.functional.mse_loss(b(x), y).backward()
        ob.step()
    for p, q in zip(a.parameters(), b.parameters()):
        assert torch.allclose(p, q, atol=1e-6), "trọng số lệch sau 3 bước: quên zero_grad?"


def test_hoc_duoc():
    x = torch.randn(200, 2)
    y = x @ torch.tensor([[2.0], [-3.0]]) + 1
    m = TuyenTinh(2, 1)
    opt = torch.optim.SGD(m.parameters(), lr=0.1)
    for _ in range(200):
        cuoi = mot_buoc(m, opt, x, y)
    assert cuoi < 1e-4, f"loss sau 200 bước còn {cuoi:.4f}"
