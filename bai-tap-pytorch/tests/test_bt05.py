import pytest
import torch
from bt05_transformer import Attention, Khoi


def test_shape():
    assert Attention(12, 3)(torch.randn(2, 5, 12)).shape == (2, 5, 12)
    assert Khoi(12, 3)(torch.randn(2, 5, 12)).shape == (2, 5, 12)


def test_khong_chia_het_thi_bao_loi():
    with pytest.raises(ValueError):
        Attention(10, 3)


@pytest.mark.parametrize("lop", [Attention, Khoi])
def test_khong_nhin_tuong_lai(lop):
    m, x = lop(16, 4).eval(), torch.randn(1, 6, 16)
    y = x.clone()
    y[0, 4:] += 5  # đổi hai token cuối
    a, b = m(x), m(y)
    assert torch.allclose(a[0, :4], b[0, :4], atol=1e-5), "đổi token sau mà đầu ra của token trước cũng đổi: thiếu mặt nạ nhân quả"
    assert not torch.allclose(a[0, 4:], b[0, 4:], atol=1e-3)


def test_co_nhin_qua_khu():
    m, x = Attention(16, 4).eval(), torch.randn(1, 6, 16)
    y = x.clone()
    y[0, 0] += 5
    assert not torch.allclose(m(x)[0, 5], m(y)[0, 5], atol=1e-3), "token cuối không thấy token đầu"


def test_khop_voi_ban_viet_tay():
    d, dau, T = 8, 2, 5
    m, x = Attention(d, dau), torch.randn(1, T, d)
    qkv = next(l for l in m.modules() if isinstance(l, torch.nn.Linear) and l.out_features == 3 * d)
    ra = next(l for l in m.modules() if isinstance(l, torch.nn.Linear) and l.out_features == d)
    q, k, v = qkv(x)[0].split(d, dim=-1)
    manh = []
    for h in range(dau):
        s = slice(h * d // dau, (h + 1) * d // dau)
        diem = q[:, s] @ k[:, s].T / (d // dau) ** 0.5
        diem = diem.masked_fill(torch.ones(T, T).triu(1).bool(), float("-inf"))
        manh.append(diem.softmax(-1) @ v[:, s])
    assert torch.allclose(m(x)[0], ra(torch.cat(manh, -1)), atol=1e-5), "chia đầu sai: hay gặp nhất là reshape mà quên transpose"


def test_so_tham_so_khoi():
    d = 16
    n = sum(p.numel() for p in Khoi(d, 4).parameters())
    assert n == 12 * d * d + 13 * d, f"có {n} tham số, đúng ra là 12d² + 13d = {12 * d * d + 13 * d}"


def test_pre_norm():
    m = Khoi(16, 4)
    with torch.no_grad():
        for p in m.parameters():
            p.zero_()
    x = torch.randn(1, 3, 16) * 10
    assert torch.allclose(m(x), x), "mọi trọng số bằng 0 thì khối phải trả về đúng x. Đang chuẩn hóa trên đường chính?"
